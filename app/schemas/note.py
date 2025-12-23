"""
Note schemas.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class NoteCreate(BaseModel):
    """
    Payload for creating a note.
    """

    author_name: str
    author_role: Optional[str] = None
    author_initials: str = Field(max_length=3)
    category: str
    content: str


class NoteResponse(NoteCreate):
    """
    Note response including identifiers.
    """

    id: str
    project_id: str
    created: Optional[datetime] = None
    updated: Optional[datetime] = None


class NoteListResponse(BaseModel):
    """
    List of notes.
    """

    items: list[NoteResponse]
    count: int
