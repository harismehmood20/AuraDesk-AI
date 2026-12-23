import pandas as pd
from pathlib import Path

examples = [
    # PAYMENT - payment_issue
    ("I was charged twice for the same order.", "payment_issue"),
    ("My debit card was charged two times for one purchase.", "payment_issue"),
    ("I can see a duplicate charge on my bank statement.", "payment_issue"),
    ("The payment was deducted but my order was not confirmed.", "payment_issue"),
    ("My card was debited but the transaction failed.", "payment_issue"),
    ("I paid for my order but the payment is still showing as pending.", "payment_issue"),
    ("Why did the same transaction appear twice on my account?", "payment_issue"),
    ("The amount was deducted from my account without completing checkout.", "payment_issue"),
    ("My online payment keeps failing even though I have enough balance.", "payment_issue"),
    ("I noticed an unexpected charge for my recent purchase.", "payment_issue"),
    ("The payment went through but I received no confirmation.", "payment_issue"),
    ("I was charged more than the displayed order total.", "payment_issue"),
    ("My transaction was declined but money was still deducted.", "payment_issue"),
    ("I need help resolving an incorrect charge on my card.", "payment_issue"),
    ("The same purchase has been billed twice.", "payment_issue"),

    # PAYMENT - check_payment_methods
    ("Which payment methods can I use to pay for my order?", "check_payment_methods"),
    ("Do you accept credit card payments?", "check_payment_methods"),
    ("Can I pay using a debit card?", "check_payment_methods"),
    ("Is online banking available as a payment option?", "check_payment_methods"),
    ("Do you support digital wallet payments?", "check_payment_methods"),
]

df = pd.DataFrame(examples, columns=["instruction", "intent"])

df["category"] = "PAYMENT"
df["source_type"] = "Synthetic example"

# Arrange columns
df = df[["instruction", "category", "intent", "source_type"]]

output_path = Path("data/annotation/payment_category_examples.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("Payment examples created successfully!")
print(f"Total examples: {len(df)}")
print("\nIntent distribution:")
print(df["intent"].value_counts().to_string())
print(f"\nSaved to: {output_path}")