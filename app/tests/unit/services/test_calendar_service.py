"""
Unit tests for CalendarService.
"""

import pytest

from app.services.calendar_service import CalendarService


@pytest.mark.asyncio
async def test_year_view_returns_twelve_months(calendar_service: CalendarService) -> None:
    result = await calendar_service.get_year_view(
        year=2025, event_types=["project", "maintenance", "training"]
    )
    assert len(result.months) == 12
    assert result.year == 2025


@pytest.mark.asyncio
async def test_month_view_returns_days(calendar_service: CalendarService) -> None:
    result = await calendar_service.get_month_view(
        year=2025,
        month=3,
        event_types=["project", "maintenance", "training"],
    )
    assert result.month == 3
    assert result.days_in_month == 31
