
import joblib
from rule_engine import apply_priority_rules

# Load trained ML models
category_model = joblib.load("models/category_classifier.joblib")
priority_model = joblib.load("models/priority_classifier.joblib")

# Test messages
messages = [
    "I forgot my account password",
    "Someone accessed my account without permission",
    "My recovery email was changed by someone else",
    "I received a login notification from a device I recognize",
    "My payment keeps failing",
    "My package has not been delivered yet",
    "I was charged twice for my purchase",
    "Please tell me how to unsubscribe from the newsletter"
]

print("\n========== AURADESK AI: HYBRID MODEL TESTING ==========")

for message in messages:

    # Get original ML predictions
    ml_category = category_model.predict([message])[0]
    ml_priority = priority_model.predict([message])[0]

    # Apply rule-based validation
    final_category, final_priority = apply_priority_rules(
        message,
        ml_category,
        ml_priority
    )

    print("\nCustomer Message:", message)

    print("ML Category:", ml_category)
    print("ML Priority:", ml_priority)

    print("Final Category:", final_category)
    print("Final Priority:", final_priority)

    print("-" * 60)

print("\nHybrid testing completed successfully!")
