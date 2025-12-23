"""
Project business logic.
"""

import logging

from app.core.exceptions import NotFoundError
from app.repositories.interfaces.note_repository_interface import INoteRepository
from app.repositories.interfaces.project_repository_interface import IProjectRepository
from app.services.interfaces.project_service_interface import IProjectService
from app.transformers.project_transformer import ProjectTransformer

logger = logging.getLogger(__name__)


class ProjectService(IProjectService):
    """
    Service for project operations.
    """

    def __init__(
        self,
        project_repository: IProjectRepository,
        note_repository: INoteRepository,
        transformer: ProjectTransformer,
    ) -> None:
        self._projects = project_repository
        self._notes = note_repository
        self._transformer = transformer

    async def get_project_detail(self, project_id: str):
        logger.info("Retrieving project detail", extra={"project_id": project_id})
        project = await self._projects.find_by_id(project_id)
        if not project:
            raise NotFoundError(resource="Project", identifier=project_id)

        bom_items = await self._projects.get_bom_items(project_id)
        work_orders = await self._projects.get_work_orders(project_id)
        return self._transformer.to_detail(project, bom_items, work_orders)
