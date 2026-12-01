from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.execution_history import ExecutionHistory
from app.schemas.execution_history import ExecutionCreate, ExecutionResponse

router = APIRouter(prefix="/api/execution-history", tags=["execution-history"])


@router.post("", response_model=ExecutionResponse, status_code=201)
def create_execution(payload: ExecutionCreate, db: Session = Depends(get_db)):
    execution = ExecutionHistory(**payload.model_dump())
    db.add(execution)
    db.commit()
    db.refresh(execution)
    return execution


@router.get("", response_model=list[ExecutionResponse])
def list_executions(db: Session = Depends(get_db)):
    return db.query(ExecutionHistory).order_by(ExecutionHistory.created_at.desc()).all()
