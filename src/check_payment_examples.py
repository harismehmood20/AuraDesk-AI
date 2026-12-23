
import pandas as pd

# Inspect original category dataset
category_df = pd.read_csv("data/processed/bitext_cleaned.csv")

# Inspect combined priority dataset
priority_df = pd.read_csv(
    "data/annotation/auradesk_priority_hybrid_dataset.csv"
)

keywords = [
    "charge",
    "charged",
    "payment",
    "billing",
    "bill",
    "transaction",
    "refund"
]

print("\n========== CATEGORY DATASET INSPECTION ==========")

for keyword in keywords:
    matches = category_df[
        category_df["instruction"].str.contains(
            keyword, case=False, na=False, regex=False
        )
    ]

    print(f"\n{keyword.upper()} — {len(matches)} matches")

    if not matches.empty:
        print(
            matches[["instruction", "category", "intent"]]
            .head(5)
            .to_string(index=False)
        )

print("\n========== PRIORITY DATASET INSPECTION ==========")

for keyword in ["charged twice", "duplicate charge", "charged two times"]:
    matches = priority_df[
        priority_df["instruction"].str.contains(
            keyword, case=False, na=False, regex=False
        )
    ]

    print(f"\n{keyword.upper()} — {len(matches)} matches")

    if not matches.empty:
        print(
            matches[["instruction", "priority", "source_type"]]
            .to_string(index=False)
        )
