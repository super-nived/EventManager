"""
PocketBase-backed project repository (stubbed).
"""

from __future__ import annotations

from typing import Any, Optional

from app.repositories.interfaces.project_repository_interface import IProjectRepository
from app.repositories.pocketbase.base_repository import BaseRepository
from app.repositories.pocketbase.client import PocketBaseClient


class ProjectRepository(BaseRepository, IProjectRepository):
    """
    Project data access implementation.
    """

    collection = "projects"

    SAMPLE_PROJECTS: dict[str, dict[str, Any]] = {
        "project-1": {
            "id": "project-1",
            "event_id": "event-1",
            "sales_order": "SO-1001",
            "work_order": "WO-5001",
            "customer": "Acme Corp",
            "product_description": "Widget Assembly",
            "quantity": 100,
            "expected_delivery": "2025-04-01",
            "revised_delivery": None,
            "priority": "high",
        }
    }

    SAMPLE_BOM = {
        "project-1": [
            {
                "part_id": "P-001",
                "description": "Motor",
                "required_qty": 10,
                "status": "available",
                "is_critical": True,
            },
            {
                "part_id": "P-002",
                "description": "Housing",
                "required_qty": 100,
                "status": "partial",
                "is_critical": False,
            },
        ]
    }

    SAMPLE_WORK_ORDERS = {
        "project-1": [
            {
                "wo_number": "WO-5001",
                "product_code": "WDG-01",
                "description": "Assemble widgets",
                "quantity": 100,
                "status": "in-progress",
                "commitment_date": "2025-03-28",
                "is_critical": False,
            }
        ]
    }

    def __init__(self, client: PocketBaseClient) -> None:
        super().__init__(client)

    async def find_by_id(self, project_id: str) -> Optional[dict[str, Any]]:
        return self.SAMPLE_PROJECTS.get(project_id)

    async def get_bom_items(self, project_id: str) -> list[dict[str, Any]]:
        return self.SAMPLE_BOM.get(project_id, [])

    async def get_work_orders(self, project_id: str) -> list[dict[str, Any]]:
        return self.SAMPLE_WORK_ORDERS.get(project_id, [])
