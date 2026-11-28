
import json
from pathlib import Path

MEMORY_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "conversations.json"
)


def load_memory():
    if not MEMORY_FILE.exists():
        return {}

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_memory(memory):
    MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4)


def get_conversation(conversation_id):
    memory = load_memory()

    return memory.get(
        conversation_id,
        {
            "active_order_id": None,
            "messages": []
        }
    )


def update_conversation(
    conversation_id,
    active_order_id,
    user_message,
    assistant_reply
):
    memory = load_memory()

    conversation = memory.get(
        conversation_id,
        {
            "active_order_id": None,
            "messages": []
        }
    )

    conversation["active_order_id"] = active_order_id

    conversation["messages"].append({
        "role": "user",
        "content": user_message
    })

    conversation["messages"].append({
        "role": "assistant",
        "content": assistant_reply
    })

    # Keep only the last 10 messages
    conversation["messages"] = conversation["messages"][-10:]

    memory[conversation_id] = conversation

    save_memory(memory)
