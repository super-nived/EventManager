"""
Domain entity for projects.
"""

from dataclasses import dataclass
from datetime import date
from typing import Optional

from app.schemas.project import BOMItem, WorkOrder


@dataclass(slots=True)
class Project:
    """
    Project aggregate.
    """

    id: str
    event_id: str
    sales_order: str
    work_order: str
    customer: str
    product_description: str
    quantity: float
    expected_delivery: date
    revised_delivery: Optional[date]
    priority: Optional[str]
    bom_items: list[BOMItem]
    work_orders: list[WorkOrder]
