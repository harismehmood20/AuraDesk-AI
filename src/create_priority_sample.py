
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split

print("\n========== AURADESK AI: PRIORITY SAMPLE ==========\n")

# File paths
input_path = Path("data/processed/bitext_cleaned.csv")
output_path = Path("data/annotation/priority_annotation_sample.csv")

# Load cleaned dataset
df = pd.read_csv(input_path)

print("Original dataset records:", len(df))
print("Available columns:", df.columns.tolist())

# Verify required columns
required_columns = ["instruction", "category", "intent"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Required column missing: {column}")

# Select exactly 500 messages using stratified sampling
_, sample = train_test_split(
    df,
    test_size=500,
    stratify=df["category"],
    random_state=42
)

# Shuffle sample
sample = sample.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

# Keep required columns
sample = sample[["instruction", "category", "intent"]].copy()

# Add empty priority column
sample["priority"] = ""

# Create output folder if needed
output_path.parent.mkdir(parents=True, exist_ok=True)

# Save annotation sample
sample.to_csv(output_path, index=False)

# Display results
print("\nTotal messages selected:", len(sample))

print("\nMessages per category:")
print(sample["category"].value_counts().sort_index())

print("\nMissing priority labels:", sample["priority"].isna().sum())

print("\nSaved annotation file:")
print(output_path)

print("\n========== SAMPLE CREATION COMPLETED ==========\n")
