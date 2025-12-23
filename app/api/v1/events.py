"""
Event endpoints.
"""

from typing import Optional

from fastapi import APIRouter, Depends, Query

from app.core.dependencies import get_event_service
from app.core.responses import success_response
from app.schemas.event import EventListResponse, EventResponse
from app.services.event_service import EventService

router = APIRouter()


@router.get("/", response_model=EventListResponse)
async def list_events(
    year: int,
    month: Optional[int] = None,
    event_types: list[str] = Query(default_factory=lambda: ["project", "maintenance", "training"]),
    service: EventService = Depends(get_event_service),
):
    """
    List events for a given year and optional month.
    """
    events = await service.list_events(year=year, month=month, event_types=event_types)
    return success_response(events, message="Events retrieved successfully")


@router.get("/{event_id}", response_model=EventResponse)
async def get_event_detail(
    event_id: str,
    service: EventService = Depends(get_event_service),
):
    """
    Get detail for a single event.
    """
    event = await service.get_event_by_id(event_id)
    return success_response(event, message="Event retrieved successfully")
