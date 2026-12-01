from app.agents.graph import run_agent


def test_read_only_email_request():
    result = run_agent("Show my important unread emails")

    assert result["intent"] == "list_emails"
    assert result["approval_required"] is False
    assert result["read_only_result"]["source"] == "mock"


def test_email_draft_requires_approval():
    result = run_agent("Draft a reply to the latest customer enquiry")

    assert result["intent"] == "draft_email"
    assert result["approval_required"] is True
    assert result["approval"]["action_type"] == "send_email"


def test_calendar_request_does_not_invent_availability():
    result = run_agent("Check my calendar for tomorrow")

    assert result["intent"] == "check_calendar"
    assert result["approval_required"] is False
    assert "available_slots" in result["read_only_result"]
