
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

print("\n========== AURADESK AI: PRIORITY MODEL TRAINING ==========\n")

# Load training and testing data
train_df = pd.read_csv("data/processed/priority_train.csv")
test_df = pd.read_csv("data/processed/priority_test.csv")

X_train = train_df["instruction"]
y_train = train_df["priority"]

X_test = test_df["instruction"]
y_test = test_df["priority"]

# Define three machine learning algorithms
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

# Train and evaluate each model
for name, classifier in models.items():

    print(f"\n========== {name} ==========\n")

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(
            ngram_range=(1, 2),
            max_features=5000,
            sublinear_tf=True
        )),
        ("classifier", classifier)
    ])

    start_time = time.time()

    pipeline.fit(X_train, y_train)

    training_time = time.time() - start_time

    predictions = pipeline.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    macro_f1 = f1_score(
        y_test,
        predictions,
        average="macro"
    )

    print("Accuracy:", round(accuracy, 4))
    print("Macro F1:", round(macro_f1, 4))
    print("Training time:", round(training_time, 3), "seconds")

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predictions,
        zero_division=0
    ))

    print("\nConfusion Matrix:")
    print(confusion_matrix(
        y_test,
        predictions,
        labels=["Critical", "High", "Medium", "Low"]
    ))

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Macro F1": macro_f1,
        "Training Time": training_time
    })

# Display model comparison
results_df = pd.DataFrame(results)

print("\n========== MODEL COMPARISON ==========\n")
print(results_df.to_string(index=False))

# Save results
Path("results").mkdir(exist_ok=True)

results_df.to_csv(
    "results/priority_model_comparison.csv",
    index=False
)

print("\nResults saved to results/priority_model_comparison.csv")

print("\n========== TRAINING COMPLETED ==========\n")
