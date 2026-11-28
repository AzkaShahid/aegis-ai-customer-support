import logging

from support.api_client import get_customer
from support.classifier import classify_ticket, assign_priority

customer = get_customer(1)

if customer is not None:
    message = "My payment failed and I need a refund"

    categories = classify_ticket(message)
    priority = assign_priority(categories)

    support_ticket = {
        "customer_id": customer["id"],
        "customer_name": customer["name"],
        "customer_email": customer["email"],
        "message": message,
        "categories": categories,
        "priority": priority,
    }

    print("\n===== API SUPPORT TICKET =====")

    for key, value in support_ticket.items():
        print(f"{key}: {value}")

    order = {
        "order_id": 12345,
        "customer_id": 7,
        "status": "Shipped",
        "total": 4500,
        "tracking_number": "PK123456",
    }
    def get_order_summary(order):
        tracking = order.get("tracking_number", "Not available")
        print("\n===== ORDER SUMMARY =====")
        print(f"order {order['order_id']} is shipped. TOtal: {order['total']}. Tracking: {tracking}")
        
    get_order_summary(order)

