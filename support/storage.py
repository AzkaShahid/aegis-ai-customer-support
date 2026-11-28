import json
import logging
from pathlib import Path


def load_tickets(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError) as error:
        logging.error("Unable to load tickets: %s", error)
        raise


def save_tickets(filepath, tickets):
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(tickets, file, indent=4)