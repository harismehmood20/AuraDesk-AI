
import pandas as pd
import re
from pathlib import Path

# File paths
input_path = Path("data/processed/bitext_cleaned.csv")
output_path = Path("data/processed/bitext_preprocessed.csv")

# Load cleaned dataset
df = pd.read_csv(input_path)

print("\n========== AURADESK AI: TEXT PREPROCESSING ==========\n")

# Function to preprocess customer messages
def preprocess_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^\w\s']", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


# Apply preprocessing to customer messages
df["instruction"] = df["instruction"].apply(preprocess_text)

# Save preprocessed dataset
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)

print("Total records:", len(df))

print("\nOriginal example:")
print("I WANT to CHECK my order status!!!")

print("\nPreprocessed example:")
print(preprocess_text("I WANT to CHECK my order status!!!"))

print("\nSaved preprocessed dataset:")
print(output_path)

print("\n========== PREPROCESSING COMPLETED ==========\n")
