from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_mock_unread_email_endpoint():
    response = client.get("/api/emails/integration/unread?limit=10")

    assert response.status_code == 200
    assert response.json()["source"] == "mock"
    assert response.json()["emails"][0]["source"] == "mock"


def test_mock_email_details_endpoint():
    response = client.get("/api/emails/integration/mock-email-1")

    assert response.status_code == 200
    assert response.json()["source"] == "mock"


def test_mock_unknown_email_endpoint():
    response = client.get("/api/emails/integration/unknown")

    assert response.status_code == 404


def test_mock_calendar_availability_endpoint():
    response = client.get(
        "/api/meetings/integration/availability",
        params={
            "start_at": "2027-12-01T12:00:00Z",
            "end_at": "2027-12-02T12:00:00Z",
        },
    )

    assert response.status_code == 200
    assert response.json()["source"] == "mock"
    assert len(response.json()["available_slots"]) == 2


def test_mock_calendar_prepare_requires_approval_marker():
    response = client.post(
        "/api/meetings/integration/prepare",
        json={
            "title": "Customer meeting",
            "participants": ["customer@example.com"],
            "start_at": "2027-12-01T12:00:00Z",
            "end_at": "2027-12-01T12:30:00Z",
        },
    )

    assert response.status_code == 200
    assert response.json()["source"] == "mock"
    assert response.json()["approval_required"] is True
