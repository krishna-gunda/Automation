from datetime import datetime, timezone, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.lead import Lead
from app.schemas.leads import LeadCreate, LeadResponse, LeadUpdate

router = APIRouter(prefix="/api/leads", tags=["leads"])


@router.post("", response_model=LeadResponse, status_code=201)
def create_lead(payload: LeadCreate, db: Session = Depends(get_db)):
    lead = Lead(**payload.model_dump(exclude={"email"}), email=str(payload.email))
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead


@router.get("", response_model=list[LeadResponse])
def list_leads(db: Session = Depends(get_db)):
    return db.query(Lead).order_by(Lead.priority.desc(), Lead.id).all()


@router.patch("/{lead_id}", response_model=LeadResponse)
def update_lead(lead_id: int, payload: LeadUpdate, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    changes = payload.model_dump(exclude_unset=True)
    if "email" in changes:
        changes["email"] = str(changes["email"])
    for field, value in changes.items():
        setattr(lead, field, value)
    db.commit()
    db.refresh(lead)
    return lead


def calculate_follow_up_score(lead: Lead, now: datetime) -> int:
    score = {"high": 60, "normal": 30, "low": 10}.get(lead.priority.lower(), 20)
    if lead.status.lower() in {"converted", "closed", "lost"}:
        return 0
    if lead.last_follow_up_at is None:
        score += 40
    else:
        last_follow_up = lead.last_follow_up_at
        if last_follow_up.tzinfo is None:
            last_follow_up = last_follow_up.replace(tzinfo=timezone.utc)
        stale_days = (now - last_follow_up.astimezone(timezone.utc)).days
        if stale_days >= 7:
            score += 40
        elif stale_days >= 3:
            score += 20
    if lead.status.lower() in {"new", "contacted"}:
        score += 10
    return min(score, 100)


@router.get("/follow-up")
def list_leads_needing_follow_up(db: Session = Depends(get_db)):
    now = datetime.now(timezone.utc)
    leads = db.query(Lead).all()
    ranked = [
        {
            "id": lead.id,
            "name": lead.name,
            "email": lead.email,
            "company": lead.company,
            "status": lead.status,
            "priority": lead.priority,
            "last_follow_up_at": lead.last_follow_up_at,
            "follow_up_score": calculate_follow_up_score(lead, now),
        }
        for lead in leads
        if calculate_follow_up_score(lead, now) > 0
    ]
    ranked.sort(key=lambda item: (-item["follow_up_score"], item["name"].lower()))
    return ranked
