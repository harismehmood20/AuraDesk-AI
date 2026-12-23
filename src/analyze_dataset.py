
import pandas as pd
from pathlib import Path

# Load original dataset
data_path = Path("data/raw/bitext_customer_support.csv")
df = pd.read_csv(data_path)

print("\n========== AURADESK AI: DEEP DATA ANALYSIS ==========\n")

# 1. Check repeated customer messages
print("1. REPEATED CUSTOMER MESSAGES")

print(
    "Duplicate instructions:",
    df["instruction"].duplicated().sum()
)

# 2. Check category-intent relationships
print("\n2. CATEGORY AND INTENT RELATIONSHIP")

relationship = (
    df.groupby("intent")["category"]
    .nunique()
)

print("Intents linked to multiple categories:")
print(relationship[relationship > 1])

print(
    "\nTotal intents:",
    df["intent"].nunique()
)

# 3. Customer message length
df["message_length"] = df["instruction"].str.len()

print("\n3. MESSAGE LENGTH STATISTICS")
print(df["message_length"].describe())

# 4. Category imbalance
print("\n4. CATEGORY IMBALANCE")

category_counts = df["category"].value_counts()

print(category_counts)

print(
    "\nLargest category:",
    category_counts.idxmax()
)

print(
    "Smallest category:",
    category_counts.idxmin()
)

# 5. Flags analysis
print("\n5. FLAGS ANALYSIS")

print("Unique flags:", df["flags"].nunique())
print(df["flags"].value_counts().head(15))

# 6. Check blank messages
print("\n6. EMPTY CUSTOMER MESSAGES")

print(
    "Empty messages:",
    (df["instruction"].str.strip() == "").sum()
)

# 7. Save category distribution
category_counts.to_csv(
    "results/category_distribution.csv",
    header=["record_count"]
)

# 8. Save analyzed dataset
df.to_csv(
    "data/processed/bitext_analyzed.csv",
    index=False
)

print("\nAnalysis saved successfully!")
print("Output: data/processed/bitext_analyzed.csv")
print("Output: results/category_distribution.csv")

print("\n========== ANALYSIS COMPLETED ==========\n")
