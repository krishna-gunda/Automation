from datetime import datetime
from pydantic import EmailStr
from app.schemas.common import ORMModel


class UserCreate(ORMModel):
    email: EmailStr
    full_name: str


class UserResponse(ORMModel):
    id: int
    email: str
    full_name: str
    is_active: bool
    created_at: datetime
