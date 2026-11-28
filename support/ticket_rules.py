
def apply_ticket_rules(analysis, message):

    priority_map = {
        "Payment": "High",
        "Refund": "High",
        "Cancellation": "Medium",
        "Technical Support": "Medium",
        "General": "Low"
    }

    categories = analysis["categories"]

    priority = "Low"

    if any(
        priority_map.get(category) == "High"
        for category in categories
    ):
        priority = "High"

    elif any(
        priority_map.get(category) == "Medium"
        for category in categories
    ):
        priority = "Medium"

    requires_human = priority == "High"

    escalation_reasons = []

    if requires_human:
        escalation_reasons.append(
            "High priority ticket"
        )

    text = message.lower()

    repeated_complaint_keywords = [
        "contacted support multiple times",
        "contacted support three times",
        "contacted support 3 times",
        "still not resolved",
        "complained before",
        "again and again"
    ]

    if any(
        keyword in text
        for keyword in repeated_complaint_keywords
    ):
        requires_human = True

        escalation_reasons.append(
            "Repeated customer complaint"
        )

    if analysis["confidence"] < 0.6:
        requires_human = True

        escalation_reasons.append(
            "Low classification confidence"
        )

    if analysis["analysis_status"] == "Fallback":
        requires_human = True

        escalation_reasons.append(
            "AI classification failed"
        )

    return {
        **analysis,
        "priority": priority,
        "requires_human": requires_human,
        "escalation_reasons": escalation_reasons
    }
