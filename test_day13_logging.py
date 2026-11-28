
from support.logger import get_logger

logger = get_logger(__name__)

logger.debug("Testing debug logging")

logger.info("Customer support system started")

logger.warning("Ollama connection is slow")

logger.error("AI response validation failed")

logger.critical("Application service unavailable")
