
import secrets

from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader

from support.config import API_KEY
from support.logger import get_logger

logger = get_logger(__name__)

api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def verify_api_key(
    received_key: str = Security(api_key_header)
):
    if not received_key or not secrets.compare_digest(
        received_key.encode("utf-8"),
        API_KEY.encode("utf-8")
    ):
        logger.warning("Unauthorized API access attempt")

        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key"
        )

    return True
