from fastapi.middleware.cors import CORSMiddleware

import joblib

from fastapi import FastAPI
from pydantic import BaseModel
from src.rule_engine import apply_priority_rules
from src.response_generator import generate_response
from uuid import uuid4
from datetime import datetime
# Initialize FastAPI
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
 # Temporary in-memory ticket storage
tickets = {}

# Request structure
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
        return {"error": "Customer message cannot be empty"}

    # Original ML predictions
    ml_category = category_model.predict([message])[0]
    ml_priority = priority_model.predict([message])[0]

    # Apply hybrid rule engine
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
            "category": ml_category,
            "priority": ml_priority
        },
        "final_predictions": {
            "category": final_category,
            "priority": final_priority
        },
        "suggested_response": suggested_response
    }
# Create a new customer ticket
@app.post("/tickets")
def create_ticket(customer: NewCustomerRequest):

    customer_name = customer.customer_name.strip()
    customer_email = customer.customer_email.strip()
    message = customer.message.strip()

    # Validate customer information
    if not customer_name or not customer_email or not message:
        return {"error": "Name, email, and message are required"}

    # Predict category and priority
    ml_category = category_model.predict([message])[0]
    ml_priority = priority_model.predict([message])[0]

    # Apply hybrid rule engine
    final_category, final_priority = apply_priority_rules(
        message,
        ml_category,
        ml_priority
    )

    # Generate suggested response
    suggested_response = generate_response(
        message,
        final_category,
        final_priority
    )

    # Create ticket
    ticket_id = str(uuid4())

    ticket = {
        "ticket_id": ticket_id,
        "customer_name": customer_name,
        "customer_email": customer_email,
        "latest_message": message,
        "category": str(final_category),
        "priority": str(final_priority),
        "status": "Open",
        "suggested_response": suggested_response,
        "messages": [
            {
                "sender": "customer",
                "message": message
            }
        ]
    }

    # Save ticket in temporary storage
    tickets[ticket_id] = ticket

    return {
        "message": "Ticket created successfully",
        "ticket": ticket
    }
# Get all customer tickets
@app.get("/tickets")
def get_tickets():
    return {
        "total_tickets": len(tickets),
        "tickets": list(tickets.values())
    }
# Get a single ticket by ID
@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: str):

    if ticket_id not in tickets:
        return {"error": "Ticket not found"}

    return tickets[ticket_id]
# Add a customer follow-up message
@app.post("/tickets/{ticket_id}/customer-messages")
def add_customer_message(ticket_id: str, request: MessageRequest):

    # Check whether ticket exists
    if ticket_id not in tickets:
        return {"error": "Ticket not found"}

    message = request.message.strip()

    if not message:
        return {"error": "Message cannot be empty"}

    ticket = tickets[ticket_id]

    # Predict category and priority for the new message
    ml_category = category_model.predict([message])[0]
    ml_priority = priority_model.predict([message])[0]

    final_category, final_priority = apply_priority_rules(
        message,
        ml_category,
        ml_priority
    )

    # Generate a response based on the new message
    suggested_response = generate_response(
        message,
        final_category,
        final_priority
    )

    # Update ticket information
    ticket["latest_message"] = message
    ticket["category"] = str(final_category)
    ticket["priority"] = str(final_priority)
    ticket["suggested_response"] = suggested_response

    # Add message to conversation history
    ticket["messages"].append({
        "sender": "customer",
        "message": message
    })

    return {
        "message": "Customer message added successfully",
        "ticket": ticket
    }
# Agent sends a reply to the customer
@app.post("/tickets/{ticket_id}/agent-replies")
def add_agent_reply(ticket_id: str, request: AgentReplyRequest):

    if ticket_id not in tickets:
        return {"error": "Ticket not found"}

    message = request.message.strip()

    if not message:
        return {"error": "Message cannot be empty"}

    ticket = tickets[ticket_id]

    ticket["messages"].append({
        "sender": "agent",
        "message": message
    })

    ticket["status"] = "Answered"

    return {
        "message": "Agent reply added successfully",
        "ticket": ticket
    }