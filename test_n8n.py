import requests

url = "http://localhost:5678/webhook-test/test"

ticket = {
    "ticket_id": 101,
    "message": "My payment failed and I need a refund.",
    "categories": ["Payment", "Refund"],
    "priority": "High",
    "requires_human": True
}

response = requests.post(
    url,
    json=ticket,
    timeout=30
)

print("Status code:", response.status_code)
print("Content type:", response.headers.get("Content-Type"))
print("Raw response:", repr(response.text))

response.raise_for_status()

if response.text.strip():
    try:
        data = response.json()

        print("Parsed JSON:", data)

        routing_status = data.get("routing_status")

        if routing_status == "Human Review Required":
            print("SUCCESS: Ticket routed for human review.")

        elif routing_status == "Standard Processing":
            print("SUCCESS: Ticket routed for standard processing.")

        else:
            print("WARNING: No routing status returned.")

    except requests.exceptions.JSONDecodeError:
        print("ERROR: Invalid JSON response.")
else:
    print("ERROR: Empty response from n8n.")