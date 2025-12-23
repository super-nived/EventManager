"""
Unit tests for EventService.
"""

import pytest

from app.core.exceptions import NotFoundError
from app.services.event_service import EventService


@pytest.mark.asyncio
async def test_list_events_counts_items(event_service: EventService) -> None:
    response = await event_service.list_events(
        year=2025, month=None, event_types=["project", "maintenance", "training"]
    )
    assert response.count == len(response.items)


@pytest.mark.asyncio
async def test_get_event_by_id_found(event_service: EventService) -> None:
    event = await event_service.get_event_by_id("event-1")
    assert event.id == "event-1"


@pytest.mark.asyncio
async def test_get_event_by_id_not_found(event_service: EventService) -> None:
    with pytest.raises(NotFoundError):
        await event_service.get_event_by_id("missing")
