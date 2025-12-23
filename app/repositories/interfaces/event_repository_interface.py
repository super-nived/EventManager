"""
Event repository interface.
"""

from abc import ABC, abstractmethod
from typing import Any, Optional


class IEventRepository(ABC):
    """
    Contract for event data access.
    """

    @abstractmethod
    async def get_by_year(
        self, year: int, event_types: list[str]
    ) -> list[dict[str, Any]]:
        """
        Return events for a year filtered by type.
        """

    @abstractmethod
    async def get_by_month(
        self, year: int, month: int, event_types: list[str]
    ) -> list[dict[str, Any]]:
        """
        Return events for a specific month.
        """

    @abstractmethod
    async def find_by_id(self, event_id: str) -> Optional[dict[str, Any]]:
        """
        Return event by id if it exists.
        """
