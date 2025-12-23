"""
Note business logic.
"""

import logging

from app.repositories.interfaces.note_repository_interface import INoteRepository
from app.schemas.note import NoteCreate, NoteListResponse, NoteResponse
from app.services.interfaces.note_service_interface import INoteService

logger = logging.getLogger(__name__)


class NoteService(INoteService):
    """
    Service for project notes.
    """

    def __init__(
        self,
        note_repository: INoteRepository,
        transformer,
    ) -> None:
        self._notes = note_repository
        self._transformer = transformer

    async def list_notes(self, project_id: str) -> NoteListResponse:
        logger.debug("Listing notes", extra={"project_id": project_id})
        notes = await self._notes.list_by_project(project_id)
        return NoteListResponse(
            items=[NoteResponse(**note) for note in notes],
            count=len(notes),
        )

    async def create_note(self, project_id: str, payload: NoteCreate) -> NoteResponse:
        logger.info("Creating note", extra={"project_id": project_id})
        note = await self._notes.create(project_id, payload)
        return NoteResponse(**note)
