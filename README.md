# Aegis AI — Intelligent Customer Support Automation

An intelligent AI-powered customer support automation system that automatically classifies customer inquiries, assigns ticket priorities, identifies sentiment, generates contextual responses, and escalates complex issues for human review.

Built using Python, FastAPI, n8n, and locally hosted large language models through Ollama.

## Key Features

- AI-powered multi-category ticket classification
- Automated sentiment analysis
- Rule-based priority assignment
- Intelligent human escalation
- Repeated complaint detection
- Context-aware AI response generation
- Persistent conversation memory
- Verified order information retrieval
- Structured LLM outputs with Pydantic
- AI response validation
- Automatic fallback and retry mechanisms
- Duplicate ticket prevention
- API key authentication
- Centralized environment configuration
- Rotating application logs
- HTTP error handling
- Automated n8n production webhook

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend and business logic |
| FastAPI | REST API development |
| n8n | Workflow automation |
| Ollama | Local LLM inference |
| Qwen3 1.7B | Classification and response generation |
| Pydantic | Structured output and data validation |
| JSON | Local persistent storage |
| Requests | HTTP communication |
| Python-dotenv | Environment configuration |

## How It Works

1. A customer message is received through an n8n webhook.
2. FastAPI sends the message to the local AI classification model.
3. The AI identifies categories, sentiment, and classification confidence.
4. Business rules determine priority and human escalation requirements.
5. The ticket is validated and stored with duplicate prevention.
6. High-priority tickets and repeated complaints are routed to human review.
7. Eligible tickets are processed by a conversational AI agent using previous messages and verified order information.
8. AI-generated responses are validated before being returned.
9. Failed or rejected AI responses are escalated for human review.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | API liveness check |
| POST | /analyze-ticket | Automatic ticket classification |
| POST | /tickets | Ticket storage and duplicate prevention |
| POST | /chat | Context-aware conversational AI |
| POST | /generate-reply | AI response generation |
| POST | /notify | Human escalation notification logging |

Protected endpoints require an X-API-Key header.

## Local Installation

### Prerequisites

- Python
- Node.js
- Ollama
- n8n

### Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Download the AI model

```bash
ollama pull qwen3:1.7b
```

### Configure environment variables

Create a .env file using .env.example as a template.

Generate a secure API key and configure the required environment variables.

### Start FastAPI

```bash
uvicorn automation_api:app --host 127.0.0.1 --port 8000
```

### Start n8n

```bash
npx n8n
```

Import the exported workflow from the workflows directory, configure Header Auth credentials, and publish the workflow.

## Example Request

```json
{
    "ticket_id": 4001,
    "conversation_id": "customer_001",
    "message": "My payment failed but money was deducted. I need a refund."
}
```

The system automatically determines the ticket categories, priority, sentiment, and escalation requirements.

## Testing Results

The final local end-to-end evaluation successfully processed four test scenarios:

- Payment and refund escalation
- Order tracking retrieval
- Context-aware follow-up questions
- Repeated customer complaint escalation

All four scenarios produced the expected routing decisions and responses.

Average end-to-end execution time: 16.35 seconds in the tested local environment.

## Current Limitations

This project is a functional local prototype. Notification delivery is simulated through persistent logs, and customer data is stored in JSON files.

Production deployment would require database migration, customer authentication, order ownership verification, webhook security, stronger factual response validation, and broader evaluation.

## Future Improvements

- Retrieval-Augmented Generation (RAG)
- Knowledge base integration
- PostgreSQL database
- Customer support dashboard
- Email and Slack notifications
- Customer authentication
- Docker-based deployment
- Automated testing and monitoring

## Author

Azka Shahid

Full-Stack Developer | AI Automation & Integration
