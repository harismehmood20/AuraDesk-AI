
import pandas as pd
from pathlib import Path

output_file = Path(
    "data/annotation/auradesk_priority_hybrid_dataset.csv"
)

examples = [
    # CRITICAL: Unauthorized access and account takeover
    ("Someone logged into my account without my permission.", "Critical"),
    ("My recovery email was changed and I did not make that change.", "Critical"),
    ("I can see activity in my account that I never performed.", "Critical"),
    ("Another person is using my account and I cannot stop them.", "Critical"),
    ("My account was taken over and I have lost access.", "Critical"),
    ("I received confirmation of a password change that I never requested.", "Critical"),
    ("Someone is accessing my profile using my credentials.", "Critical"),
    ("My account details were changed by an unknown person.", "Critical"),
    ("I did not authorize the login currently shown in my account history.", "Critical"),
    ("A stranger has gained access to my customer account.", "Critical"),
    ("My saved payment information was used without my approval.", "Critical"),
    ("There are purchases on my account that I did not make.", "Critical"),
    ("Someone changed my account password without asking me.", "Critical"),
    ("I no longer control my account because another person took it over.", "Critical"),
    ("My credentials appear to have been stolen and someone is using them.", "Critical"),
    ("An unknown person accessed my private customer information.", "Critical"),
    ("I found an unauthorized transaction on my payment account.", "Critical"),
    ("My account has been accessed from a device I do not own.", "Critical"),
    ("Someone impersonated me and made changes to my account.", "Critical"),
    ("I suspect my account has been compromised because of activity I did not perform.", "Critical"),

    # HIGH: Serious payment and service issues
    ("My card was charged twice for the same order.", "High"),
    ("I paid for my order but the system still shows an unpaid balance.", "High"),
    ("The same purchase appears twice on my bank statement.", "High"),
    ("I was charged but never received an order confirmation.", "High"),
    ("My refund is significantly overdue and I need it resolved.", "High"),
    ("The payment was deducted but my order was cancelled.", "High"),
    ("I have been billed for an order that I already paid for.", "High"),
    ("A duplicate payment has not been returned to me.", "High"),
    ("My payment account shows a charge that needs urgent investigation.", "High"),
    ("I have contacted support repeatedly about a missing refund.", "High"),

    # MEDIUM: Ordinary issues and non-confirmed concerns
    ("My payment keeps failing when I try to place an order.", "Medium"),
    ("My package is delayed and I would like an update.", "Medium"),
    ("I received a login notification from a new device, but I recognize it.", "Medium"),
    ("I am unsure whether my last payment was processed.", "Medium"),
    ("The website is not accepting my payment method.", "Medium"),

    # LOW: Routine questions
    ("Which payment methods can I use for an order?", "Low"),
    ("How can I change my account password?", "Low"),
    ("Where can I find my previous invoices?", "Low"),
    ("I would like to update my account contact details.", "Low"),
    ("How do I unsubscribe from promotional emails?", "Low"),
]

new_data = pd.DataFrame(
    examples,
    columns=["instruction", "priority"]
)

def assign_category(message):
    message = message.lower()

    if any(word in message for word in [
        "refund", "returned"
    ]):
        return "REFUND"

    if any(word in message for word in [
        "charged", "payment", "paid", "billing",
        "billed", "transaction", "card"
    ]):
        return "PAYMENT"

    if any(word in message for word in [
        "package", "delivery", "delayed"
    ]):
        return "DELIVERY"

    if any(word in message for word in [
        "invoice", "invoices"
    ]):
        return "INVOICE"

    if any(word in message for word in [
        "unsubscribe", "promotional emails"
    ]):
        return "SUBSCRIPTION"

    return "ACCOUNT"


new_data["category"] = new_data["instruction"].apply(
    assign_category
)
new_data["intent"] = "security_or_account_support"
new_data["priority_reason"] = (
    "Manually designed scenario example; review before training."
)
new_data["source_type"] = "Synthetic example — diverse security augmentation"

existing = pd.read_csv(output_file)

# Avoid adding messages that already exist
existing_text = set(
    existing["instruction"].astype(str).str.strip().str.lower()
)

new_data = new_data[
    ~new_data["instruction"].str.strip().str.lower().isin(existing_text)
]

combined = pd.concat(
    [existing, new_data],
    ignore_index=True
)

combined = combined.drop_duplicates(
    subset=["instruction"],
    keep="first"
)

combined.to_csv(output_file, index=False)

print("New examples added:", len(new_data))
print("Updated dataset size:", len(combined))
print("\nPriority distribution:")
print(combined["priority"].value_counts())
print("\nSource distribution:")
print(combined["source_type"].value_counts())
