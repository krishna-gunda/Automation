from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.agents.graph import run_agent

router = APIRouter(prefix="/api/agent", tags=["agent"])


class AgentRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)


@router.post("/chat")
def chat(payload: AgentRequest):
    return run_agent(payload.message)
