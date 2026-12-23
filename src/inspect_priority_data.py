import pandas as pd

file_path = file_path = "data/annotation/auradesk_priority_hybrid_dataset.csv"

df = pd.read_csv(file_path)

print("\n========== PRIORITY DATASET ==========\n")

print("Dataset shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nPriority distribution:")
print(df["priority"].value_counts())

print("\nSource distribution:")
print(df["source_type"].value_counts())

print("\nMissing values:")
print(df.isnull().sum())

print("\nSample records:")
print(df[["instruction", "priority", "source_type"]].head(10))

print("\n======================================")
print("\nPriority distribution by source:")

print(
    pd.crosstab(
        df["source_type"],
        df["priority"]
    )
)