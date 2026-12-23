
import pandas as pd
from sklearn.model_selection import train_test_split
from pathlib import Path

# Load the complete combined dataset
df = pd.read_csv(
    "data/annotation/auradesk_priority_hybrid_dataset.csv"
)

# Split the data while retaining all columns
train_df, test_df = train_test_split(
    df,
    test_size=0.20,
    random_state=42,
    stratify=df["priority"]
)

# Save datasets
Path("data/processed").mkdir(parents=True, exist_ok=True)

train_df.to_csv("data/processed/priority_train.csv", index=False)
test_df.to_csv("data/processed/priority_test.csv", index=False)

print("Total records:", len(df))
print("Training records:", len(train_df))
print("Testing records:", len(test_df))

print("\nTest source distribution:")
print(test_df["source_type"].value_counts())

print("\nTest priority distribution:")
print(test_df["priority"].value_counts())

print("\nFiles saved successfully!")
