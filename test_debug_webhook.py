import requests

url = "http://localhost:5678/webhook-test/debug-response"

payload = {
    "ticket_id": 101,
    "message": "Testing webhook response",
    "priority": "High"
}

try:
    response = requests.post(
        url,
        json=payload,
        timeout=30
    )

    print("\n=== WEBHOOK DEBUG ===")
    print("Status Code:", response.status_code)
    print("Content Type:", response.headers.get("Content-Type"))
    print("Raw Response:", repr(response.text))
    print("Response Length:", len(response.content))

    response.raise_for_status()

    if response.text.strip():
        print("\nSUCCESS: n8n returned a response.")
    else:
        print("\nWARNING: n8n returned an empty response.")

except requests.exceptions.RequestException as error:
    print("Request failed:", error)