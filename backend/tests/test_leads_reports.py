from datetime import datetime, timedelta, timezone
from fastapi.testclient import TestClient

from app.api.leads import calculate_follow_up_score
from app.main import app
from app.models.lead import Lead

client = TestClient(app)


def test_follow_up_score_prioritizes_missing_follow_up():
    now = datetime.now(timezone.utc)
    lead = Lead(
        name="Alex",
        email="alex@example.com",
        company="Example",
        status="new",
        priority="high",
        last_follow_up_at=None,
    )

    assert calculate_follow_up_score(lead, now) == 100


def test_follow_up_score_excludes_closed_leads():
    lead = Lead(
        name="Jamie",
        email="jamie@example.com",
        status="closed",
        priority="high",
    )

    assert calculate_follow_up_score(lead, datetime.now(timezone.utc)) == 0


def test_daily_report_endpoint():
    response = client.get("/api/reports/daily")

    assert response.status_code == 200
    assert response.json()["source"] == "database"
    assert "important_emails" in response.json()
    assert "pending_tasks" in response.json()
