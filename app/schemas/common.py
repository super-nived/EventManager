"""
Shared schemas and enums.
"""

from datetime import date
from enum import Enum
from typing import Generic, Optional, TypeVar

from pydantic import BaseModel, Field


class StatusEnum(str, Enum):
    """
    Event status values.
    """

    ON_TRACK = "on-track"
    DELAYED = "delayed"
    AT_RISK = "at-risk"


class EventTypeEnum(str, Enum):
    """
    Supported event types.
    """

    PROJECT = "project"
    MAINTENANCE = "maintenance"
    TRAINING = "training"


class DateRange(BaseModel):
    """
    Simple date range.
    """

    start_date: date
    end_date: date


T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):
    """
    Standard paginated response metadata.
    """

    items: list[T]
    count: int = Field(default=0)
    total: int = Field(default=0)
    page: int = Field(default=1)
    page_size: int = Field(default=20)
    total_pages: int = Field(default=1)
    has_next: bool = Field(default=False)
    has_prev: bool = Field(default=False)
