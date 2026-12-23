
import pandas as pd

file_path = "data/annotation/payment_category_examples.csv"

# Load existing 50 payment examples
df = pd.read_csv(file_path)

# 10 new, varied payment examples
new_examples = [
    "My bank statement lists the same transaction twice.",
    "Two identical payment entries appear in my account.",
    "The same purchase appears twice in my transaction history.",
    "My card statement shows a repeated deduction.",
    "I see duplicate transactions for one purchase.",
    "There are two debit entries for a single payment.",
    "My account balance was reduced twice for one order.",
    "The bank record shows that I paid for this order two times.",
    "One purchase has been recorded as two separate payments.",
    "I noticed the same payment reference appearing twice."
]

new_data = pd.DataFrame({
    "instruction": new_examples,
    "category": ["PAYMENT"] * len(new_examples),
    "intent": ["payment_issue"] * len(new_examples)
})

# Avoid adding messages that already exist
existing = set(df["instruction"].str.strip().str.lower())

new_data = new_data[
    ~new_data["instruction"].str.strip().str.lower().isin(existing)
]

# Preserve the existing dataset columns
for column in df.columns:
    if column not in new_data.columns:
        new_data[column] = "Synthetic example"

new_data = new_data[df.columns]

# Append and save
df = pd.concat([df, new_data], ignore_index=True)

df.to_csv(file_path, index=False)

print("\n========== PAYMENT EXAMPLES UPDATED ==========")
print("New examples added:", len(new_data))
print("Total payment examples:", len(df))
print("\nIntent distribution:")
print(df["intent"].value_counts())
print("\nSaved to:", file_path)
