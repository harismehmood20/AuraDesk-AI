
import pandas as pd
import time
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline

from sklearn.naive_bayes import MultinomialNB
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score
)

# Load training and testing datasets
train_df = pd.read_csv("data/processed/category_train.csv")
test_df = pd.read_csv("data/processed/category_test.csv")

X_train = train_df["instruction"]
y_train = train_df["category"]

X_test = test_df["instruction"]
y_test = test_df["category"]

# Define three ML algorithms
models = {
    "Naive Bayes": MultinomialNB(),

    "Decision Tree": DecisionTreeClassifier(
        max_depth=30,
        random_state=42,
        class_weight="balanced"
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        max_depth=30,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    )
}

results = []

print("\n========== AURADESK AI: CATEGORY MODEL TRAINING ==========")

# Train and evaluate each model
for name, classifier in models.items():

    print(f"\n========== {name} ==========")

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(
            ngram_range=(1, 2),
            max_features=10000,
            sublinear_tf=True
        )),
        ("classifier", classifier)
    ])

    start_time = time.time()

    pipeline.fit(X_train, y_train)

    training_time = time.time() - start_time

    predictions = pipeline.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    macro_f1 = f1_score(y_test, predictions, average="macro")

    print(f"\nAccuracy: {accuracy:.4f}")
    print(f"Macro F1: {macro_f1:.4f}")
    print(f"Training time: {training_time:.3f} seconds")

    print("\nClassification Report:")
    print(classification_report(y_test, predictions, zero_division=0))

    labels = sorted(y_train.unique())

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions, labels=labels))

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Macro F1": macro_f1,
        "Training Time": training_time
    })

# Compare all models
comparison = pd.DataFrame(results)
comparison = comparison.sort_values(
    by="Macro F1",
    ascending=False
)

print("\n========== CATEGORY MODEL COMPARISON ==========")
print(comparison.to_string(index=False))

# Save comparison results
Path("results").mkdir(exist_ok=True)
comparison.to_csv(
    "results/category_model_comparison.csv",
    index=False
)

print("\nResults saved to results/category_model_comparison.csv")
print("\n========== CATEGORY TRAINING COMPLETED ==========")
