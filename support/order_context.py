
import json
from pathlib import Path

ORDERS_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "orders.json"
)


def get_order_context(order_id):
    with open(ORDERS_FILE, "r", encoding="utf-8") as file:
        orders = json.load(file)

    # Assumes orders.json contains a list of order objects
    for order in orders:
        if str(order.get("order_id")) == str(order_id):
            return order

    return None
