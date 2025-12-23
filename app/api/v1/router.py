"""
API v1 router aggregator.
"""

from fastapi import APIRouter

from app.api.v1 import calendar, events, notes, projects, stats

api_v1_router = APIRouter()

api_v1_router.include_router(calendar.router, prefix="/calendar", tags=["calendar"])
api_v1_router.include_router(events.router, prefix="/events", tags=["events"])
api_v1_router.include_router(projects.router, prefix="/projects", tags=["projects"])
api_v1_router.include_router(notes.router, prefix="/notes", tags=["notes"])
api_v1_router.include_router(stats.router, prefix="/stats", tags=["stats"])
