# Architecture

The application separates user interface, API, agent orchestration, workflow execution, and data storage.

```text
React -> FastAPI -> LangGraph -> approved tool boundary -> n8n -> Gmail / Google Calendar
                    |
                    +-> PostgreSQL
```

The agent may perform read-only operations after authorization. Sending email, creating calendar events, updating important records, and deleting records require explicit human approval.

Mock-first integration boundaries implement `GmailService` and `CalendarService`. A factory selects mock or rejects real authentication based on environment mode. Consequential actions execute only after an approval record is explicitly approved and only with the mock execution guard enabled.
