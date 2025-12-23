"""
Calendar endpoints.
"""

from fastapi import APIRouter, Depends, Query

from app.core.dependencies import get_calendar_service
from app.core.responses import success_response
from app.schemas.calendar import MonthViewResponse, YearViewResponse
from app.services.calendar_service import CalendarService

router = APIRouter()


@router.get("/year/{year}", response_model=YearViewResponse)
async def get_year_calendar(
    year: int,
    event_types: list[str] = Query(default_factory=lambda: ["project", "maintenance", "training"]),
    service: CalendarService = Depends(get_calendar_service),
):
    """
    Get calendar data for a full year.
    """
    result = await service.get_year_view(year, event_types)
    return success_response(result, message="Year view retrieved successfully")


@router.get("/month/{year}/{month}", response_model=MonthViewResponse)
async def get_month_calendar(
    year: int,
    month: int,
    event_types: list[str] = Query(default_factory=lambda: ["project", "maintenance", "training"]),
    service: CalendarService = Depends(get_calendar_service),
):
    """
    Get calendar data for a specific month.
    """
    result = await service.get_month_view(year, month, event_types)
    return success_response(result, message="Month view retrieved successfully")
