
from support.conversation_agent import chat_with_memory

conversation_id = "customer_001"

print("=== MESSAGE 1 ===")

result = chat_with_memory(
    conversation_id,
    "Where is my order 1002?"
)

print("Reply:", result["reply"])
print("Active Order:", result["active_order_id"])


print("\n=== MESSAGE 2 ===")

result = chat_with_memory(
    conversation_id,
    "When will it arrive?"
)

print("Reply:", result["reply"])
print("Active Order:", result["active_order_id"])


print("\n=== MESSAGE 3 ===")

result = chat_with_memory(
    conversation_id,
    "What is its tracking number?"
)

print("Reply:", result["reply"])
print("Active Order:", result["active_order_id"])
