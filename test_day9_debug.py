import requests

ticket = {
    "ticket_id": 2090,
    "conversation_id": "day13_final_auth_test",
    "message": "What is the tracking number for order 1002?",
    "order_id": 1002,
    "categories": ["General"],
    "priority": "Low",
    "requires_human": False
}
response = requests.post(
    "http://localhost:5678/webhook/test",
    json=ticket,
    timeout=120
)

print("Status:", response.status_code)
print("Response:", response.text)

response.raise_for_status()