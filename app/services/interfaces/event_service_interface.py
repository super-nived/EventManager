"""
Event service interface.
"""

from abc import ABC, abstractmethod
from typing import Optional

from app.schemas.event import EventListResponse, EventResponse


class IEventService(ABC):
    """
    Contract for event operations.
    """

    @abstractmethod
    async def list_events(
        self, year: int, month: Optional[int], event_types: list[str]
    ) -> EventListResponse:
        """
        Return events filtered by date and type.
        """

    @abstractmethod
    async def get_event_by_id(self, event_id: str) -> EventResponse:
        """
        Return single event detail.
        """
