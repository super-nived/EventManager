"""
Project note endpoints.
"""

from fastapi import APIRouter, Depends

from app.core.dependencies import get_note_service
from app.core.responses import success_response
from app.schemas.note import NoteCreate, NoteListResponse, NoteResponse
from app.services.note_service import NoteService

router = APIRouter()


@router.get("/projects/{project_id}", response_model=NoteListResponse)
async def list_project_notes(
    project_id: str,
    service: NoteService = Depends(get_note_service),
):
    """
    List notes for a project.
    """
    notes = await service.list_notes(project_id)
    return success_response(notes, message="Notes retrieved successfully")


@router.post("/projects/{project_id}", response_model=NoteResponse, status_code=201)
async def create_project_note(
    project_id: str,
    payload: NoteCreate,
    service: NoteService = Depends(get_note_service),
):
    """
    Create a note for a project.
    """
    note = await service.create_note(project_id, payload)
    return success_response(note, message="Note created successfully", status_code=201)
