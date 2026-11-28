
from support.config import (
    OLLAMA_URL,
    MODEL,
    MAX_ATTEMPTS,
    REQUEST_TIMEOUT,
    RETRY_DELAY,
    LOG_LEVEL
)

print("=== CONFIGURATION TEST ===")

print("Ollama URL:", OLLAMA_URL)
print("Model:", MODEL)
print("Max Attempts:", MAX_ATTEMPTS)
print("Request Timeout:", REQUEST_TIMEOUT)
print("Retry Delay:", RETRY_DELAY)
print("Log Level:", LOG_LEVEL)

print("Max Attempts Type:", type(MAX_ATTEMPTS))
