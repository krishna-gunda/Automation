from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EmailCreate(BaseModel):
    sender: EmailStr
    subject: str = Field(min_length=1, max_length=500)
    body: str | None = None
    summary: str | None = None
    category: str = Field(default="Normal", max_length=50)
    is_unread: bool = True
    external_message_id: str | None = Field(default=None, max_length=255)
    received_at: datetime | None = None


class EmailResponse(EmailCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
