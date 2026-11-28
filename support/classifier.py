def classify_ticket(message):
    text = message.lower()
    categories = []

    if "payment" in text:
        categories.append("Payment")

    if "refund" in text:
        categories.append("Refund")

    if "cancel" in text:
        categories.append("Cancellation")

    if "technical" in text or "support" in text:
        categories.append("Technical Support")

    if not categories:
        categories.append("General")

    return categories


def assign_priority(categories):
    priority_map = {
        "Payment": "High",
        "Refund": "High",
        "Cancellation": "Medium",
        "Technical Support": "Medium",
        "General": "Low"
    }

    if any(priority_map.get(c) == "High" for c in categories):
        return "High"

    if any(priority_map.get(c) == "Medium" for c in categories):
        return "Medium"

    return "Low"

def apply_business_rules(analysis, message):
    priority_map = {
        "Payment": "High",
        "Refund": "High",
        "Cancellation": "Medium",
        "Technical Support": "Medium",
        "General": "Low"
    }

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    analysis.priority = min(
        (priority_map[category]
         for category in analysis.categories),
        key=lambda priority: priority_order[priority]
    )

    if analysis.priority == "High":
        analysis.requires_human = True

    # Repeated unresolved complaints
    repeated_complaint_keywords = [
        "contacted support",
        "multiple times",
        "three times",
        "several times",
        "still missing",
        "still not resolved"
    ]

    text = message.lower()

    if any(
        keyword in text
        for keyword in repeated_complaint_keywords
    ):
        analysis.requires_human = True

    return analysis