from datetime import datetime
from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class ApprovalCreate(BaseModel):
    action_type: str = Field(min_length=1, max_length=100)
    payload: dict[str, Any]
    user_id: int | None = None


class ApprovalDecision(BaseModel):
    model_config = ConfigDict(extra="forbid")

    decision: str = Field(pattern="^(approved|rejected|edited)$")
    reason: str | None = None
    edited_payload: dict[str, Any] | None = None

    def model_post_init(self, __context: Any) -> None:
        if self.decision == "edited" and self.edited_payload is None:
            raise ValueError("edited_payload is required when editing an approval")


class ApprovalResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    action_type: str
    status: str
    payload: str
    reason: str | None
    created_at: datetime
    resolved_at: datetime | None
