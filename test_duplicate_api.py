
import requests

ticket = {
    "ticket_id": 1001,
    "message": "Thank you for your help.",
    "categories": ["General"],
    "priority": "Low",
    "requires_human": False
}

response = requests.post(
    "http://127.0.0.1:8000/tickets",
    json=ticket,
    timeout=10
)

print("FastAPI Status:", response.status_code)
print("FastAPI Response:", response.text)
