
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# Load training data
df = pd.read_csv("data/processed/category_train.csv")

# Train the current best category model
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=10000,
        sublinear_tf=True
    )),
    ("classifier", MultinomialNB())
])

model.fit(df["instruction"], df["category"])

# New challenge messages
messages = [
    "My debit card shows two deductions for one purchase.",
    "I only authorized one payment but my account shows another.",
    "The same amount was taken from my balance twice.",
    "Why does my transaction history show a repeated debit?",
    "I have been billed two times for a single checkout.",
    "My bank confirms two withdrawals for the same order.",
    "There is an extra payment entry for my recent purchase.",
    "I completed one checkout but see two separate debits."
]

expected = "PAYMENT"

predictions = model.predict(messages)

correct = 0

print("\n========== PAYMENT CHALLENGE TEST ==========\n")

for message, prediction in zip(messages, predictions):
    result = "CORRECT" if prediction == expected else "INCORRECT"

    if prediction == expected:
        correct += 1

    print("Message:", message)
    print("Predicted:", prediction)
    print("Expected:", expected)
    print("Result:", result)
    print("-" * 55)

print(f"\nCorrect predictions: {correct}/8")
print(f"Challenge accuracy: {correct / 8 * 100:.2f}%")
