# Setup

Phase 1 through 9 source setup is complete. Dependencies are installed in `backend/.venv` and `frontend/node_modules`.

Docker startup, PostgreSQL migrations, OAuth setup, external API calls, and real email/calendar actions require separate approval.

Copy `.env.example` to `.env` for local configuration. Keep these values mock-only until integrations are intentionally enabled:

```text
GMAIL_INTEGRATION_MODE=mock
GOOGLE_CALENDAR_INTEGRATION_MODE=mock
N8N_WEBHOOK_TOKEN=<local-random-secret>
```

Never commit `.env`, OAuth tokens, API keys, or passwords.

For release planning, see [deployment.md](deployment.md).
