
import pandas as pd
from pathlib import Path

# Dataset location
DATA_PATH = Path("data/raw/bitext_customer_support.csv")

# Load dataset
df = pd.read_csv(DATA_PATH)

print("\n========== AURADESK AI: DATASET INSPECTION ==========\n")

# 1. Dataset dimensions
print("1. DATASET SHAPE")
print("Total records:", df.shape[0])
print("Total columns:", df.shape[1])

# 2. Column names
print("\n2. COLUMN NAMES")
print(df.columns.tolist())

# 3. First five records
print("\n3. FIRST FIVE RECORDS")
print(df.head().to_string())

# 4. Data types
print("\n4. DATA TYPES")
print(df.dtypes)

# 5. Missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())

# 6. Duplicate records
print("\n6. DUPLICATE RECORDS")
print("Duplicates:", df.duplicated().sum())

# 7. Category distribution
if "category" in df.columns:
    print("\n7. CATEGORY DISTRIBUTION")
    print(df["category"].value_counts())

# 8. Intent distribution
if "intent" in df.columns:
    print("\n8. UNIQUE INTENTS")
    print("Total unique intents:", df["intent"].nunique())
    print(df["intent"].value_counts())

print("\n========== INSPECTION COMPLETED ==========\n")
