
import pandas as pd
import joblib
from pathlib import Path

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Create models folder
Path("models").mkdir(exist_ok=True)

# ==========================================
# 1. FINAL CATEGORY CLASSIFICATION MODEL
# ==========================================

print("\nTraining final Category Naive Bayes model...")

category_df = pd.read_csv(
    "data/processed/bitext_category_augmented.csv"
)

category_model = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=10000,
        sublinear_tf=True
    )),
    ("classifier", MultinomialNB())
])

category_model.fit(
    category_df["instruction"],
    category_df["category"]
)

joblib.dump(
    category_model,
    "models/category_classifier.joblib"
)

print("Category model saved successfully!")


# ==========================================
# 2. FINAL PRIORITY PREDICTION MODEL
# ==========================================

print("\nTraining final Priority Naive Bayes model...")

priority_df = pd.read_csv(
    "data/annotation/auradesk_priority_hybrid_dataset.csv"
)

priority_model = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=5000,
        sublinear_tf=True
    )),
    ("classifier", MultinomialNB())
])

priority_model.fit(
    priority_df["instruction"],
    priority_df["priority"]
)

joblib.dump(
    priority_model,
    "models/priority_classifier.joblib"
)

print("Priority model saved successfully!")

print("\n========== FINAL MODELS SAVED ==========")
print("Category: Naive Bayes")
print("Priority: Naive Bayes")
print("models/category_classifier.joblib")
print("models/priority_classifier.joblib")
