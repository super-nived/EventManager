"""
PocketBase-backed event repository (stubbed).
"""

from __future__ import annotations

from datetime import date
from typing import Any, Optional

from app.repositories.interfaces.event_repository_interface import IEventRepository
from app.repositories.pocketbase.base_repository import BaseRepository
from app.repositories.pocketbase.client import PocketBaseClient


class EventRepository(BaseRepository, IEventRepository):
    """
    Event data access implementation.
    """

    collection = "events"

    SAMPLE_EVENTS: list[dict[str, Any]] = [
        {
            "id": "event-1",
            "name": "Project Kickoff",
            "type": "project",
            "status": "on-track",
            "scheduled_date": date(2025, 3, 15),
        },
        {
            "id": "event-2",
            "name": "Maintenance Check",
            "type": "maintenance",
            "status": "delayed",
            "scheduled_date": date(2025, 4, 10),
        },
        {
            "id": "event-3",
            "name": "Training Session",
            "type": "training",
            "status": "on-track",
            "scheduled_date": date(2025, 5, 5),
        },
    ]

    def __init__(self, client: PocketBaseClient) -> None:
        super().__init__(client)

    async def get_by_year(
        self, year: int, event_types: list[str]
    ) -> list[dict[str, Any]]:
        return [
            event
            for event in self.SAMPLE_EVENTS
            if event["scheduled_date"].year == year
            and event["type"] in event_types
        ]

    async def get_by_month(
        self, year: int, month: int, event_types: list[str]
    ) -> list[dict[str, Any]]:
        return [
            event
            for event in await self.get_by_year(year, event_types)
            if event["scheduled_date"].month == month
        ]

    async def find_by_id(self, event_id: str) -> Optional[dict[str, Any]]:
        return next((event for event in self.SAMPLE_EVENTS if event["id"] == event_id), None)
