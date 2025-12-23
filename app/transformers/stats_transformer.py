"""
Statistics data transformations.
"""

from typing import Iterable

from app.schemas.common import StatusEnum
from app.schemas.event import EventSummary, EventSummaryResponse
from app.transformers.event_transformer import EventTransformer


class StatsTransformer:
    """
    Builds statistical summaries from events.
    """

    def __init__(self) -> None:
        self._event_transformer = EventTransformer()

    def to_summary(self, events: Iterable[dict]) -> EventSummaryResponse:
        event_models = [self._event_transformer.to_event(event) for event in events]
        total = len(event_models)
        on_track = sum(1 for event in event_models if event.status == StatusEnum.ON_TRACK)
        delayed = sum(1 for event in event_models if event.status == StatusEnum.DELAYED)
        progress = (on_track / total * 100) if total else 0.0

        summary = EventSummary(
            total=total,
            on_track=on_track,
            delayed=delayed,
            progress_percent=round(progress, 2),
        )
        return EventSummaryResponse(summary=summary)
