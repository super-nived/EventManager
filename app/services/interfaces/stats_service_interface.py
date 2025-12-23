"""
Statistics service interface.
"""

from abc import ABC, abstractmethod

from app.schemas.event import EventSummaryResponse


class IStatsService(ABC):
    """
    Contract for statistics operations.
    """

    @abstractmethod
    async def get_summary(self) -> EventSummaryResponse:
        """
        Return aggregated statistics for dashboard.
        """
