from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_pending_action_cannot_execute():
    created = client.post(
        "/api/approvals",
        json={
            "action_type": "send_email",
            "payload": {"recipient": "customer@example.com", "subject": "Mock"},
        },
    )
    approval_id = created.json()["id"]

    response = client.post(f"/api/approvals/{approval_id}/execute")

    assert response.status_code == 409
    assert "approved" in response.json()["detail"]


def test_rejected_action_cannot_execute():
    created = client.post(
        "/api/approvals",
        json={
            "action_type": "create_calendar_event",
            "payload": {"title": "Mock meeting"},
        },
    )
    approval_id = created.json()["id"]
    client.post(
        f"/api/approvals/{approval_id}/decision",
        json={"decision": "rejected", "reason": "Not needed"},
    )

    response = client.post(f"/api/approvals/{approval_id}/execute")

    assert response.status_code == 409


def test_edited_action_is_approved_and_executes_as_mock():
    created = client.post(
        "/api/approvals",
        json={
            "action_type": "send_lead_follow_up",
            "payload": {"recipient": "lead@example.com", "body": "Old draft"},
        },
    )
    approval_id = created.json()["id"]
    decision = client.post(
        f"/api/approvals/{approval_id}/decision",
        json={
            "decision": "edited",
            "reason": "Updated wording",
            "edited_payload": {"recipient": "lead@example.com", "body": "Approved draft"},
        },
    )

    assert decision.status_code == 200
    assert decision.json()["status"] == "approved"

    response = client.post(f"/api/approvals/{approval_id}/execute")

    assert response.status_code == 200
    assert response.json()["status"] == "mock_completed"
    assert response.json()["source"] == "mock"
    assert response.json()["external_action_performed"] is False

