from support.ai_classifier import analyze_ticket


messages = [
    "I've contacted support three times about my missing order."
]


for message in messages:
    print("\nCustomer:", message)

    result = analyze_ticket(message)

    if result is not None:
        print(result.model_dump_json(indent=2))
    else:
        print("Unable to analyze ticket.")