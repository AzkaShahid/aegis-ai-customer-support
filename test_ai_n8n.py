import requests
from support.ai_classifier import analyze_ticket

message = "I've contacted support three times about my missing order."

# Step 1: Classify the ticket using Ollama
analysis = analyze_ticket(message)

if analysis is None:
    raise RuntimeError("AI classification failed.")

# Step 2: Prepare the ticket
ticket = {
    "ticket_id": 102,
    "message": message,
    **analysis.model_dump()
}

print("AI Priority:", ticket["priority"])
print("Requires Human:", ticket["requires_human"])

# Step 3: Send to n8n
response = requests.post(
    "http://localhost:5678/webhook-test/test",
    json=ticket,
    timeout=30
)

response.raise_for_status()

# Step 4: Check the automation result
data = response.json()

print("n8n Response:", data)
print("Routing Status:", data.get("routing_status"))