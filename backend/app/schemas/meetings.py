from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class MeetingCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    participants: list[str]
    start_at: datetime
    end_at: datetime
    external_event_id: str | None = None
    status: str = Field(default="pending_approval", max_length=50)


class MeetingResponse(MeetingCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
