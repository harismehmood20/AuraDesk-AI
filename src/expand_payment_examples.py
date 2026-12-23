
import pandas as pd
from pathlib import Path

new_examples = [
    # Duplicate charges
    ("I have two charges for a single order on my card.", "payment_issue"),
    ("You deducted the payment twice from my account.", "payment_issue"),
    ("My statement shows two payments for the same purchase.", "payment_issue"),
    ("I only placed one order but received two payment deductions.", "payment_issue"),
    ("Why was I billed twice when I purchased only one item?", "payment_issue"),
    ("There are duplicate transactions for my recent purchase.", "payment_issue"),
    ("The same order payment has been processed twice.", "payment_issue"),
    ("I see two identical debits for one transaction.", "payment_issue"),
    ("Please investigate the extra amount taken from my card.", "payment_issue"),
    ("I was charged again even though I already paid.", "payment_issue"),

    # Failed orders and deductions
    ("Money left my bank account but the website says payment failed.", "payment_issue"),
    ("My order was cancelled but the payment was still taken.", "payment_issue"),
    ("Checkout failed after my card was charged.", "payment_issue"),
    ("The payment was successful but no order was created.", "payment_issue"),
    ("I received a failed payment message after money was deducted.", "payment_issue"),
    ("My bank confirms the payment but your system does not.", "payment_issue"),
    ("The amount was taken but my shopping cart is still unpaid.", "payment_issue"),
    ("I completed the payment but my order confirmation never arrived.", "payment_issue"),

    # Incorrect and unexpected charges
    ("The amount charged is different from the checkout total.", "payment_issue"),
    ("There is an unknown transaction from your company on my card.", "payment_issue"),
    ("I do not recognize this payment deduction.", "payment_issue"),
    ("An incorrect amount was taken from my debit card.", "payment_issue"),
    ("My card was charged without my approval for this purchase.", "payment_issue"),
    ("I was charged for an order that I never submitted.", "payment_issue"),
    ("The payment amount on my statement is incorrect.", "payment_issue"),
    ("I noticed an extra deduction after completing my purchase.", "payment_issue"),
    ("My payment was deducted but the transaction is still pending.", "payment_issue"),
    ("I need assistance with an incorrect online payment.", "payment_issue"),

    # Payment methods
    ("Can customers pay through mobile wallets?", "check_payment_methods"),
    ("Are bank transfers accepted for purchases?", "check_payment_methods"),
]

new_df = pd.DataFrame(
    new_examples,
    columns=["instruction", "intent"]
)

new_df["category"] = "PAYMENT"
new_df["source_type"] = "Synthetic example"

output_path = Path("data/annotation/payment_category_examples.csv")

# Load existing examples
existing = pd.read_csv(output_path)

# Combine and remove duplicate instructions
combined = pd.concat([existing, new_df], ignore_index=True)
combined = combined.drop_duplicates(
    subset=["instruction"],
    keep="first"
)

combined.to_csv(output_path, index=False)

print("Payment examples expanded successfully!")
print("New examples proposed:", len(new_df))
print("Total unique payment examples:", len(combined))
print("\nIntent distribution:")
print(combined["intent"].value_counts().to_string())
print("\nDuplicate instructions:", combined["instruction"].duplicated().sum())
