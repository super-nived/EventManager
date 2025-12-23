"""
Project data transformations.
"""

from typing import Any

from app.schemas.project import BOMItem, ProjectDetailResponse, WorkOrder


class ProjectTransformer:
    """
    Builds project response models from repository payloads.
    """

    def to_detail(
        self,
        project: dict[str, Any],
        bom_items: list[dict[str, Any]],
        work_orders: list[dict[str, Any]],
    ) -> ProjectDetailResponse:
        return ProjectDetailResponse(
            id=project["id"],
            event_id=project["event_id"],
            sales_order=project["sales_order"],
            work_order=project["work_order"],
            customer=project["customer"],
            product_description=project["product_description"],
            quantity=project["quantity"],
            expected_delivery=project["expected_delivery"],
            revised_delivery=project.get("revised_delivery"),
            priority=project.get("priority"),
            bom_items=[BOMItem(**item) for item in bom_items],
            work_orders=[WorkOrder(**item) for item in work_orders],
        )
