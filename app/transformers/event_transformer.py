"""
Event data transformations.
"""

from datetime import date
from typing import Any, Optional

from app.schemas.common import EventTypeEnum, StatusEnum
from app.schemas.event import EventBase, EventListResponse, EventResponse


class EventTransformer:
    """
    Transforms raw repository data into API schemas.
    """

    def to_event(self, payload: dict[str, Any]) -> EventBase:
        return EventBase(
            id=payload["id"],
            name=payload["name"],
            type=EventTypeEnum(payload["type"]),
            status=StatusEnum(payload["status"]),
            scheduled_date=self._parse_date(payload["scheduled_date"]),
        )

    def to_event_response(self, payload: dict[str, Any]) -> EventResponse:
        return EventResponse(
            **self.to_event(payload).model_dump(),
            description=payload.get("description"),
            priority=payload.get("priority"),
        )

    def to_list_response(self, items: list[dict[str, Any]]) -> EventListResponse:
        events = [self.to_event(item) for item in items]
        return EventListResponse(items=events, count=len(events))

    def _parse_date(self, value: Any) -> date:
        if isinstance(value, date):
            return value
        return date.fromisoformat(str(value))
