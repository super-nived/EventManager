"""
Statistics business logic.
"""

import logging
from datetime import date

from app.repositories.interfaces.event_repository_interface import IEventRepository
from app.services.interfaces.stats_service_interface import IStatsService
from app.transformers.stats_transformer import StatsTransformer

logger = logging.getLogger(__name__)


class StatsService(IStatsService):
    """
    Service for dashboard statistics.
    """

    def __init__(
        self,
        event_repository: IEventRepository,
        transformer: StatsTransformer,
    ) -> None:
        self._repository = event_repository
        self._transformer = transformer

    async def get_summary(self):
        logger.info("Generating statistics summary")
        current_year = date.today().year
        events = await self._repository.get_by_year(
            year=current_year,
            event_types=["project", "maintenance", "training"],
        )
        return self._transformer.to_summary(events)
