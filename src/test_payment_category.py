
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# Load the latest training data
df = pd.read_csv("data/processed/category_train.csv")

# Prepare model
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=10000,
        sublinear_tf=True
    )),
    ("classifier", MultinomialNB())
])

model.fit(df["instruction"], df["category"])

# Message that was classified incorrectly
message = "There are two identical charges on my statement."

# Get predictions and probabilities
prediction = model.predict([message])[0]
probabilities = model.predict_proba([message])[0]
categories = model.classes_

print("\n========== PAYMENT ERROR ANALYSIS ==========")
print("Message:", message)
print("Predicted category:", prediction)

print("\nCategory probabilities:")

results = sorted(
    zip(categories, probabilities),
    key=lambda item: item[1],
    reverse=True
)

for category, probability in results:
    print(f"{category}: {probability * 100:.2f}%")
