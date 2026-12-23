
import re
import random


def generate_response(message, category, priority):
    """
    Generate a customer-support reply using message content,
    predicted category, and ticket priority.
    """

    text = message.lower().strip()
    category = category.upper()
    priority = priority.capitalize()

    # 1. Account security issues
    security_keywords = [
        "hacked",
        "unauthorized access",
        "without permission",
        "compromised",
        "stolen my password",
        "account accessed",
    ]

    if any(keyword in text for keyword in security_keywords):
        return (
            "We're sorry to hear about this security concern. "
            "Protecting your account is our priority. Please reset "
            "your password using the official recovery process and "
            "review your account's recovery details. We've identified "
            "this as an urgent issue for our support team to investigate."
        )

    # 2. Refund issues
    if category == "REFUND" or "refund" in text:
        if "not arrived" in text or "not received" in text:
            return (
                "We're sorry that your refund has not arrived yet. "
                "Refund processing times can vary depending on your "
                "payment provider. Please share your order or refund "
                "reference number so our team can check its current status."
            )

        return (
            "Thank you for contacting us about your refund. "
            "Our support team can review the refund status and help "
            "you understand the next steps. Could you please provide "
            "your order or refund reference number?"
        )

    # 3. Duplicate payment
    if (
        "charged twice" in text
        or "duplicate charge" in text
        or "double charged" in text
    ):
        return (
            "We're sorry about the duplicate charge. We understand "
            "how concerning this can be. Please share your transaction "
            "reference and order number so our payment team can "
            "investigate both charges."
        )

    # 4. General payment issues
    if category == "PAYMENT":
        return (
            "We're sorry you're experiencing a payment issue. "
            "Please check whether your payment method details are "
            "correct and whether your bank has approved the transaction. "
            "If the issue continues, share the error message or "
            "transaction reference so we can investigate."
        )

    # 5. Delivery issues
    if category == "DELIVERY":
        return (
            "We're sorry your delivery is taking longer than expected. "
            "Could you please share your order number? Our support team "
            "can check the shipment status and provide the latest "
            "available tracking information."
        )

    # 6. Order issues
    if category == "ORDER":
        return (
            "Thank you for contacting us about your order. "
            "Please share your order number and describe the issue "
            "you're experiencing. We'll help you review the order "
            "and find the appropriate next step."
        )

    # 7. Subscription issues
    if category == "SUBSCRIPTION":
        return (
            "Thank you for contacting us about your subscription. "
            "Could you please confirm the email address associated "
            "with your account and explain what you'd like to change? "
            "We'll guide you through the available options."
        )

    # 8. Invoice issues
    if category == "INVOICE":
        return (
            "We'd be happy to help with your invoice. Please share "
            "your order number or invoice reference and explain "
            "what needs to be corrected or clarified."
        )

    # 9. Cancellation requests
    if category == "CANCEL":
        return (
            "We can help you with your cancellation request. "
            "Please provide your order or subscription reference "
            "so our team can review its current status and explain "
            "the available cancellation options."
        )

    # 10. Contact information issues
    if category == "CONTACT":
        return (
            "Thank you for reaching out. Please let us know which "
            "contact details you would like to update or verify, "
            "and we'll guide you through the process."
        )

    # 11. Feedback
    if category == "FEEDBACK":
        return (
            "Thank you for sharing your feedback with us. "
            "We appreciate you taking the time to help us improve. "
            "We'll make sure your comments are shared with the "
            "relevant support team."
        )

    # 12. General fallback
    responses = [
        (
            "Thank you for contacting our support team. "
            "Could you please provide a little more detail about "
            "the issue so we can assist you?"
        ),
        (
            "We appreciate you reaching out. We'd be happy to help. "
            "Please share any relevant details or reference numbers "
            "so we can look into your request."
        ),
        (
            "Thank you for bringing this to our attention. "
            "Our support team is ready to assist. Could you explain "
            "a little more about what happened?"
        )
    ]

    return random.choice(responses)
