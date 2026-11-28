
import requests
import json
import time


URL = "http://localhost:5678/webhook/test"


tickets = [
    {
        "ticket_id": 4001,
        "conversation_id": "day14_payment",
        "message": "My payment failed but money was deducted. I need a refund."
    },
    {
        "ticket_id": 4002,
        "conversation_id": "day14_order",
        "message": "What is the tracking number for order 1002?"
    },
    {
        "ticket_id": 4003,
        "conversation_id": "day14_order",
        "message": "What is its total amount?"
    },
    {
        "ticket_id": 4004,
        "conversation_id": "day14_complaint",
        "message": "I contacted support 3 times and my issue is still not resolved."
    }
]


for ticket in tickets:

    print(f"\n=== TICKET {ticket['ticket_id']} ===")

    print("Message:", ticket["message"])

    start_time = time.perf_counter()

    try:

        response = requests.post(
            URL,
            json=ticket,
            timeout=600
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

        print("Request failed:", error)
