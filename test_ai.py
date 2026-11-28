from support.ai_assistant import generate_support_response

# message = """
# My payment failed but the money was deducted.
# I need a refund immediately.
# """

# reply = generate_support_response(message)

# print("Customer:", message)
# print("AI Assistant:", reply)

test_messages = [
    "What are your store opening hours?",
    "I want a refund. Will I receive it tomorrow?",
    "I've contacted support three times about my missing order."
]

for message in test_messages:
    print("\nCustomer:", message)
    print("AI:", generate_support_response(message))