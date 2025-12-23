"""
Note service interface.
"""

from abc import ABC, abstractmethod

from app.schemas.note import NoteCreate, NoteListResponse, NoteResponse


class INoteService(ABC):
    """
    Contract for note operations.
    """

    @abstractmethod
    async def list_notes(self, project_id: str) -> NoteListResponse:
        """
        List notes for a project.
        """

    @abstractmethod
    async def create_note(self, project_id: str, payload: NoteCreate) -> NoteResponse:
        """
        Create a new note for a project.
        """
