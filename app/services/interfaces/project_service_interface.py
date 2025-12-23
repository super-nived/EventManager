"""
Project service interface.
"""

from abc import ABC, abstractmethod

from app.schemas.project import ProjectDetailResponse


class IProjectService(ABC):
    """
    Contract for project operations.
    """

    @abstractmethod
    async def get_project_detail(self, project_id: str) -> ProjectDetailResponse:
        """
        Return detailed project information.
        """
