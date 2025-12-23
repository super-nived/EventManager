"""
Project repository interface.
"""

from abc import ABC, abstractmethod
from typing import Any, Optional


class IProjectRepository(ABC):
    """
    Contract for project data access.
    """

    @abstractmethod
    async def find_by_id(self, project_id: str) -> Optional[dict[str, Any]]:
        """
        Return project by id if found.
        """

    @abstractmethod
    async def get_bom_items(self, project_id: str) -> list[dict[str, Any]]:
        """
        Return bill of materials items for a project.
        """

    @abstractmethod
    async def get_work_orders(self, project_id: str) -> list[dict[str, Any]]:
        """
        Return work orders for a project.
        """
