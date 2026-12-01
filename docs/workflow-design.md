# n8n Workflow Design

The workflow exports are templates. They intentionally contain no OAuth credentials, access tokens, or secrets.

## Import

1. Open n8n.
2. Use **Import from File** for each JSON file under `n8n/workflows/`.
3. Add credentials only inside n8n's credential manager.
4. Set `BACKEND_API_URL` in the n8n environment.
5. Configure and test each workflow manually.
6. Leave workflows inactive until their external integration and approval behavior are verified.

## Approval rule

Email sending and calendar event creation are blocked unless the inbound payload contains `approved: true`. This is a workflow-level guard, not the only approval control; the FastAPI approval centre is the authoritative application record.

Set `N8N_WEBHOOK_TOKEN` in the n8n environment and `N8N_WEBHOOK_TOKEN` in the FastAPI environment to enforce the shared integration header. When the FastAPI value is empty, this is intentionally disabled for local development.

## Provided templates

- Gmail unread-email retrieval
- Approved Gmail reply sending
- Google Calendar availability
- Approved Google Calendar event creation
- Email classification
- Lead follow-up processing
- Daily business report data collection
