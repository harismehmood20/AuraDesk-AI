
import joblib

# Load saved models
category_model = joblib.load("models/category_classifier.joblib")
priority_model = joblib.load("models/priority_classifier.joblib")

messages = [
    "My recovery email was changed by someone else",
    "My payment keeps failing",
    "My package has not been delivered yet",
    "I forgot my account password",
    "I received a login notification from a device I recognize",
    "Someone accessed my account without permission",
    "Someone used my saved card without my permission",
    "I was charged twice for my purchase"
]

print("\n========== AURADESK AI: CONFIDENCE TESTING ==========")

for message in messages:

    category_probabilities = category_model.predict_proba([message])[0]
    priority_probabilities = priority_model.predict_proba([message])[0]

    category_classes = category_model.classes_
    priority_classes = priority_model.classes_

    category_results = sorted(
        zip(category_classes, category_probabilities),
        key=lambda x: x[1],
        reverse=True
    )

    priority_results = sorted(
        zip(priority_classes, priority_probabilities),
        key=lambda x: x[1],
        reverse=True
    )

    print("\nCustomer Message:", message)

    print("\nCategory predictions:")
    for label, probability in category_results[:3]:
        print(f"{label}: {probability * 100:.2f}%")

    print("\nPriority predictions:")
    for label, probability in priority_results:
        print(f"{label}: {probability * 100:.2f}%")

    print("-" * 60)

print("\nConfidence testing completed!")
