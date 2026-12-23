
import joblib
from sqlalchemy import func
from uuid import uuid4
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Ticket, Message
from src.rule_engine import apply_priority_rules
from src.response_generator import generate_response
class TicketStatusUpdate(BaseModel):
    status: str


app = FastAPI(
    title="AuraDesk AI API",
    description="Intelligent Customer Support Classification and Priority Prediction",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load trained ML models
category_model = joblib.load("models/category_classifier.joblib")
priority_model = joblib.load("models/priority_classifier.joblib")


# Database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Request structures
class TicketRequest(BaseModel):
    message: str


class NewCustomerRequest(BaseModel):
    customer_name: str
    customer_email: str
    message: str


class AgentReplyRequest(BaseModel):
    message: str


class MessageRequest(BaseModel):
    message: str


# Convert database ticket into the existing API response format
def ticket_to_dict(ticket):
    return {
        "ticket_id": ticket.ticket_id,
        "customer_name": ticket.customer_name,
        "customer_email": ticket.customer_email,
        "latest_message": ticket.latest_message,
        "category": ticket.category,
        "priority": ticket.priority,
        "status": ticket.status,
        "suggested_response": ticket.suggested_response,
        "created_at": (
            ticket.created_at.isoformat()
            if ticket.created_at else None
        ),
        "messages": [
            {
                "id": message.id,
                "sender": message.sender,
                "message": message.message,
                "created_at": (
                    message.created_at.isoformat()
                    if message.created_at else None
                )
            }
            for message in ticket.messages
        ]
    }


# API home route
@app.get("/")
def home():
    return {
        "message": "Welcome to AuraDesk AI API",
        "status": "Running"
    }


# Ticket prediction route
@app.post("/predict")
def predict_ticket(ticket: TicketRequest):

    message = ticket.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Customer message cannot be empty"
        )

    ml_category = category_model.predict([message])[0]
    ml_priority = priority_model.predict([message])[0]

    final_category, final_priority = apply_priority_rules(
        message,
        ml_category,
        ml_priority
    )

    suggested_response = generate_response(
        message,
        final_category,
        final_priority
    )

    return {
        "customer_message": message,
        "ml_predictions": {
            "category": str(ml_category),
            "priority": str(ml_priority)
        },
        "final_predictions": {
            "category": str(final_category),
            "priority": str(final_priority)
        },
        "suggested_response": suggested_response
    }


# Create a new customer ticket
@app.post("/tickets")
def create_ticket(
    customer: NewCustomerRequest,
    db: Session = Depends(get_db)
):

    customer_name = customer.customer_name.strip()
    customer_email = customer.customer_email.strip()
    message = customer.message.strip()

    if not customer_name or not customer_email or not message:
        raise HTTPException(
            status_code=400,
            detail="Name, email, and message are required"
        )

    ml_category = category_model.predict([message])[0]
    ml_priority = priority_model.predict([message])[0]

    final_category, final_priority = apply_priority_rules(
        message,
        ml_category,
        ml_priority
    )

    suggested_response = generate_response(
        message,
        final_category,
        final_priority
    )

    ticket_id = str(uuid4())

    ticket = Ticket(
        ticket_id=ticket_id,
        customer_name=customer_name,
        customer_email=customer_email,
        latest_message=message,
        category=str(final_category),
        priority=str(final_priority),
        status="Open",
        suggested_response=suggested_response
    )

    first_message = Message(
        id=str(uuid4()),
        ticket_id=ticket_id,
        sender="customer",
        message=message
    )

    try:
        db.add(ticket)
        db.add(first_message)
        db.commit()

        saved_ticket = (
            db.query(Ticket)
            .filter(Ticket.ticket_id == ticket_id)
            .first()
        )

        return {
            "message": "Ticket created successfully",
            "ticket": ticket_to_dict(saved_ticket)
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not create ticket"
        )


# Get all customer tickets
@app.get("/tickets")
def get_tickets(db: Session = Depends(get_db)):

    all_tickets = (
        db.query(Ticket)
        .order_by(Ticket.created_at.desc())
        .all()
    )

    return {
        "total_tickets": len(all_tickets),
        "tickets": [
            ticket_to_dict(ticket)
            for ticket in all_tickets
        ]
    }

@app.get("/dashboard/stats")
def get_dashboard_stats(db: Session = Depends(get_db)):

    total = db.query(Ticket).count()

    statuses = {
        status: db.query(Ticket).filter(Ticket.status == status).count()
        for status in ["Open", "Pending", "Answered", "Resolved"]
    }

    priorities = {
        priority: db.query(Ticket).filter(
            func.lower(Ticket.priority) == priority.lower()
        ).count()
        for priority in ["Critical", "High", "Medium", "Low"]
    }

    categories = dict(
        db.query(Ticket.category, func.count(Ticket.ticket_id))
        .group_by(Ticket.category)
        .all()
    )

    recent = (
        db.query(Ticket)
        .order_by(Ticket.created_at.desc())
        .limit(5)
        .all()
    )

    return {
        "total_tickets": total,
        "status_distribution": statuses,
        "priority_distribution": priorities,
        "category_distribution": categories,
        "recent_tickets": [
            ticket_to_dict(ticket) for ticket in recent
        ]
    }


# Get a single ticket by ID
@app.get("/tickets/{ticket_id}")
def get_ticket(
    ticket_id: str,
    db: Session = Depends(get_db)
):

    ticket = (
        db.query(Ticket)
        .filter(Ticket.ticket_id == ticket_id)
        .first()
    )

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket_to_dict(ticket)
@app.patch("/tickets/{ticket_id}/status")
def update_ticket_status(
    ticket_id: str,
    update: TicketStatusUpdate,
    db: Session = Depends(get_db)
):
    allowed_statuses = ["Open", "Pending", "Answered", "Resolved"]

    if update.status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid ticket status"
        )

    ticket = (
        db.query(Ticket)
        .filter(Ticket.ticket_id == ticket_id)
        .first()
    )

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    ticket.status = update.status
    db.commit()
    db.refresh(ticket)

    return ticket_to_dict(ticket)

# Add a customer follow-up message
@app.post("/tickets/{ticket_id}/customer-messages")
def add_customer_message(
    ticket_id: str,
    request: MessageRequest,
    db: Session = Depends(get_db)
):

    ticket = (
        db.query(Ticket)
        .filter(Ticket.ticket_id == ticket_id)
        .first()
    )

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    ml_category = category_model.predict([message])[0]
    ml_priority = priority_model.predict([message])[0]

    final_category, final_priority = apply_priority_rules(
        message,
        ml_category,
        ml_priority
    )

    suggested_response = generate_response(
        message,
        final_category,
        final_priority
    )

    ticket.latest_message = message
    ticket.category = str(final_category)
    ticket.priority = str(final_priority)
    ticket.suggested_response = suggested_response

    new_message = Message(
        id=str(uuid4()),
        ticket_id=ticket_id,
        sender="customer",
        message=message
    )

    try:
        db.add(new_message)
        db.commit()

        saved_ticket = (
            db.query(Ticket)
            .filter(Ticket.ticket_id == ticket_id)
            .first()
        )

        return {
            "message": "Customer message added successfully",
            "ticket": ticket_to_dict(saved_ticket)
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not save customer message"
        )


# Agent sends a reply to the customer
@app.post("/tickets/{ticket_id}/agent-replies")
def add_agent_reply(
    ticket_id: str,
    request: AgentReplyRequest,
    db: Session = Depends(get_db)
):

    ticket = (
        db.query(Ticket)
        .filter(Ticket.ticket_id == ticket_id)
        .first()
    )

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    new_message = Message(
        id=str(uuid4()),
        ticket_id=ticket_id,
        sender="agent",
        message=message
    )

    ticket.status = "Answered"

    try:
        db.add(new_message)
        db.commit()

        saved_ticket = (
            db.query(Ticket)
            .filter(Ticket.ticket_id == ticket_id)
            .first()
        )

        return {
            "message": "Agent reply added successfully",
            "ticket": ticket_to_dict(saved_ticket)
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not save agent reply"
        )
