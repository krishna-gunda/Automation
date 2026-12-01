from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class IntegrationCreate(BaseModel):
    provider: str = Field(min_length=1, max_length=100)
    is_enabled: bool = False
    configuration_name: str | None = Field(default=None, max_length=200)


class IntegrationResponse(IntegrationCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
