
import re


class UnsafeResponseError(Exception):
    pass


def validate_ai_response(reply, order_info):

    if not reply or not reply.strip():
        raise UnsafeResponseError("Empty AI response")

    if not isinstance(order_info, dict):
        raise UnsafeResponseError(
            "Verified order information is missing"
        )

    tracking_url = order_info.get("tracking_url")
    delivery_date = order_info.get("delivery_date")
    email_notifications = order_info.get(
        "email_notifications_enabled", False
    )

    if not tracking_url:
        if re.search(
            r"tracking link|tracking url",
            reply,
            re.IGNORECASE
        ):
            raise UnsafeResponseError(
                "Unverified tracking link mentioned"
            )

    if not delivery_date:
        if re.search(
            r"will arrive on|delivery is scheduled for",
            reply,
            re.IGNORECASE
        ):
            raise UnsafeResponseError(
                "Unverified delivery date mentioned"
            )

    if not email_notifications:
        if re.search(
            r"check your email|email updates|email notification",
            reply,
            re.IGNORECASE
        ):
            raise UnsafeResponseError(
                "Unverified email notification mentioned"
            )

    return reply
