from typing import Annotated, Any, Literal, TypedDict

from typing_extensions import NotRequired


class AgentState(TypedDict):
    message: str
    intent: NotRequired[Literal[
        "list_emails",
        "draft_email",
        "check_calendar",
        "schedule_meeting",
        "list_leads",
        "create_report",
        "unknown",
    ]]
    read_only_result: NotRequired[dict[str, Any]]
    approval_required: NotRequired[bool]
    approval: NotRequired[dict[str, Any] | None]
    response: NotRequired[str]
