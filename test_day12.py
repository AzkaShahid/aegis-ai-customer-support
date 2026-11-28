
from unittest.mock import patch
import requests

from support.conversation_agent import chat_with_memory


def simulate_connection_failure(*args, **kwargs):
    raise requests.exceptions.ConnectionError(
        "Simulated Ollama connection failure"
    )


with patch(
    "support.ollama_client.requests.post",
    side_effect=simulate_connection_failure
):

    result = chat_with_memory(
        conversation_id="day12_failure_test",
        message="Where is my order 1002?"
    )

print("\n=== DAY 12 FAILURE TEST ===")
print("Reply:", result["reply"])
print("Requires Human:", result["requires_human"])
print("Response Type:", result["response_type"])
print("Auto Reply:", result["auto_reply"])
