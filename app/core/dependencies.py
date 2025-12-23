"""
Shared dependency providers for FastAPI routes.
"""

from functools import lru_cache

from app.core.config import Settings, get_settings
from app.repositories.pocketbase.client import PocketBaseClient
from app.repositories.pocketbase.event_repository import EventRepository
from app.repositories.pocketbase.note_repository import NoteRepository
from app.repositories.pocketbase.project_repository import ProjectRepository
from app.services.calendar_service import CalendarService
from app.services.event_service import EventService
from app.services.note_service import NoteService
from app.services.project_service import ProjectService
from app.services.stats_service import StatsService
from app.transformers.calendar_transformer import CalendarTransformer
from app.transformers.event_transformer import EventTransformer
from app.transformers.project_transformer import ProjectTransformer
from app.transformers.stats_transformer import StatsTransformer


@lru_cache
def get_client() -> PocketBaseClient:
    """
    Provide a shared PocketBase client instance.
    """
    settings = get_settings()
    return PocketBaseClient(
        base_url=settings.pocketbase_url,
        admin_email=settings.pocketbase_admin_email,
        admin_password=settings.pocketbase_admin_password,
    )


def get_settings_dependency() -> Settings:
    """
    FastAPI dependency for settings.
    """
    return get_settings()


def get_event_repository() -> EventRepository:
    """
    Dependency for event repository.
    """
    return EventRepository(client=get_client())


def get_project_repository() -> ProjectRepository:
    """
    Dependency for project repository.
    """
    return ProjectRepository(client=get_client())


def get_note_repository() -> NoteRepository:
    """
    Dependency for note repository.
    """
    return NoteRepository(client=get_client())


def get_event_service() -> EventService:
    """
    Dependency for event service.
    """
    return EventService(
        repository=get_event_repository(),
        transformer=EventTransformer(),
    )


def get_calendar_service() -> CalendarService:
    """
    Dependency for calendar service.
    """
    return CalendarService(
        repository=get_event_repository(),
        transformer=CalendarTransformer(),
    )


def get_project_service() -> ProjectService:
    """
    Dependency for project service.
    """
    return ProjectService(
        project_repository=get_project_repository(),
        note_repository=get_note_repository(),
        transformer=ProjectTransformer(),
    )


def get_note_service() -> NoteService:
    """
    Dependency for note service.
    """
    return NoteService(
        note_repository=get_note_repository(),
        transformer=ProjectTransformer(),
    )


def get_stats_service() -> StatsService:
    """
    Dependency for stats service.
    """
    return StatsService(
        event_repository=get_event_repository(),
        transformer=StatsTransformer(),
    )
