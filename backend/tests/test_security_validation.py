from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_invalid_lead_email_is_rejected():
    response = client.post(
        "/api/leads",
        json={
            "name": "Invalid",
            "email": "not-an-email",
            "company": "Example",
        },
    )

    assert response.status_code == 422


def test_approval_edit_requires_edited_payload():
    created = client.post(
        "/api/approvals",
        json={
            "action_type": "send_email",
            "payload": {"recipient": "customer@example.com"},
        },
    )

    response = client.post(
        f"/api/approvals/{created.json()['id']}/decision",
        json={"decision": "edited", "reason": "Need a payload"},
    )

    assert response.status_code == 422


def test_calendar_availability_rejects_reversed_range():
    response = client.get(
        "/api/meetings/integration/availability",
        params={
            "start_at": "2027-12-02T12:00:00Z",
            "end_at": "2027-12-01T12:00:00Z",
        },
    )

    assert response.status_code == 422


def test_calendar_prepare_rejects_missing_title():
    response = client.post(
        "/api/meetings/integration/prepare",
        json={
            "title": "",
            "participants": [],
            "start_at": "2027-12-01T12:00:00Z",
            "end_at": "2027-12-01T12:30:00Z",
        },
    )

    assert response.status_code == 422
