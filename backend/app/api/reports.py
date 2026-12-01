from datetime import datetime, timezone

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.approval_request import ApprovalRequest
from app.models.email_record import EmailRecord
from app.models.execution_history import ExecutionHistory
from app.models.lead import Lead
from app.models.scheduled_meeting import ScheduledMeeting
from app.models.task import Task

router = APIRouter(prefix="/api/reports", tags=["reports"])


@router.get("/daily")
def daily_report(db: Session = Depends(get_db)):
    important_emails = db.query(func.count(EmailRecord.id)).filter(
        EmailRecord.category.in_(["Important", "Urgent"]),
        EmailRecord.is_unread.is_(True),
    ).scalar() or 0
    pending_enquiries = db.query(func.count(EmailRecord.id)).filter(
        EmailRecord.category.in_(["Important", "Urgent"]),
        EmailRecord.is_unread.is_(True),
    ).scalar() or 0
    meetings_scheduled = db.query(func.count(ScheduledMeeting.id)).filter(
        ScheduledMeeting.status != "cancelled"
    ).scalar() or 0
    leads_needing_follow_up = db.query(func.count(Lead.id)).filter(
        Lead.status.notin_(["converted", "closed", "lost"])
    ).scalar() or 0
    pending_tasks = db.query(func.count(Task.id)).filter(
        Task.status.notin_(["completed", "cancelled"])
    ).scalar() or 0
    completed_activities = db.query(func.count(ExecutionHistory.id)).filter(
        ExecutionHistory.status.in_(["completed", "mock_completed"])
    ).scalar() or 0
    pending_approvals = db.query(func.count(ApprovalRequest.id)).filter(
        ApprovalRequest.status == "pending"
    ).scalar() or 0

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": "database",
        "important_emails": important_emails,
        "pending_customer_enquiries": pending_enquiries,
        "meetings_scheduled": meetings_scheduled,
        "leads_needing_follow_up": leads_needing_follow_up,
        "pending_tasks": pending_tasks,
        "completed_automation_activities": completed_activities,
        "pending_approvals": pending_approvals,
    }
