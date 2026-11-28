from typing import Literal
from pydantic import (
    BaseModel,
    Field,
    field_validator
)


class TicketAnalysis(BaseModel):
    categories: list[
        Literal[
            "Payment",
            "Refund",
            "Cancellation",
            "Technical Support",
            "General"
        ]
    ] = Field(min_length=1)

    priority: Literal["High", "Medium", "Low"]

    sentiment: Literal[
        "Positive",
        "Neutral",
        "Frustrated"
    ]

    requires_human: bool

    confidence: float = Field(ge=0, le=1)

    reason: str = Field(min_length=5)
    @field_validator("confidence", mode="before")
    @classmethod
    def normalize_confidence(cls, value):
        if isinstance(value, (int, float)):
            if 1 < value <= 1.000001:
                return 1.0

            if -0.000001 <= value < 0:
                return 0.0

        return value