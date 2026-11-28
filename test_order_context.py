from support.order_context import get_order_context
from support.response_generator import generate_response

order = get_order_context(1002)

result = generate_response(
    message="Where is my order 1002?",
    order_info=order,
    requires_human=False
)

print(result["reply"])