
import pandas as pd

file_path = "data/annotation/payment_category_examples.csv"

df = pd.read_csv(file_path)

new_examples = [
    "I authorized one card payment but my bank shows a second payment.",
    "I approved one purchase but two payments appear in my account.",
    "My card was charged once, but another payment was recorded.",
    "I only made one payment and cannot explain the additional deduction.",
    "Why is another payment showing after I completed my purchase?",
    "My payment history contains an extra entry for the same order.",
    "I can see an additional debit for a purchase I paid for already.",
    "The transaction record shows an extra payment for my order.",
    "My bank account displays another payment for the same checkout.",
    "One order has two payment records even though I paid once.",
    "An unexpected second payment appears in my transaction history.",
    "I noticed an extra card transaction for a purchase I made."
]

new_data = pd.DataFrame({
    "instruction": new_examples,
    "category": ["PAYMENT"] * len(new_examples),
    "intent": ["payment_issue"] * len(new_examples)
})

# Avoid duplicate messages
existing = set(
    df["instruction"].astype(str).str.strip().str.lower()
)

new_data = new_data[
    ~new_data["instruction"].astype(str).str.strip().str.lower().isin(existing)
]

# Preserve existing columns
for column in df.columns:
    if column not in new_data.columns:
        new_data[column] = "Synthetic example"

new_data = new_data[df.columns]

df = pd.concat([df, new_data], ignore_index=True)

df.to_csv(file_path, index=False)

print("\n========== PAYMENT DATASET UPDATED ==========")
print("New examples added:", len(new_data))
print("Total payment examples:", len(df))
print("\nIntent distribution:")
print(df["intent"].value_counts())
print("\nSaved:", file_path)
