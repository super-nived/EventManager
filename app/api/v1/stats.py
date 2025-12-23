"""
Statistics endpoints.
"""

from fastapi import APIRouter, Depends

from app.core.dependencies import get_stats_service
from app.core.responses import success_response
from app.schemas.event import EventSummaryResponse
from app.services.stats_service import StatsService

router = APIRouter()


@router.get("/summary", response_model=EventSummaryResponse)
async def get_stats_summary(
    service: StatsService = Depends(get_stats_service),
):
    """
    Return dashboard summary statistics.
    """
    stats = await service.get_summary()
    return success_response(stats, message="Statistics retrieved successfully")
