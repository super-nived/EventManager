"""
Project endpoints.
"""

from fastapi import APIRouter, Depends

from app.core.dependencies import get_project_service
from app.core.responses import success_response
from app.schemas.project import ProjectDetailResponse
from app.services.project_service import ProjectService

router = APIRouter()


@router.get("/{project_id}", response_model=ProjectDetailResponse)
async def get_project_detail(
    project_id: str,
    service: ProjectService = Depends(get_project_service),
):
    """
    Retrieve detailed project information.
    """
    result = await service.get_project_detail(project_id)
    return success_response(result, message="Project detail retrieved successfully")
