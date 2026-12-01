from datetime import datetime, timedelta, timezone

from app.services.errors import InvalidIntegrationRequestError
from app.services.factory import get_calendar_service, get_gmail_service


def test_mock_gmail_lists_email_with_source_marker():
    emails = get_gmail_service().list_unread(limit=50)

    assert len(emails) == 1
    assert emails[0]["id"] == "mock-email-1"
    assert emails[0]["source"] == "mock"


def test_mock_gmail_rejects_missing_message_id():
    try:
        get_gmail_service().get_email("")
        assert False, "Expected invalid request error"
    except InvalidIntegrationRequestError:
        pass


def test_mock_calendar_availability_returns_future_slots():
    start_at = (
        datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
        + timedelta(hours=1)
    )
    end_at = start_at + timedelta(days=1)

    slots = get_calendar_service().check_availability(start_at, end_at)

    assert len(slots) == 2
    assert all(slot["source"] == "mock" for slot in slots)


def test_mock_calendar_event_is_prepared_for_approval():
    start_at = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0) + timedelta(days=1)
    end_at = start_at + timedelta(minutes=30)

    event = get_calendar_service().prepare_event(
        title="Customer meeting",
        start_at=start_at,
        end_at=end_at,
        participants=["customer@example.com"],
    )

    assert event["status"] == "pending_approval"
    assert event["approval_required"] is True
    assert event["source"] == "mock"
