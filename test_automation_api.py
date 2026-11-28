import requests

ticket = {
    "ticket_id": 220,
    "message": "My payment is failing.i need refund",
    "categories": ["General"],
    "priority": "Low",
    "requires_human": True
}
          

response = requests.post(
    "http://127.0.0.1:8000/tickets",
    json=ticket,
    timeout=10
)

print("Status Code:", response.status_code)
print("Response Body:", response.text)

response.raise_for_status()

print("Parsed JSON:", response.json())