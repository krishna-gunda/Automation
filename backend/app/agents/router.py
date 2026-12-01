from app.agents.state import AgentState


def route_intent(state: AgentState) -> AgentState:
    message = state["message"].lower()
    if any(word in message for word in ("email", "mail", "draft", "reply")):
        if any(word in message for word in ("draft", "reply", "send")):
            intent = "draft_email"
        else:
            intent = "list_emails"
    elif any(word in message for word in ("calendar", "schedule", "meeting", "availability")):
        intent = "schedule_meeting" if any(word in message for word in ("schedule", "create", "book")) else "check_calendar"
    elif "lead" in message:
        intent = "list_leads"
    elif any(word in message for word in ("report", "summary", "summarize")):
        intent = "create_report"
    else:
        intent = "unknown"

    return {**state, "intent": intent}
