"""
Note repository interface.
"""

from abc import ABC, abstractmethod
from typing import Any

from app.schemas.note import NoteCreate


class INoteRepository(ABC):
    """
    Contract for note data access.
    """

    @abstractmethod
    async def list_by_project(self, project_id: str) -> list[dict[str, Any]]:
        """
        Return notes for a project.
        """

    @abstractmethod
    async def create(self, project_id: str, payload: NoteCreate) -> dict[str, Any]:
        """
        Create a new project note.
        """
