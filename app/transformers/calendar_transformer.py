"""
Calendar data transformations.
"""

import calendar
from collections import defaultdict
from datetime import date
from typing import Iterable

from app.schemas.calendar import DayEvents, MonthCard, MonthViewResponse, YearViewResponse
from app.schemas.common import StatusEnum
from app.schemas.event import EventBase
from app.transformers.event_transformer import EventTransformer


class CalendarTransformer:
    """
    Builds calendar-specific response models.
    """

    def __init__(self) -> None:
        self._event_transformer = EventTransformer()

    def to_year_view(self, year: int, events: Iterable[dict]) -> YearViewResponse:
        event_models = [self._event_transformer.to_event(ev) for ev in events]
        month_buckets: dict[int, list[EventBase]] = defaultdict(list)
        for event in event_models:
            month_buckets[event.scheduled_date.month].append(event)

        months = [
            self._build_month_card(month, month_buckets.get(month, []))
            for month in range(1, 13)
        ]
        return YearViewResponse(year=year, months=months)

    def to_month_view(
        self, year: int, month: int, events: Iterable[dict]
    ) -> MonthViewResponse:
        event_models = [self._event_transformer.to_event(ev) for ev in events]
        days_in_month = calendar.monthrange(year, month)[1]
        day_buckets: dict[int, list[EventBase]] = defaultdict(list)
        for event in event_models:
            day_buckets[event.scheduled_date.day].append(event)

        days = [
            DayEvents(
                date=date(year, month, day),
                events=day_buckets.get(day, []),
            )
            for day in range(1, days_in_month + 1)
        ]
        return MonthViewResponse(
            year=year,
            month=month,
            days_in_month=days_in_month,
            days=days,
        )

    def _build_month_card(self, month: int, events: list[EventBase]) -> MonthCard:
        total = len(events)
        on_track = sum(1 for event in events if event.status == StatusEnum.ON_TRACK)
        delayed = sum(1 for event in events if event.status == StatusEnum.DELAYED)
        progress = (on_track / total * 100) if total else 0.0
        return MonthCard(
            month=month,
            total=total,
            on_track=on_track,
            delayed=delayed,
            progress_percent=round(progress, 2),
        )
