"""
Project schemas.
"""

from datetime import date
from typing import Optional

from pydantic import BaseModel


class BOMItem(BaseModel):
    """
    Bill of materials item.
    """

    part_id: str
    description: str
    required_qty: float
    status: str
    work_order: Optional[str] = None
    po_number: Optional[str] = None
    est_arrival: Optional[date] = None
    actual_arrival: Optional[date] = None
    is_critical: bool = False


class WorkOrder(BaseModel):
    """
    Work order information.
    """

    wo_number: str
    product_code: str
    description: str
    quantity: float
    status: str
    commitment_date: date
    blocker: Optional[str] = None
    is_critical: bool = False


class ProjectDetailResponse(BaseModel):
    """
    Detailed project response.
    """

    id: str
    event_id: str
    sales_order: str
    work_order: str
    customer: str
    product_description: str
    quantity: float
    expected_delivery: date
    revised_delivery: Optional[date] = None
    priority: Optional[str] = None
    bom_items: list[BOMItem]
    work_orders: list[WorkOrder]
