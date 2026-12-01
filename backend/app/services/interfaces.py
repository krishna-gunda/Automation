from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any


class GmailService(ABC):
    @abstractmethod
    def list_unread(self, limit: int = 50) -> list[dict[str, Any]]:
        raise NotImplementedError

    @abstractmethod
    def get_email(self, message_id: str) -> dict[str, Any]:
        raise NotImplementedError


class CalendarService(ABC):
    @abstractmethod
    def check_availability(
        self,
        start_at: datetime,
        end_at: datetime,
    ) -> list[dict[str, Any]]:
        raise NotImplementedError

    @abstractmethod
    def prepare_event(
        self,
        title: str,
        start_at: datetime,
        end_at: datetime,
        participants: list[str],
    ) -> dict[str, Any]:
        raise NotImplementedError
