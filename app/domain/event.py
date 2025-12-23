"""
Domain entity for events.
"""

from dataclasses import dataclass
from datetime import date
from typing import Optional

from app.schemas.common import EventTypeEnum, StatusEnum


@dataclass(slots=True)
class Event:
    """
    Event aggregate root.
    """

    id: str
    name: str
    type: EventTypeEnum
    status: StatusEnum
    scheduled_date: date
    description: Optional[str] = None
    priority: Optional[str] = None
