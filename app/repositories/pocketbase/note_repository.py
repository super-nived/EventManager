"""
PocketBase-backed note repository (stubbed).
"""

from __future__ import annotations

from typing import Any

from app.repositories.interfaces.note_repository_interface import INoteRepository
from app.repositories.pocketbase.base_repository import BaseRepository
from app.repositories.pocketbase.client import PocketBaseClient
from app.schemas.note import NoteCreate


class NoteRepository(BaseRepository, INoteRepository):
    """
    Note data access implementation.
    """

    collection = "notes"

    SAMPLE_NOTES: dict[str, list[dict[str, Any]]] = {
        "project-1": [
            {
                "id": "note-1",
                "project_id": "project-1",
                "author_name": "Alex Doe",
                "author_initials": "AD",
                "category": "general",
                "content": "Kickoff meeting completed.",
            }
        ]
    }

    def __init__(self, client: PocketBaseClient) -> None:
        super().__init__(client)

    async def list_by_project(self, project_id: str) -> list[dict[str, Any]]:
        return self.SAMPLE_NOTES.get(project_id, [])

    async def create(self, project_id: str, payload: NoteCreate) -> dict[str, Any]:
        note = payload.model_dump()
        note["id"] = f"note-{len(self.SAMPLE_NOTES.get(project_id, [])) + 1}"
        note["project_id"] = project_id
        self.SAMPLE_NOTES.setdefault(project_id, []).append(note)
        return note
