from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class LeadCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    email: EmailStr
    company: str | None = Field(default=None, max_length=200)
    status: str = Field(default="new", max_length=50)
    priority: str = Field(default="normal", max_length=20)


class LeadUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=200)
    email: EmailStr | None = None
    company: str | None = Field(default=None, max_length=200)
    status: str | None = Field(default=None, max_length=50)
    priority: str | None = Field(default=None, max_length=20)
    last_follow_up_at: datetime | None = None


class LeadResponse(LeadCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    last_follow_up_at: datetime | None = None
    created_at: datetime
    updated_at: datetime
