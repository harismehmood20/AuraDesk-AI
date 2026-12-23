
import pandas as pd
from pathlib import Path

# File paths
input_path = Path("data/raw/bitext_customer_support.csv")
output_path = Path("data/processed/bitext_cleaned.csv")

# Load original dataset
df = pd.read_csv(input_path)

print("\n========== AURADESK AI: DATA CLEANING ==========\n")

print("Original records:", len(df))

# Remove rows with missing essential values
df = df.dropna(subset=["instruction", "category", "intent"])

# Remove blank customer messages
df = df[df["instruction"].str.strip() != ""]

# Remove exact repeated customer messages
df = df.drop_duplicates(
    subset=["instruction"],
    keep="first"
)

# Reset row indexes
df = df.reset_index(drop=True)

# Save cleaned dataset
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)

print("Cleaned records:", len(df))
print("Removed records:", 26872 - len(df))

print("\nCategory distribution:")
print(df["category"].value_counts())

print("\nUnique intents:", df["intent"].nunique())

print("\nSaved cleaned dataset:")
print(output_path)

print("\n========== CLEANING COMPLETED ==========\n")
