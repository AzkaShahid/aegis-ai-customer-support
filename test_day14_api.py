
import requests
import json
import time

from support.config import API_KEY


URL = "http://127.0.0.1:8000/analyze-ticket"


headers = {
    "X-API-Key": API_KEY
}


tickets = [
    {
        "ticket_id": 3001,
        "conversation_id": "day14_customer_001",
        "message": "My payment failed and I need a refund."
    },
    {
        "ticket_id": 3002,
        "conversation_id": "day14_customer_002",
        "message": "What is the tracking number for order 1002?"
    },
    {
        "ticket_id": 3003,
        "conversation_id": "day14_customer_003",
        "message": "The app crashes whenever I open it."
    }
]


for ticket in tickets:

    print(f"\n=== TICKET {ticket['ticket_id']} ===")

    start_time = time.perf_counter()

    try:

        response = requests.post(
            URL,
            json=ticket,
            headers=headers,
            timeout=270
        )

        elapsed = time.perf_counter() - start_time

        print("Status:", response.status_code)

        print(f"Response time: {elapsed:.2f}s")

        response.raise_for_status()

        print(
            json.dumps(
                response.json(),
                indent=4
            )
        )

    except requests.exceptions.RequestException as error:

        print("API Error:", error)
