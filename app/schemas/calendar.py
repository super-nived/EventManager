"""
Calendar schemas.
"""

from datetime import date
from typing import List

from pydantic import BaseModel

from app.schemas.event import EventBase


class DayEvents(BaseModel):
    """
    Events for a specific day.
    """

    date: date
    events: List[EventBase]


class MonthCard(BaseModel):
    """
    Summary for a month.
    """

    month: int
    total: int
    on_track: int
    delayed: int
    progress_percent: float


class MonthViewResponse(BaseModel):
    """
    Month view response with day-level events.
    """

    year: int
    month: int
    days_in_month: int
    days: List[DayEvents]


class YearViewResponse(BaseModel):
    """
    Year view response with month summaries.
    """

    year: int
    months: List[MonthCard]
