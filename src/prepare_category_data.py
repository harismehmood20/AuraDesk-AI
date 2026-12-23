
import pandas as pd
from sklearn.model_selection import train_test_split
from pathlib import Path

# Load augmented category dataset
df = pd.read_csv("data/processed/bitext_category_augmented.csv")

# Features and target
X = df["instruction"]
y = df["category"]

# Stratified 80/20 split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Preserve source information for later evaluation
train_indices = X_train.index
test_indices = X_test.index

train_df = df.loc[train_indices].copy()
test_df = df.loc[test_indices].copy()

# Save datasets
Path("data/processed").mkdir(parents=True, exist_ok=True)

train_df.to_csv("data/processed/category_train.csv", index=False)
test_df.to_csv("data/processed/category_test.csv", index=False)

print("Category dataset prepared successfully!")
print("Total records:", len(df))
print("Training records:", len(train_df))
print("Testing records:", len(test_df))

print("\nTraining category distribution:")
print(train_df["category"].value_counts().to_string())

print("\nTesting category distribution:")
print(test_df["category"].value_counts().to_string())

print("\nTraining source distribution:")
print(train_df["source_type"].value_counts().to_string())

print("\nTesting source distribution:")
print(test_df["source_type"].value_counts().to_string())
