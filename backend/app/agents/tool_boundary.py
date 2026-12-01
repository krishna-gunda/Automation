from typing import Any

from app.agents.state import AgentState
from app.tools.mock_operations import (
    check_calendar_availability,
    create_daily_report,
    list_follow_up_leads,
    list_unread_emails,
)
from app.services.factory import get_calendar_service
from app.services.errors import IntegrationError


CONSEQUENTIAL_INTENTS = {"draft_email", "schedule_meeting"}


def execute_read_only_or_prepare_approval(state: AgentState) -> AgentState:
    intent = state["intent"]
    if intent in CONSEQUENTIAL_INTENTS:
        action_type = "send_email" if intent == "draft_email" else "create_calendar_event"
        payload = {
            "message": state["message"],
            "source": "mock",
            "details": "Approval is required before any external action.",
        }
        if intent == "schedule_meeting":
            from datetime import datetime, timedelta, timezone
            start_at = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0) + timedelta(days=1)
            end_at = start_at + timedelta(minutes=30)
            payload["prepared_event"] = get_calendar_service().prepare_event(
                title="Business meeting",
                start_at=start_at,
                end_at=end_at,
                participants=[],
            )
        approval = {
            "action_type": action_type,
            "status": "pending",
            "payload": payload,
        }
        return {
            **state,
            "approval_required": True,
            "approval": approval,
            "response": "I prepared this action, but it requires explicit approval before execution.",
        }

    operations = {
        "list_emails": list_unread_emails,
        "check_calendar": check_calendar_availability,
        "list_leads": list_follow_up_leads,
        "create_report": create_daily_report,
    }
    operation = operations.get(intent)
    try:
        result = operation() if operation else {
            "source": "mock",
            "message": "I could not determine a supported operation.",
        }
    except IntegrationError as exc:
        return {
            **state,
            "approval_required": False,
            "approval": None,
            "read_only_result": {
                "source": "mock",
                "error": "The integration could not complete safely.",
            },
            "response": f"The integration could not complete: {exc}",
        }
    return {
        **state,
        "approval_required": False,
        "approval": None,
        "read_only_result": result,
        "response": "Read-only operation completed using mock data.",
    }
