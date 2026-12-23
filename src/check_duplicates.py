
import pandas as pd

# Load original dataset
df = pd.read_csv("data/raw/bitext_customer_support.csv")

print("\n========== DUPLICATE MESSAGE INVESTIGATION ==========\n")

# Find all repeated customer messages
duplicate_rows = df[
    df.duplicated(subset=["instruction"], keep=False)
].copy()

# Count duplicate message groups
duplicate_groups = (
    duplicate_rows.groupby("instruction")
    .agg(
        occurrences=("instruction", "size"),
        unique_categories=("category", "nunique"),
        unique_intents=("intent", "nunique")
    )
    .reset_index()
)

print("1. DUPLICATE SUMMARY")
print("Repeated message groups:", len(duplicate_groups))
print("Rows belonging to repeated groups:", len(duplicate_rows))

# Check conflicting categories
category_conflicts = duplicate_groups[
    duplicate_groups["unique_categories"] > 1
]

print("\n2. CATEGORY CONFLICTS")
print("Groups with conflicting categories:", len(category_conflicts))

# Check conflicting intents
intent_conflicts = duplicate_groups[
    duplicate_groups["unique_intents"] > 1
]

print("\n3. INTENT CONFLICTS")
print("Groups with conflicting intents:", len(intent_conflicts))

# Display examples
print("\n4. SAMPLE DUPLICATE MESSAGES")

print(
    duplicate_groups.sort_values(
        "occurrences",
        ascending=False
    ).head(10).to_string(index=False)
)

# Display conflicting examples
if len(intent_conflicts) > 0:
    print("\n5. EXAMPLES OF CONFLICTING INTENTS")

    conflict_messages = intent_conflicts["instruction"].head(5)

    print(
        duplicate_rows[
            duplicate_rows["instruction"].isin(conflict_messages)
        ][["instruction", "category", "intent"]].to_string(index=False)
    )
else:
    print("\n5. No conflicting intents found.")

print("\n========== INVESTIGATION COMPLETED ==========\n")
