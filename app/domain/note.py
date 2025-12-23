"""
Domain entity for notes.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass(slots=True)
class Note:
    """
    Note value object.
    """

    id: str
    project_id: str
    author_name: str
    author_role: Optional[str]
    author_initials: str
    category: str
    content: str
    created: Optional[datetime] = None
    updated: Optional[datetime] = None
