# Backend

The FastAPI service is organized for incremental implementation:

- `app/api/` - HTTP routes
- `app/agents/` - LangGraph orchestration
- `app/database/` - database configuration and migrations
- `app/models/` - SQLAlchemy models
- `app/schemas/` - Pydantic request and response models
- `app/services/` - domain services
- `app/tools/` - constrained agent tools
- `app/workflows/` - n8n workflow clients

