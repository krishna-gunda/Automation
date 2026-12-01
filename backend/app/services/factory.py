from app.config import get_settings
from app.services.errors import IntegrationDisabledError
from app.services.interfaces import CalendarService, GmailService
from app.services.mock_adapters import MockCalendarService, MockGmailService


def get_gmail_service() -> GmailService:
    settings = get_settings()
    if settings.gmail_integration_mode.lower() == "mock":
        return MockGmailService()
    raise IntegrationDisabledError(
        "Real Gmail authentication is disabled. Configure mock mode to use the local adapter."
    )


def get_calendar_service() -> CalendarService:
    settings = get_settings()
    if settings.google_calendar_integration_mode.lower() == "mock":
        return MockCalendarService()
    raise IntegrationDisabledError(
        "Real Google Calendar authentication is disabled. Configure mock mode to use the local adapter."
    )
