# Aegis AI — Intelligent Customer Support Automation

Aegis AI is an AI-powered customer support automation system that automatically classifies customer inquiries, assigns priorities, generates context-aware responses, and escalates complex issues for human review.

Built with Python, FastAPI, n8n, and Ollama, the system runs locally without requiring paid AI APIs.

## Key Features

- AI-powered ticket classification and sentiment analysis
- Automatic priority assignment and intelligent routing
- Context-aware AI responses with conversation memory
- Order tracking and information retrieval
- Human escalation for critical issues and repeated complaints
- Structured AI outputs and response validation
- Duplicate ticket prevention
- API authentication, error handling, retries, and logging
- End-to-end workflow automation using n8n

## Tech Stack

- **Backend:** Python, FastAPI
- **AI & LLM:** Ollama, Qwen3 1.7B
- **Automation:** n8n
- **Data Validation:** Pydantic
- **Storage:** JSON
- **Security:** API Key Authentication

## System Architecture

Customer Message → n8n Webhook → AI Classification → Business Rules → Ticket Storage → AI Response / Human Escalation

##  Screenshots

<p align="center">
  <img src="AI.jpg" width="180"/>
  <img src="ai-1.png" width="180"/>
  <img src="ai-2.png" width="180"/>
   <img src="ai-3.png" width="180"/>
   <img src="ai-4.png" width="180"/>
  <img src="ai-5.png" width="180"/>
</p>

## Getting Started

1. Install the required dependencies using `pip install -r requirements.txt`.
2. Download the AI model using `ollama pull qwen3:1.7b`.
3. Configure environment variables using `.env.example`.
4. Start FastAPI using `uvicorn automation_api:app --reload`.
5. Start n8n, import the exported workflow, configure credentials, and publish it.

## Testing

Run the final demonstration script:

`python test_final_demo.py`

The system successfully passed all four initial end-to-end test scenarios, including payment escalation, order tracking, conversation memory, and repeated complaint detection.

## Future Enhancements

- Retrieval-Augmented Generation (RAG)
- Vector database and knowledge base integration
- PostgreSQL database
- Real-time email and Slack notifications
- Customer support dashboard
- Production deployment

## Project Status

Functional local prototype with persistent conversation memory and automated human escalation logging. Production deployment requires additional security and database improvements.

## Author

**Azka Shahid**

Full-Stack Developer | AI Automation & Integration
