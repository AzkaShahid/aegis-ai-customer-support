from support.conversation_agent import chat_with_memory

result = chat_with_memory(
    conversation_id="day12_validation_test",
    message="Where is my order 1002?"
)

print("\n=== DAY 12 VALIDATION TEST ===")
print("Reply:", result["reply"])
print("Requires Human:", result["requires_human"])
print("Response Type:", result["response_type"])
print("Auto Reply:", result["auto_reply"])