# Deployment Preparation

This document describes deployment only. It does not execute infrastructure changes or deploy publicly.

## Recommended deployment boundary

- Deploy FastAPI as one backend container or service.
- Deploy React as static files behind HTTPS.
- Deploy PostgreSQL on a managed or persistent database service.
- Run n8n only after credential and network approval.
- Keep secrets in a secret manager or deployment environment.

## Required backend settings

Set these through the deployment platform rather than a committed `.env` file:

```text
APP_ENV=production
DATABASE_URL=<managed-postgresql-url>
OPENAI_API_KEY=<secret>
N8N_BASE_URL=<approved-n8n-url>
N8N_API_KEY=<secret>
N8N_WEBHOOK_TOKEN=<random-secret>
GMAIL_INTEGRATION_MODE=mock
GOOGLE_CALENDAR_INTEGRATION_MODE=mock
CORS_ORIGINS=<approved-frontend-url>
```

Do not enable real integration modes until OAuth credentials, approval workflows, and audit logging have been reviewed.

## Database release sequence

1. Back up the existing database.
2. Review generated Alembic migrations.
3. Run migrations only in an approved deployment window.
4. Start or restart the FastAPI service.
5. Verify `/api/health`.
6. Run smoke tests against non-production data first.

This project does not run migrations automatically during application startup.

## Frontend release sequence

1. Set `VITE_API_BASE_URL` to the approved HTTPS backend URL.
2. Run `npm test`.
3. Run `npm run build`.
4. Publish `frontend/dist/`.
5. Verify frontend loading and API CORS configuration.

## n8n release sequence

1. Import workflow JSON files.
2. Configure credentials in n8n's credential manager.
3. Set `BACKEND_API_URL`.
4. Set `N8N_WEBHOOK_TOKEN`.
5. Test with mock or isolated records.
6. Leave consequential workflows inactive until approval by the authorized operator.

## Security checklist

- HTTPS for all public endpoints
- No secrets in React code or workflow exports
- Restricted CORS origins
- Integration webhook token configured
- Least-privilege Gmail and Calendar OAuth scopes
- Database backups enabled
- Logging excludes credentials and tokens
- Consequential actions remain approval-gated
