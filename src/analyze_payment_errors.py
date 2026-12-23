
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

df = pd.read_csv("data/processed/category_train.csv")

model = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=10000,
        sublinear_tf=True
    )),
    ("classifier", MultinomialNB())
])

model.fit(df["instruction"], df["category"])

messages = [
    "I only authorized one payment but my account shows another.",
    "There is an extra payment entry for my recent purchase."
]

print("\n========== PAYMENT ERROR DIAGNOSTICS ==========")

for message in messages:
    probabilities = model.predict_proba([message])[0]

    results = sorted(
        zip(model.classes_, probabilities),
        key=lambda x: x[1],
        reverse=True
    )

    print("\nMessage:", message)
    print("Predicted:", model.predict([message])[0])
    print("Top 5 category probabilities:")

    for category, probability in results[:5]:
        print(f"{category}: {probability * 100:.2f}%")
