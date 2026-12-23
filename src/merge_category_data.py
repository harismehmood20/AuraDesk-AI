
import pandas as pd
from pathlib import Path

# Load original cleaned Bitext dataset
original_path = Path("data/processed/bitext_cleaned.csv")
synthetic_path = Path("data/annotation/payment_category_examples.csv")

original = pd.read_csv(original_path)
synthetic = pd.read_csv(synthetic_path)

# Keep the original data and mark its source
original["source_type"] = "Original Bitext"

# Keep only the columns needed for category classification
original = original[
    ["instruction", "category", "intent", "source_type"]
]

# Check whether synthetic instructions already exist
overlap = synthetic["instruction"].isin(original["instruction"])

print("Synthetic examples:", len(synthetic))
print("Already present in original:", overlap.sum())

# Avoid adding exact duplicate instructions
synthetic = synthetic.loc[~overlap].copy()

# Combine both datasets
combined = pd.concat(
    [original, synthetic],
    ignore_index=True
)

# Final validation
print("\nCombined dataset shape:", combined.shape)
print("\nCategory distribution:")
print(combined["category"].value_counts().to_string())

print("\nSource distribution:")
print(combined["source_type"].value_counts().to_string())

print("\nDuplicate instructions:", combined["instruction"].duplicated().sum())
print("Missing values:", combined.isnull().sum().sum())

# Save as a new file
output_path = Path("data/processed/bitext_category_augmented.csv")
combined.to_csv(output_path, index=False)

print(f"\nSaved successfully to: {output_path}")
