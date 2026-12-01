from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.email_record import EmailRecord
from app.schemas.emails import EmailCreate, EmailResponse
from app.services.errors import IntegrationDisabledError, IntegrationError, InvalidIntegrationRequestError
from app.services.factory import get_gmail_service
from app.api.integration_security import require_n8n_integration_token

router = APIRouter(prefix="/api/emails", tags=["emails"])


@router.post("", response_model=EmailResponse, status_code=201)
def create_email(payload: EmailCreate, db: Session = Depends(get_db)):
    data = payload.model_dump()
    data["sender"] = str(payload.sender)
    email = EmailRecord(**data)
    db.add(email)
    db.commit()
    db.refresh(email)
    return email


@router.get("", response_model=list[EmailResponse], dependencies=[Depends(require_n8n_integration_token)])
def list_emails(db: Session = Depends(get_db)):
    return db.query(EmailRecord).order_by(EmailRecord.received_at.desc()).all()


@router.get("/integration/unread")
def list_mock_unread_emails(
    limit: int = 50,
    _: None = Depends(require_n8n_integration_token),
):
    try:
        return {"emails": get_gmail_service().list_unread(limit), "source": "mock"}
    except InvalidIntegrationRequestError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except IntegrationDisabledError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except IntegrationError as exc:
        raise HTTPException(status_code=502, detail="Gmail integration error") from exc


@router.get("/integration/{message_id}")
def get_mock_email(
    message_id: str,
    _: None = Depends(require_n8n_integration_token),
):
    try:
        return get_gmail_service().get_email(message_id)
    except InvalidIntegrationRequestError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except IntegrationDisabledError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except IntegrationError as exc:
        raise HTTPException(status_code=502, detail="Gmail integration error") from exc
