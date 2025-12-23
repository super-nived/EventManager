"""
Calendar business logic.
"""

import logging
from typing import Iterable, Optional

from app.repositories.interfaces.event_repository_interface import IEventRepository
from app.services.interfaces.calendar_service_interface import ICalendarService
from app.transformers.calendar_transformer import CalendarTransformer

logger = logging.getLogger(__name__)


class CalendarService(ICalendarService):
    """
    Service for calendar views.
    """

    def __init__(
        self,
        repository: IEventRepository,
        transformer: CalendarTransformer,
    ) -> None:
        self._repository = repository
        self._transformer = transformer

    async def get_year_view(self, year: int, event_types: list[str]):
        logger.info("Generating year view", extra={"year": year, "event_types": event_types})
        events = await self._repository.get_by_year(year, event_types)
        return self._transformer.to_year_view(year, events)

    async def get_month_view(self, year: int, month: int, event_types: list[str]):
        logger.info(
            "Generating month view",
            extra={"year": year, "month": month, "event_types": event_types},
        )
        events = await self._repository.get_by_month(year, month, event_types)
        return self._transformer.to_month_view(year, month, events)
