import requests

payload = {
    "message": "Where is my order 1002?",
    "order_id": 1002,
    "requires_human": False
}

response = requests.post(
    "http://127.0.0.1:8000/generate-reply",
    json=payload,
    timeout=120
)

response.raise_for_status()

print(response.json())