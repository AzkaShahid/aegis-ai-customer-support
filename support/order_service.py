import json
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent.parent
ORDERS_FILE = BASE_DIR / "data" / "orders.json"


def get_order_status(order_id: int):
    with open(ORDERS_FILE, "r", encoding="utf-8") as file:
        orders = json.load(file)

    for order in orders:
        if order["order_id"] == order_id:
            return {
                "found": True,
                "order_id": order["order_id"],
                "status": order["status"],
                "tracking_number": order["tracking_number"]
            }

    return {
        "found": False,
        "message": "Order not found"
    }
    
def get_order_total(order_id: int):
    with open(ORDERS_FILE, "r", encoding="utf-8") as file:
        orders = json.load(file)

    for order in orders:
        if order["order_id"] == order_id:
            return {
                "found": True,
                "order_id": order_id,
                "total": order["total"],
                "currency": order.get("currency")
            }

    return {
        "found": False,
        "message": "Order not found"
    }
    

def extract_order_id(message):
    match = re.search(
        r"\border\s*#?\s*(\d+)\b",
        message,
        re.IGNORECASE
    )

    if match:
        return int(match.group(1))

    return None