"""
Event schemas.
"""

from datetime import date
from typing import Optional

from pydantic import BaseModel

from app.schemas.common import EventTypeEnum, StatusEnum


class EventBase(BaseModel):
    """
    Base event model.
    """

    id: str
    name: str
    type: EventTypeEnum
    status: StatusEnum
    scheduled_date: date


class EventResponse(EventBase):
    """
    Event detail response.
    """

    description: Optional[str] = None
    priority: Optional[str] = None


class EventListResponse(BaseModel):
    """
    List response for events.
    """

    items: list[EventBase]
    count: int


class EventSummary(BaseModel):
    """
    Aggregated statistics for events.
    """

    total: int
    on_track: int
    delayed: int
    progress_percent: float


class EventSummaryResponse(BaseModel):
    """
    Wrapper for event summary.
    """

    summary: EventSummary
