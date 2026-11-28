
import requests

from support.config import API_KEY

URL = "http://127.0.0.1:8000/chat"

payload = {
    "conversation_id": "day13_security_test",
    "message": "What is the tracking number for order 1002?"
}

print("=== TEST 1: Missing API Key ===")

response = requests.post(
    URL,
    json=payload,
    timeout=90
)

print("Status:", response.status_code)
print("Response:", response.json())


print("\n=== TEST 2: Invalid API Key ===")

response = requests.post(
    URL,
    json=payload,
    headers={
        "X-API-Key": "incorrect-key"
    },
    timeout=90
)

print("Status:", response.status_code)
print("Response:", response.json())


print("\n=== TEST 3: Valid API Key ===")

response = requests.post(
    URL,
    json=payload,
    headers={
        "X-API-Key": API_KEY
    },
    timeout=90
)

print("Status:", response.status_code)
print("Response:", response.json())
