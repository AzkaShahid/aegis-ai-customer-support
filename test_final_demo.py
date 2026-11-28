"""Aegis AI end-to-end demonstration. Run with FastAPI, Ollama and n8n active."""
import time
import uuid
import requests

URL = "http://localhost:5678/webhook/test"
run_id = uuid.uuid4().hex[:12]
base_id = time.time_ns() // 1000
cases = [
    ("Order tracking", "order", "What is the tracking number for order 1002?", "reply", "TRK-1002"),
    ("Conversation memory", "order", "What is its total amount?", "reply", "4500"),
    ("Order status", "order", "Has my order been shipped?", "reply", "shipped"),
    ("Missing order ID", "missing", "Where is my order?", "reply", "order"),
    ("Unknown order", "unknown", "Can you check order 9999?", "reply", "9999"),
    ("Payment and refund", "payment", "My payment failed but money was deducted. I need a refund.", "human", None),
    ("Repeated complaint", "complaint", "I contacted support 3 times and my issue is still not resolved.", "human", None),
]

passed = 0
total_time = 0.0
print("=" * 65)
print("AEGIS AI | FINAL CUSTOMER SUPPORT DEMONSTRATION")
print("=" * 65)
for i, (title, conversation, question, expected, keyword) in enumerate(cases, 1):
    ticket_id = base_id + i
    payload = {"ticket_id": ticket_id, "conversation_id": f"demo_{run_id}_{conversation}", "message": question}
    print(f"\n[{i}/{len(cases)}] {title}")
    print("-" * 65)
    print(f"Customer: {question}")
    start = time.perf_counter()
    ok = False
    try:
        response = requests.post(URL, json=payload, timeout=600)
        response.raise_for_status()
        data = response.json()
        if not isinstance(data, dict):
            raise ValueError("Expected a JSON object from the webhook")
        if data.get("notification_status") == "Logged" and data.get("success") is True:
            print("System: Your request has been flagged for human review.")
            print("Routing: Human review (notification logged locally)")
            ok = expected == "human" and data.get("ticket_id") == ticket_id
        elif data.get("success") is True and isinstance(data.get("reply"), str):
            reply = data["reply"]
            print(f"Aegis AI: {reply}")
            print(f"Response type: {data.get('response_type', 'Unknown')}")
            print(f"Active order: {data.get('active_order_id')}")
            print(f"Auto reply: {data.get('auto_reply')}")
            normalized = reply.lower().replace(",", "").replace("*", "")
            ok = (expected == "reply" and data.get("requires_human") is False
                  and data.get("auto_reply") is True and keyword.lower() in normalized)
            if conversation == "order":
                ok = ok and data.get("active_order_id") == 1002
        else:
            print(f"Unexpected response: {data}")
        for field in ("categories", "priority", "sentiment", "escalation_reasons"):
            if field in data:
                print(f"{field}: {data[field]}")
        print(f"HTTP status: {response.status_code}")
    except (requests.RequestException, ValueError) as error:
        print(f"Request failed: {error}")
    elapsed = time.perf_counter() - start
    total_time += elapsed
    passed += int(ok)
    print(f"Response time: {elapsed:.2f}s")
    print(f"Test: {'PASS' if ok else 'FAIL'}")

print("\n" + "=" * 65)
print("FINAL TEST SUMMARY")
print(f"Total: {len(cases)} | Passed: {passed} | Failed: {len(cases)-passed}")
print(f"Average response time: {total_time / len(cases):.2f}s")
print("Note: classification metadata is shown only if returned by n8n.")
print("=" * 65)
