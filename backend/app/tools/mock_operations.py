from typing import Any
from datetime import datetime, timedelta, timezone

from app.services.factory import get_calendar_service, get_gmail_service


def list_unread_emails() -> dict[str, Any]:
    messages = get_gmail_service().list_unread(limit=50)
    return {
        "emails": messages,
        "source": "mock",
    }


def check_calendar_availability() -> dict[str, Any]:
    start_at = (
        datetime.now(timezone.utc)
        .replace(minute=0, second=0, microsecond=0)
        + timedelta(days=1)
    )
    end_at = start_at + timedelta(days=1)
    slots = get_calendar_service().check_availability(start_at, end_at)
    return {
        "available_slots": slots,
        "source": "mock",
    }


def list_follow_up_leads() -> dict[str, Any]:
    return {
        "leads": [
            {
                "name": "Alex Morgan",
                "company": "Example Ltd",
                "status": "new",
                "priority": "high",
            }
        ],
        "source": "mock",
    }


def create_daily_report() -> dict[str, Any]:
    return {
        "important_emails": 1,
        "pending_enquiries": 1,
        "meetings_scheduled": 0,
        "leads_needing_follow_up": 1,
        "pending_tasks": 0,
        "completed_activities": 0,
        "source": "mock",
    }
