"""
Unit tests for ProjectService.
"""

import pytest

from app.core.exceptions import NotFoundError
from app.services.project_service import ProjectService


@pytest.mark.asyncio
async def test_get_project_detail_returns_data(project_service: ProjectService) -> None:
    result = await project_service.get_project_detail("project-1")
    assert result.id == "project-1"
    assert result.bom_items
    assert result.work_orders


@pytest.mark.asyncio
async def test_get_project_detail_not_found(project_service: ProjectService) -> None:
    with pytest.raises(NotFoundError):
        await project_service.get_project_detail("unknown")
