import json
from ollama import Client

from support.order_service import get_order_status
from support.order_service import get_order_total


client = Client(host="http://localhost:11434")

order_tools = [
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": "Look up an order's current status and tracking number using its order ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "integer",
                        "description": "The customer's order ID"
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
        "name": "get_order_total",
        "description": "Look up the total amount for an order using its order ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "integer",
                    "description": "The customer's order ID"
                }
            },
            "required": ["order_id"]
        }
        }
    }
]
system_prompt = """
You are a customer support assistant with access to an order database.

IMPORTANT RULES:

1. For order status or tracking questions,
   call get_order_status.
2. For order price or total amount questions,
   call get_order_total.
3. If the customer asks about both status and total,
   call both tools.
4. If the order ID is missing, ask for it.
5. Never invent order data, currency, or tracking details.
6. Only report information returned by tools.
7. If the order is not found, explain that clearly.
8. Keep responses concise and professional.
9. Never mention a tracking link unless an actual tracking URL
  is included in the verified order information.
"""

def chat_with_tools(message):
    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": message
        }
    ]

    response = client.chat(
        model="qwen3:1.7b",
        messages=messages,
        tools=order_tools,
        think=False,
        options={"temperature": 0}
    )
    print("\nDEBUG: Tool calls:", response.message.tool_calls)

    if not response.message.tool_calls:
        return response.message.content

    messages.append(response.message)

    for tool_call in response.message.tool_calls:
        tool_name = tool_call.function.name
        if tool_name not in ("get_order_status", "get_order_total"):
            return "I couldn't complete that request."

        arguments = tool_call.function.arguments

        order_id = arguments.get("order_id")

        if type(order_id) is not int or order_id <= 0:
            return "Please provide a valid order ID."

        if tool_name == "get_order_status":
            result = get_order_status(order_id)
        else:
            result = get_order_total(order_id)

        messages.append({
            "role": "tool",
            "tool_name": tool_name,
            "content": json.dumps(result)
        })

    final_response = client.chat(
        model="qwen3:1.7b",
        messages=messages,
        think=False,
        options={"temperature": 0}
    )

    return final_response.message.content