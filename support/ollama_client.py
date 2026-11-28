
import time
import requests
from support.logger import get_logger

from support.config import (
    OLLAMA_URL,
    MODEL,
    MAX_ATTEMPTS,
    REQUEST_TIMEOUT,
    RETRY_DELAY
)



class OllamaUnavailableError(Exception):
    pass

logger = get_logger(__name__)

def call_ollama(messages, response_format=None):

    for attempt in range(1, MAX_ATTEMPTS + 1):
        payload = {
    "model": MODEL,
    "messages": messages,
    "stream": False,
    "think": False,
    "options": {
        "temperature": 0.1
    }
}

        if response_format is not None:
            payload["format"] = response_format

        try:
            response = requests.post(
                OLLAMA_URL,
                json=payload,
                timeout=REQUEST_TIMEOUT
            )

            response.raise_for_status()

            reply = response.json()["message"]["content"]

            if not isinstance(reply, str) or not reply.strip():
                raise ValueError("Ollama returned an empty reply")

            return reply.strip()

        except (
            requests.exceptions.ConnectionError,
            requests.exceptions.Timeout
        ) as error:

            logger.warning(
                "Ollama attempt %s failed: %s",
                attempt,
                error
            )
            logger.info(
                "Calling Ollama model %s, attempt %s",
                MODEL,
                attempt
            )

            if attempt < MAX_ATTEMPTS:
                time.sleep(RETRY_DELAY)

        except (
            requests.exceptions.HTTPError,
            ValueError,
            KeyError,
            TypeError
        ) as error:

            raise OllamaUnavailableError(
                f"Ollama returned an invalid response: {error}"
            ) from error

    logger.error("Ollama unavailable after all retry attempts")
    raise OllamaUnavailableError(
        "Ollama unavailable after retry attempts"
    )
