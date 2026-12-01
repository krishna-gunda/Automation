import os
import tempfile

from fastapi.testclient import TestClient


def test_lead_create_list_and_update():
    temp_directory = tempfile.TemporaryDirectory()
    database_url = f"sqlite:///{temp_directory.name}/test.db"
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from app.database.session import Base
    from app.database.session import get_db
    from app.main import app

    engine = create_engine(database_url, connect_args={"check_same_thread": False})
    TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        with TestingSession() as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as client:
        created = client.post(
            "/api/leads",
            json={
                "name": "Alex",
                "email": "alex@example.com",
                "company": "Example Ltd",
                "status": "new",
                "priority": "high",
            },
        )
        assert created.status_code == 201
        lead_id = created.json()["id"]

        listed = client.get("/api/leads")
        assert listed.status_code == 200
        assert len(listed.json()) == 1

        updated = client.patch(
            f"/api/leads/{lead_id}",
            json={"status": "contacted", "last_follow_up_at": "2026-12-01T12:00:00Z"},
        )
        assert updated.status_code == 200
        assert updated.json()["status"] == "contacted"

    app.dependency_overrides.clear()
    engine.dispose()
    temp_directory.cleanup()
