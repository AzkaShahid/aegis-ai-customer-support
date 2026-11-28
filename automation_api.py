import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal
from fastapi import HTTPException
from support.response_generator import generate_response
from support.order_context import get_order_context
from fastapi import FastAPI
from pydantic import BaseModel, Field
from support.conversation_agent import chat_with_memory
from fastapi import Depends
from support.security import verify_api_key
from support.ticket_analyzer import analyze_ticket
from support.ticket_rules import apply_ticket_rules
from pydantic import Field

app = FastAPI(title="Customer Support Automation API")

BASE_DIR = Path(__file__).resolve().parent
TICKETS_FILE = BASE_DIR / "data" / "automation_tickets.json"
NOTIFICATIONS_FILE = BASE_DIR / "data" / "notifications.json"

class AnalyzeTicketRequest(BaseModel):

    ticket_id: int

    conversation_id: str = Field(min_length=1)

    message: str = Field(
        min_length=1,
        max_length=5000
    )

    order_id: int | None = None
    
class IncomingTicket(BaseModel):
    ticket_id: int
    message: str = Field(min_length=1)
    categories: list[str]
    priority: Literal["High", "Medium", "Low"]
    requires_human: bool
    conversation_id: str | None = None
order_id: int | None = None
sentiment: str | None = None
confidence: float | None = None
analysis_status: str | None = None

escalation_reasons: list[str] = Field(
    default_factory=list
)


class NotificationRequest(BaseModel):
    ticket_id: int
    message: str = Field(min_length=1)
    priority: Literal["High", "Medium", "Low"]


def append_record(path: Path, record: dict):
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        with open(path, "r", encoding="utf-8") as file:
            records = json.load(file)
    else:
        records = []

    records.append(record)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)




@app.post(
    "/tickets",
    dependencies=[Depends(verify_api_key)]
)
def save_ticket(ticket: IncomingTicket):
    try:
        # Step 1: Load existing tickets
        if TICKETS_FILE.exists():
            with open(TICKETS_FILE, "r", encoding="utf-8") as file:
                tickets = json.load(file)
        else:
            tickets = []

        # Step 2: Check for duplicate ticket IDs
        for existing_ticket in tickets:
            if existing_ticket["ticket_id"] == ticket.ticket_id:
                raise HTTPException(
                    status_code=409,
                    detail=f"Ticket {ticket.ticket_id} already exists"
                )

        # Step 3: Prepare new ticket
        record = {
            **ticket.model_dump(),
            "created_at": datetime.now(timezone.utc).isoformat()
        }

        # Step 4: Save the ticket using your existing function
        append_record(TICKETS_FILE, record)

        return {
            "success": True,
            "ticket_id": ticket.ticket_id,
            "saved": True
        }

    except HTTPException:
        # Preserve the intended HTTP error status
        raise

    except Exception as error:
        print("TICKET SAVE ERROR:", repr(error))
        raise HTTPException(
            status_code=500,
            detail="Failed to save ticket"
        ) from error


@app.post(
    "/notify",
    dependencies=[Depends(verify_api_key)]
)
def notify_agent(notification: NotificationRequest):
    record = {
        **notification.model_dump(),
        "notification_type": "Human Review",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    append_record(NOTIFICATIONS_FILE, record)

    return {
        "success": True,
        "ticket_id": notification.ticket_id,
        "notification_status": "Logged"
    }
    
class AIReplyRequest(BaseModel):
    message: str
    order_id: int | None = None
    requires_human: bool = False


@app.post(
    "/generate-reply",
    dependencies=[Depends(verify_api_key)]
)
def generate_ai_reply(request: AIReplyRequest):

    # Human escalation takes priority
    if request.requires_human:
        return generate_response(
            message=request.message,
            requires_human=True
        )

    order_info = None

    if request.order_id is not None:
        order_info = get_order_context(request.order_id)

        if order_info is None:
            return {
                "reply": (
                    f"I couldn't find order #{request.order_id}. "
                    "Please verify your order ID."
                ),
                "response_type": "Order Not Found",
                "auto_reply": True
            }

    return generate_response(
        message=request.message,
        order_info=order_info,
        requires_human=False
    )
    
class ChatRequest(BaseModel):
    conversation_id: str
    message: str



@app.post(
    "/chat",
    dependencies=[Depends(verify_api_key)]
)
def chat(request: ChatRequest):

    result = chat_with_memory(
        conversation_id=request.conversation_id,
        message=request.message
    )

    return {
        "success": True,
        "conversation_id": request.conversation_id,
        "reply": result["reply"],
        "active_order_id": result["active_order_id"],
        "requires_human": result.get(
            "requires_human", False
        ),
        "response_type": result.get(
            "response_type", "AI Generated"
        ),
        "auto_reply": result.get(
            "auto_reply", True
        )
    }
    

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AI Customer Support API",
        "version": "1.0.0"
    }
    
@app.post(
    "/analyze-ticket",
    dependencies=[Depends(verify_api_key)]
)
def analyze_customer_ticket(
    request: AnalyzeTicketRequest
):

    analysis = analyze_ticket(
        request.message
    )

    final_analysis = apply_ticket_rules(
        analysis,
        request.message
    )

    return {
        "success": True,
        "ticket_id": request.ticket_id,
        "conversation_id": request.conversation_id,
        "message": request.message,
        "order_id": request.order_id,
        **final_analysis
    }
