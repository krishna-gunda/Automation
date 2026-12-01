import logging
from datetime import datetime, timedelta, timezone
from typing import Any

from app.services.errors import InvalidIntegrationRequestError
from app.services.interfaces import CalendarService, GmailService

logger = logging.getLogger(__name__)


def _as_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


class MockGmailService(GmailService):
    def list_unread(self, limit: int = 50) -> list[dict[str, Any]]:
        if limit < 1 or limit > 100:
            raise InvalidIntegrationRequestError("Gmail limit must be between 1 and 100")
        logger.info("Returning mock unread Gmail messages; limit=%d", limit)
        return [
            {
                "id": "mock-email-1",
                "sender": "customer@example.com",
                "subject": "Pricing and availability",
                "category": "Important",
                "summary": "Customer requests pricing and a product availability confirmation.",
                "is_unread": True,
                "source": "mock",
            }
        ][:limit]

    def get_email(self, message_id: str) -> dict[str, Any]:
        if not message_id or message_id.strip() == "":
            raise InvalidIntegrationRequestError("Email message ID is required")
        if message_id != "mock-email-1":
            raise InvalidIntegrationRequestError("Mock email message ID was not found")
        logger.info("Returning mock Gmail details for message_id=%s", message_id)
        return {
            "id": "mock-email-1",
            "sender": "customer@example.com",
            "subject": "Pricing and availability",
            "body": "Hello, could you share your pricing and confirm availability for next week?",
            "category": "Important",
            "summary": "Customer requests pricing and a product availability confirmation.",
            "is_unread": True,
            "source": "mock",
        }


class MockCalendarService(CalendarService):
    def check_availability(
        self,
        start_at: datetime,
        end_at: datetime,
    ) -> list[dict[str, Any]]:
        start_at = _as_utc(start_at)
        end_at = _as_utc(end_at)
        if start_at >= end_at:
            raise InvalidIntegrationRequestError("Calendar start time must be before end time")
        if start_at < datetime.now(timezone.utc) - timedelta(minutes=5):
            raise InvalidIntegrationRequestError("Calendar availability cannot start in the past")

        logger.info(
            "Returning mock calendar availability; start=%s end=%s",
            start_at.isoformat(),
            end_at.isoformat(),
        )
        cursor = start_at.replace(minute=0, second=0, microsecond=0)
        return [
            {
                "start_at": cursor.isoformat(),
                "end_at": (cursor + timedelta(minutes=30)).isoformat(),
                "source": "mock",
            },
            {
                "start_at": (cursor + timedelta(hours=1)).isoformat(),
                "end_at": (cursor + timedelta(hours=1, minutes=30)).isoformat(),
                "source": "mock",
            },
        ]

    def prepare_event(
        self,
        title: str,
        start_at: datetime,
        end_at: datetime,
        participants: list[str],
    ) -> dict[str, Any]:
        start_at = _as_utc(start_at)
        end_at = _as_utc(end_at)
        title = title.strip()
        if not title:
            raise InvalidIntegrationRequestError("Meeting title is required")
        if start_at >= end_at:
            raise InvalidIntegrationRequestError("Meeting start time must be before end time")
        if len(participants) > 50:
            raise InvalidIntegrationRequestError("Meeting cannot contain more than 50 participants")

        logger.info("Prepared mock calendar event; title=%s", title)
        return {
            "title": title,
            "start_at": start_at.isoformat(),
            "end_at": end_at.isoformat(),
            "participants": participants,
            "status": "pending_approval",
            "source": "mock",
            "approval_required": True,
        }
