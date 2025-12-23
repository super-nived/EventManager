"""
Calendar service interface.
"""

from abc import ABC, abstractmethod

from app.schemas.calendar import MonthViewResponse, YearViewResponse


class ICalendarService(ABC):
    """
    Contract for calendar operations.
    """

    @abstractmethod
    async def get_year_view(self, year: int, event_types: list[str]) -> YearViewResponse:
        """
        Return year view data for specified event types.
        """

    @abstractmethod
    async def get_month_view(
        self, year: int, month: int, event_types: list[str]
    ) -> MonthViewResponse:
        """
        Return month view data for specified event types.
        """
