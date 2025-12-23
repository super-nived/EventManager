"""
Event business logic.
"""

import logging
from typing import Optional

from app.core.exceptions import NotFoundError
from app.repositories.interfaces.event_repository_interface import IEventRepository
from app.services.interfaces.event_service_interface import IEventService
from app.transformers.event_transformer import EventTransformer

logger = logging.getLogger(__name__)


class EventService(IEventService):
    """
    Service for event operations.
    """

    def __init__(
        self,
        repository: IEventRepository,
        transformer: EventTransformer,
    ) -> None:
        self._repository = repository
        self._transformer = transformer

    async def list_events(
        self, year: int, month: Optional[int], event_types: list[str]
    ):
        logger.debug(
            "Listing events",
            extra={"year": year, "month": month, "event_types": event_types},
        )
        events = (
            await self._repository.get_by_month(year, month, event_types)
            if month
            else await self._repository.get_by_year(year, event_types)
        )
        return self._transformer.to_list_response(events)

    async def get_event_by_id(self, event_id: str):
        logger.debug("Fetching event by id", extra={"event_id": event_id})
        event = await self._repository.find_by_id(event_id)
        if not event:
            raise NotFoundError(resource="Event", identifier=event_id)
        return self._transformer.to_event_response(event)
