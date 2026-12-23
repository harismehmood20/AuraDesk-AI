
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# File paths
input_path = Path("data/processed/bitext_preprocessed.csv")
output_csv = Path("results/category_distribution.csv")
output_chart = Path("results/category_distribution.png")

print("\n========== AURADESK AI: CATEGORY DISTRIBUTION ==========\n")

# Load dataset
df = pd.read_csv(input_path)

# Count records in each category
category_counts = df["category"].value_counts()

# Create results table
category_df = category_counts.reset_index()
category_df.columns = ["Category", "Number of Tickets"]

# Display results
print("Total customer messages:", len(df))
print("\nCategory Distribution:")
print(category_df.to_string(index=False))

# Save category distribution
output_csv.parent.mkdir(parents=True, exist_ok=True)
category_df.to_csv(output_csv, index=False)

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    category_df["Category"],
    category_df["Number of Tickets"]
)

plt.title("Customer Support Ticket Category Distribution")
plt.xlabel("Ticket Categories")
plt.ylabel("Number of Tickets")
plt.xticks(rotation=45)
plt.tight_layout()

# Save chart
plt.savefig(output_chart, dpi=300)
plt.show()

print("\nCSV saved:", output_csv)
print("Chart saved:", output_chart)

print("\n========== CATEGORY ANALYSIS COMPLETED ==========\n")
