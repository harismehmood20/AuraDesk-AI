
import re


def apply_priority_rules(message, predicted_category, predicted_priority):
    """
    Apply explicit business rules to validate ML predictions.
    Returns the final category and priority.
    """

    text = message.lower()

    # Rule 1: Unauthorized account access or account takeover
    unauthorized_access = [
        r"\baccessed my account without permission\b",
        r"\bwithout my permission\b",
        r"\bunauthorized access\b",
        r"\baccount (?:was )?hacked\b",
        r"\baccount (?:has been )?compromised\b",
        r"\bstolen my password\b",
        r"\brecovery email was changed by someone else\b",
    ]

    if any(re.search(pattern, text) for pattern in unauthorized_access):
        return "ACCOUNT", "Critical"

    # Rule 2: Duplicate payment complaints
    duplicate_charge = [
        r"\bcharged twice\b",
        r"\bdouble charged\b",
        r"\bduplicate charge\b",
        r"\bcharged two times\b",
    ]

    if any(re.search(pattern, text) for pattern in duplicate_charge):
        return "PAYMENT", "High"

    # Rule 3: Ordinary password recovery
    routine_password = [
        r"\bforgot my password\b",
        r"\bforgot my account password\b",
        r"\breset my password\b",
        r"\bcan't remember my password\b",
    ]

    if any(re.search(pattern, text) for pattern in routine_password):
        return "ACCOUNT", "Low"

    # Rule 4: Recognized-device login notification
    if (
        "login notification" in text
        and ("recognize" in text or "recognized" in text)
    ):
        return "ACCOUNT", "Medium"

    # Rule 5: Ordinary payment failure
    ordinary_payment_failure = [
        r"\bmy payment keeps failing\b",
        r"\bpayment failed\b",
        r"\bpayment is not going through\b",
        r"\bpayment was declined\b",
    ]

    if any(re.search(pattern, text) for pattern in ordinary_payment_failure):
        return "PAYMENT", "Medium"

    # Rule 6: Ordinary delivery complaint
    ordinary_delivery = [
        r"\bmy package has not been delivered yet\b",
        r"\bpackage has not arrived\b",
        r"\border has not arrived\b",
    ]

    if any(re.search(pattern, text) for pattern in ordinary_delivery):
        return "DELIVERY", "Medium"

    # Retain ML predictions if no rule matches
    return predicted_category, predicted_priority
