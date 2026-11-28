
from support.response_validator import (
    validate_ai_response,
    UnsafeResponseError
)

order_info = {
    "order_id": 1002,
    "status": "Shipped",
    "tracking_number": "TRK-1002"
}

test_replies = [
    "Your order has shipped. Tracking number: TRK-1002.",
    "Please check your email for tracking updates.",
    "You can use the tracking link provided.",
    "Your delivery is scheduled for tomorrow."
]

for reply in test_replies:
    try:
        result = validate_ai_response(reply, order_info)
        print("SAFE:", result)

    except UnsafeResponseError as error:
        print("BLOCKED:", error)
