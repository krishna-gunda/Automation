# AI-Powered Business Operations Automation Agent

This project provides a modular automation assistant for email management, meeting scheduling, lead follow-ups, approvals, reports, and execution history.

## Current status

Phase 1 has created the project skeleton. External integrations and database migrations are intentionally not active.

## Technology

- React 18, Vite, Tailwind CSS
- FastAPI and Pydantic
- LangGraph and LangChain
- PostgreSQL and SQLAlchemy
- n8n Community Edition
- Docker Compose

## Source layout

- `backend/app/` - FastAPI application
- `backend/tests/` - backend tests
- `frontend/src/` - React dashboard
- `n8n/workflows/` - importable workflows added in later phases
- `docs/` - architecture and setup documentation

## Local environment
No credentials are stored in source code. Copy `.env.example` to `.env` after external credentials are approved.

Gmail and Google Calendar integration modes default to `mock`. Real OAuth, account access, sending email, and calendar event creation remain disabled.

## Verified local test commands

Backend:

```powershell
cd backend
.\.venv\Scripts\python.exe -m pytest -q
```

Frontend:

```powershell
cd frontend
npm test
npm run build
```

## Deployment

Deployment preparation is documented in [docs/deployment.md](docs/deployment.md). It is documentation only and does not deploy the application or start infrastructure.
