from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ExecutionCreate(BaseModel):
    action_type: str = Field(min_length=1, max_length=100)
    status: str = Field(min_length=1, max_length=50)
    details: str | None = None
    approval_id: int | None = None


class ExecutionResponse(ExecutionCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
