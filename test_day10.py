
from support.response_generator import generate_response

# Test 1: Customer asks about an existing order
result = generate_response(
    message="Where is my order 1002?",
    order_info={
        "order_id": 1002,
        "status": "Shipped",
        "tracking_number": "TRK-1002",
        "total": 4500,
        "currency": "PKR"
    },
    requires_human=False
)

print("=== TEST 1: ORDER STATUS ===")
print("Reply:", result["reply"])
print("Response Type:", result["response_type"])
print("Auto Reply:", result["auto_reply"])


# Test 2: Repeated complaint
result = generate_response(
    message="I've complained four times about my refund!",
    requires_human=True
)

print("\n=== TEST 2: HUMAN ESCALATION ===")
print("Reply:", result["reply"])
print("Response Type:", result["response_type"])
print("Auto Reply:", result["auto_reply"])


# Test 3: Missing order information
result = generate_response(
    message="Where is my order?",
    requires_human=False
)

print("\n=== TEST 3: MISSING INFORMATION ===")
print("Reply:", result["reply"])
print("Response Type:", result["response_type"])
print("Auto Reply:", result["auto_reply"])
