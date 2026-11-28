from ollama import Client
from pydantic import ValidationError

from support.ai_models import TicketAnalysis
from support.classifier import apply_business_rules



client = Client(host="http://localhost:11434")

system_prompt = """
You are a customer support ticket classifier.

Classify the customer's message into ALL relevant categories.

Category rules:
- Payment: Failed payments, duplicate charges,
  transaction issues.
- Refund: Requests for money back or refunds.
- Cancellation: Requests to cancel orders.
- Technical Support: App crashes, login errors,
  software problems.
- General: General questions that do not fit
  the other categories.

IMPORTANT:
- A message can have multiple categories.
- "Payment failed and I need a refund" must be
  classified as ["Payment", "Refund"].
- Never classify complaints as Positive sentiment.
- Sentiment must be Positive, Neutral, or Frustrated.
- Only recommend human review when the issue is
  urgent, financially sensitive, or repeatedly unresolved.
- Return only valid JSON matching the schema.
"""
def analyze_ticket(message):
    for attempt in range(2):
        response = client.chat(
            model="qwen3:1.7b",
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": message
                }
            ],
            format=TicketAnalysis.model_json_schema(),
            think=False,
            options={
                "temperature": 0,
                "num_predict": 1000
            }
        )

        try:
            analysis = TicketAnalysis.model_validate_json(
                response.message.content
            )

            return apply_business_rules(analysis, message)

        except ValidationError as error:
            print(
                f"Attempt {attempt + 1} failed:",
                error
            )

    return None