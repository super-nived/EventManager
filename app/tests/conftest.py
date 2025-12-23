"""
Shared pytest fixtures.
"""

import pytest

from app.repositories.pocketbase.event_repository import EventRepository
from app.repositories.pocketbase.note_repository import NoteRepository
from app.repositories.pocketbase.project_repository import ProjectRepository
from app.repositories.pocketbase.client import PocketBaseClient
from app.services.calendar_service import CalendarService
from app.services.event_service import EventService
from app.services.note_service import NoteService
from app.services.project_service import ProjectService
from app.transformers.calendar_transformer import CalendarTransformer
from app.transformers.event_transformer import EventTransformer
from app.transformers.project_transformer import ProjectTransformer


@pytest.fixture()
def client() -> PocketBaseClient:
    return PocketBaseClient(
        base_url="http://localhost:8090",
        admin_email="",
        admin_password="",
    )


@pytest.fixture()
def event_repository(client: PocketBaseClient) -> EventRepository:
    return EventRepository(client=client)


@pytest.fixture()
def project_repository(client: PocketBaseClient) -> ProjectRepository:
    return ProjectRepository(client=client)


@pytest.fixture()
def note_repository(client: PocketBaseClient) -> NoteRepository:
    return NoteRepository(client=client)


@pytest.fixture()
def event_service(event_repository: EventRepository) -> EventService:
    return EventService(repository=event_repository, transformer=EventTransformer())


@pytest.fixture()
def calendar_service(event_repository: EventRepository) -> CalendarService:
    return CalendarService(
        repository=event_repository,
        transformer=CalendarTransformer(),
    )


@pytest.fixture()
def project_service(
    project_repository: ProjectRepository,
    note_repository: NoteRepository,
) -> ProjectService:
    return ProjectService(
        project_repository=project_repository,
        note_repository=note_repository,
        transformer=ProjectTransformer(),
    )


@pytest.fixture()
def note_service(note_repository: NoteRepository) -> NoteService:
    return NoteService(note_repository=note_repository, transformer=ProjectTransformer())
