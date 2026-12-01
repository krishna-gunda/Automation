from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.integration_setting import IntegrationSetting
from app.schemas.integrations import IntegrationCreate, IntegrationResponse

router = APIRouter(prefix="/api/integrations", tags=["integrations"])


@router.post("", response_model=IntegrationResponse, status_code=201)
def configure_integration(payload: IntegrationCreate, db: Session = Depends(get_db)):
    integration = db.query(IntegrationSetting).filter(
        IntegrationSetting.provider == payload.provider
    ).first()
    if integration:
        integration.is_enabled = payload.is_enabled
        integration.configuration_name = payload.configuration_name
    else:
        integration = IntegrationSetting(**payload.model_dump())
        db.add(integration)
    db.commit()
    db.refresh(integration)
    return integration


@router.get("", response_model=list[IntegrationResponse])
def list_integrations(db: Session = Depends(get_db)):
    return db.query(IntegrationSetting).order_by(IntegrationSetting.provider).all()
