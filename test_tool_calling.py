from support.order_service import extract_order_id
from support.tool_assistant import chat_with_tools

test_messages = [
    "Can you tell me the status and total amount of order 1002?"
]

for message in test_messages:
    print("\nCustomer:", message)
    print("AI:", chat_with_tools(message))
    