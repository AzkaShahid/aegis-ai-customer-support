
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434/api/chat"
)

MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen3:1.7b"
)

MAX_ATTEMPTS = int(
    os.getenv("MAX_ATTEMPTS", "2")
)

REQUEST_TIMEOUT = int(
    os.getenv("REQUEST_TIMEOUT", "120")
)

RETRY_DELAY = int(
    os.getenv("RETRY_DELAY", "2")
)

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

DATA_DIR = BASE_DIR / "data"

API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise RuntimeError("API_KEY is not configured")
