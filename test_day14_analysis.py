
import json

from support.ticket_analyzer import analyze_ticket
from support.ticket_rules import apply_ticket_rules
import time

messages = [
    "The app closes unexpectedly every time I launch it.",

    "Please cancel my recent order.",

    "I cannot log into my account.",

    "I was charged twice for the same order.",

    "Could you please return my money?",

    "Where is my package?",

    "I am tired of contacting support again and again."
]


for index, message in enumerate(messages, start=1):

    print(f"\n=== TICKET {index} ===")

    print("Message:", message)

    start_time = time.perf_counter()

    analysis = analyze_ticket(message)

    elapsed_time = time.perf_counter() - start_time

    print(f"AI response time: {elapsed_time:.2f} seconds")

    final_result = apply_ticket_rules(
        analysis,
        message
    )

    print(
        json.dumps(
            final_result,
            indent=4
        )
    )
