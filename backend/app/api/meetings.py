from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.scheduled_meeting import ScheduledMeeting
from app.schemas.meetings import MeetingCreate, MeetingResponse
from app.api.integration_security import require_n8n_integration_token
from app.services.errors import IntegrationDisabledError, IntegrationError, InvalidIntegrationRequestError
from app.services.factory import get_calendar_service

router = APIRouter(prefix="/api/meetings", tags=["meetings"])


@router.post("", response_model=MeetingResponse, status_code=201)
def create_meeting(payload: MeetingCreate, db: Session = Depends(get_db)):
    data = payload.model_dump()
    data["participants"] = "\n".join(data["participants"])
    meeting = ScheduledMeeting(**data)
    db.add(meeting)
    db.commit()
    db.refresh(meeting)
    return meeting


@router.get("", response_model=list[MeetingResponse])
def list_meetings(db: Session = Depends(get_db)):
    meetings = db.query(ScheduledMeeting).order_by(ScheduledMeeting.start_at).all()
    return [
        MeetingResponse(
            id=meeting.id,
            title=meeting.title,
            participants=meeting.participants.splitlines(),
            start_at=meeting.start_at,
            end_at=meeting.end_at,
            external_event_id=meeting.external_event_id,
            status=meeting.status,
            created_at=meeting.created_at,
        )
        for meeting in meetings
    ]


@router.get("/integration/availability")
def calendar_availability(
    start_at: datetime = Query(...),
    end_at: datetime = Query(...),
    _: None = Depends(require_n8n_integration_token),
):
    try:
        slots = get_calendar_service().check_availability(start_at, end_at)
        return {"available_slots": slots, "source": "mock"}
    except InvalidIntegrationRequestError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except IntegrationDisabledError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except IntegrationError as exc:
        raise HTTPException(status_code=502, detail="Calendar integration error") from exc


@router.post("/integration/prepare")
def prepare_calendar_event(
    payload: MeetingCreate,
    _: None = Depends(require_n8n_integration_token),
):
    try:
        event = get_calendar_service().prepare_event(
            title=payload.title,
            start_at=payload.start_at,
            end_at=payload.end_at,
            participants=payload.participants,
        )
        return event
    except InvalidIntegrationRequestError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except IntegrationDisabledError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except IntegrationError as exc:
        raise HTTPException(status_code=502, detail="Calendar integration error") from exc
