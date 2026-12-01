import json
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.approval_request import ApprovalRequest
from app.schemas.approvals import ApprovalCreate, ApprovalDecision, ApprovalResponse
from app.models.execution_history import ExecutionHistory
from app.services.errors import IntegrationDisabledError
from app.config import get_settings

router = APIRouter(prefix="/api/approvals", tags=["approvals"])


@router.post("", response_model=ApprovalResponse, status_code=201)
def create_approval(payload: ApprovalCreate, db: Session = Depends(get_db)):
    approval = ApprovalRequest(
        action_type=payload.action_type,
        payload=json.dumps(payload.payload),
        user_id=payload.user_id,
    )
    db.add(approval)
    db.commit()
    db.refresh(approval)
    return approval


@router.get("", response_model=list[ApprovalResponse])
def list_approvals(db: Session = Depends(get_db)):
    return db.query(ApprovalRequest).order_by(ApprovalRequest.created_at.desc()).all()


@router.post("/{approval_id}/decision", response_model=ApprovalResponse)
def decide_approval(
    approval_id: int,
    payload: ApprovalDecision,
    db: Session = Depends(get_db),
):
    approval = db.query(ApprovalRequest).filter(ApprovalRequest.id == approval_id).first()
    if not approval:
        raise HTTPException(status_code=404, detail="Approval request not found")
    if approval.status != "pending":
        raise HTTPException(status_code=409, detail="Approval request is already resolved")

    if payload.decision == "edited":
        if payload.edited_payload is None:
            raise HTTPException(status_code=422, detail="Edited payload is required")
        approval.status = "approved"
        approval.payload = json.dumps(payload.edited_payload)
    else:
        approval.status = payload.decision
    approval.reason = payload.reason
    approval.resolved_at = datetime.now(timezone.utc)
    if payload.edited_payload is not None:
        approval.payload = json.dumps(payload.edited_payload)
    db.commit()
    db.refresh(approval)
    return approval


ALLOWED_MOCK_ACTIONS = {
    "send_email",
    "create_calendar_event",
    "send_lead_follow_up",
}


@router.post("/{approval_id}/execute")
def execute_approved_action(
    approval_id: int,
    db: Session = Depends(get_db),
):
    approval = db.query(ApprovalRequest).filter(ApprovalRequest.id == approval_id).first()
    if not approval:
        raise HTTPException(status_code=404, detail="Approval request not found")
    if approval.status != "approved":
        raise HTTPException(
            status_code=409,
            detail="Only approved requests may execute consequential actions",
        )
    if approval.action_type not in ALLOWED_MOCK_ACTIONS:
        raise HTTPException(status_code=422, detail="Unsupported consequential action")

    settings = get_settings()
    if approval.action_type == "send_email" and settings.gmail_integration_mode.lower() != "mock":
        raise IntegrationDisabledError("Real Gmail sending is disabled")
    if approval.action_type == "create_calendar_event" and settings.google_calendar_integration_mode.lower() != "mock":
        raise IntegrationDisabledError("Real Calendar event creation is disabled")

    payload = json.loads(approval.payload)
    execution = ExecutionHistory(
        approval_id=approval.id,
        action_type=approval.action_type,
        status="mock_completed",
        details=json.dumps({"source": "mock", "payload": payload}),
    )
    db.add(execution)
    db.commit()
    db.refresh(execution)

    return {
        "approval_id": approval.id,
        "action_type": approval.action_type,
        "status": "mock_completed",
        "source": "mock",
        "external_action_performed": False,
        "details": "The consequential action was not sent or created externally.",
    }
