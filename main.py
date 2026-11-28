from pathlib import Path

from support.classifier import classify_ticket, assign_priority
from support.validators import validate_amount
from support.storage import load_tickets, save_tickets
from support.reports import generate_report


BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "data" / "tickets.json"
output_file = BASE_DIR / "data" / "processed_tickets.json"

tickets = load_tickets(input_file)

processed_tickets = []

for ticket in tickets:
    categories = classify_ticket(ticket["message"])
    priority = assign_priority(categories)
    amount = validate_amount(ticket["order_amount"])

    processed_tickets.append({
        "name": ticket["name"],
        "message": ticket["message"],
        "categories": categories,
        "priority": priority,
        "order_amount": amount
    })

save_tickets(output_file, processed_tickets)

generate_report(processed_tickets)