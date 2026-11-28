import requests

URL = "http://127.0.0.1:8000/chat"
CONVERSATION_ID = "customer_day11_api_test"

messages = [
    "Where is my order 1002?",
    "When will it arrive?",
    "What is its tracking number?"
]

for message in messages:
    response = requests.post(
        URL,
        json={
            "conversation_id": CONVERSATION_ID,
            "message": message
        },
        timeout=120
    )

    response.raise_for_status()
    result = response.json()

    print("\nCustomer:", message)
    print("AI:", result["reply"])
    print("Active Order:", result["active_order_id"])