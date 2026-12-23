
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import CountVectorizer
from pathlib import Path

# File paths
input_path = Path("data/processed/bitext_preprocessed.csv")
output_path = Path("results/top_words.csv")
chart_path = Path("results/word_frequency.png")

print("\n========== AURADESK AI: WORD FREQUENCY ANALYSIS ==========\n")

# Load preprocessed dataset
df = pd.read_csv(input_path)

# Extract customer messages
messages = df["instruction"].dropna().astype(str)

# Count meaningful words
vectorizer = CountVectorizer(
    stop_words="english",
    max_features=20
)

word_matrix = vectorizer.fit_transform(messages)

# Calculate total frequency of each word
word_counts = word_matrix.sum(axis=0).A1

# Create results table
word_frequency = pd.DataFrame({
    "word": vectorizer.get_feature_names_out(),
    "frequency": word_counts
})

# Sort by frequency
word_frequency = word_frequency.sort_values(
    by="frequency",
    ascending=False
)

# Save results
output_path.parent.mkdir(parents=True, exist_ok=True)
word_frequency.to_csv(output_path, index=False)

# Display results
print("Total customer messages:", len(messages))
print("\nTop 20 most frequent words:")
print(word_frequency.to_string(index=False))

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    word_frequency["word"],
    word_frequency["frequency"]
)

plt.title("Top 20 Most Frequent Words in Customer Messages")
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.tight_layout()

# Save chart
plt.savefig(chart_path, dpi=300)
plt.show()

print("\nResults saved:", output_path)
print("Chart saved:", chart_path)

print("\n========== WORD FREQUENCY ANALYSIS COMPLETED ==========\n")
