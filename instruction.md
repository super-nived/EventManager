# Event Scheduler API - Project Specification

## Project Overview

**Project Name:** Event Scheduler API  
**Framework:** FastAPI  
**Database:** PocketBase  
**Python Version:** 3.11+  
**Architecture:** Clean Architecture with SOLID Principles

---

## Table of Contents

1. [Project Structure](#1-project-structure)
2. [Coding Standards](#2-coding-standards)
3. [File Specifications](#3-file-specifications)
4. [Naming Conventions](#4-naming-conventions)
5. [Documentation Standards](#5-documentation-standards)
6. [Logging Standards](#6-logging-standards)
7. [Error Handling](#7-error-handling)
8. [Testing Standards](#8-testing-standards)
9. [API Response Standards](#9-api-response-standards)
10. [Database Schema](#10-database-schema)
11. [Environment Configuration](#11-environment-configuration)
12. [Dependencies](#12-dependencies)

---

## 1. Project Structure

```
app/
├── main.py                           # Application entry point
├── __init__.py
│
├── core/                             # Cross-cutting concerns
│   ├── __init__.py
│   ├── config.py                     # Environment & app settings
│   ├── security.py                   # JWT verification & auth helpers
│   ├── responses.py                  # Standardized response wrappers
│   ├── exceptions.py                 # Custom exception classes
│   ├── error_handler.py              # Global exception handlers
│   ├── logging_config.py             # Logging configuration
│   └── dependencies.py               # FastAPI dependency injection
│
├── api/                              # HTTP layer (thin controllers)
│   ├── __init__.py
│   └── v1/
│       ├── __init__.py
│       ├── router.py                 # Aggregates all v1 routers
│       ├── calendar.py               # Calendar view endpoints
│       ├── events.py                 # Event CRUD endpoints
│       ├── projects.py               # Project detail endpoints
│       ├── notes.py                  # Project notes endpoints
│       ├── stats.py                  # Dashboard statistics endpoints
│       └── dependencies.py           # Route-specific dependencies
│
├── services/                         # Business logic layer
│   ├── __init__.py
│   ├── interfaces/                   # Service abstractions
│   │   ├── __init__.py
│   │   ├── calendar_service_interface.py
│   │   ├── event_service_interface.py
│   │   ├── project_service_interface.py
│   │   ├── note_service_interface.py
│   │   └── stats_service_interface.py
│   ├── calendar_service.py           # Calendar business logic
│   ├── event_service.py              # Event business logic
│   ├── project_service.py            # Project business logic
│   ├── note_service.py               # Note business logic
│   └── stats_service.py              # Statistics business logic
│
├── repositories/                     # Data access layer
│   ├── __init__.py
│   ├── interfaces/                   # Repository abstractions
│   │   ├── __init__.py
│   │   ├── event_repository_interface.py
│   │   ├── project_repository_interface.py
│   │   └── note_repository_interface.py
│   └── pocketbase/                   # PocketBase implementation
│       ├── __init__.py
│       ├── client.py                 # PocketBase HTTP client
│       ├── base_repository.py        # Generic CRUD operations
│       ├── event_repository.py       # Event data access
│       ├── project_repository.py     # Project data access
│       └── note_repository.py        # Note data access
│
├── transformers/                     # Data transformation layer
│   ├── __init__.py
│   ├── event_transformer.py          # Event data transformations
│   ├── calendar_transformer.py       # Calendar view transformations
│   ├── project_transformer.py        # Project data transformations
│   └── stats_transformer.py          # Statistics transformations
│
├── schemas/                          # Pydantic models (API contracts)
│   ├── __init__.py
│   ├── common.py                     # Shared schemas
│   ├── event.py                      # Event schemas
│   ├── calendar.py                   # Calendar schemas
│   ├── project.py                    # Project schemas
│   └── note.py                       # Note schemas
│
├── domain/                           # Domain models (business entities)
│   ├── __init__.py
│   ├── event.py                      # Event entity
│   ├── project.py                    # Project entity
│   └── note.py                       # Note entity
│
├── background/                       # Background tasks
│   ├── __init__.py
│   ├── tasks.py                      # Async task definitions
│   ├── scheduler.py                  # Job scheduling
│   └── workers.py                    # Background workers
│
├── tests/                            # Test suite
│   ├── __init__.py
│   ├── conftest.py                   # Pytest fixtures
│   ├── unit/                         # Unit tests
│   │   ├── __init__.py
│   │   ├── services/
│   │   ├── transformers/
│   │   └── repositories/
│   └── integration/                  # Integration tests
│       ├── __init__.py
│       ├── test_calendar_api.py
│       ├── test_events_api.py
│       └── test_projects_api.py
│
├── .env.example                      # Environment template
├── requirements.txt                  # Production dependencies
├── requirements-dev.txt              # Development dependencies
├── pyproject.toml                    # Project configuration
├── Dockerfile                        # Container definition
├── docker-compose.yml                # Local development setup
└── README.md                         # Project documentation
```

---

## 2. Coding Standards

### 2.1 PEP 8 Compliance

All code MUST follow PEP 8 standards:

```python
# ============================================================================
# IMPORTS: Order and grouping
# ============================================================================

# Standard library imports (alphabetical)
import logging
import os
from datetime import date, datetime
from typing import Any, Optional

# Third-party imports (alphabetical)
from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, Field

# Local application imports (alphabetical)
from app.core.config import Settings
from app.core.dependencies import get_current_user
from app.services.calendar_service import CalendarService


# ============================================================================
# CONSTANTS: UPPER_SNAKE_CASE
# ============================================================================

MAX_RETRY_ATTEMPTS = 3
DEFAULT_PAGE_SIZE = 20
EVENT_TYPES = ["project", "maintenance", "training"]


# ============================================================================
# LINE LENGTH: Maximum 88 characters (Black formatter standard)
# ============================================================================

# Good: Break long lines appropriately
def get_events_by_date_range(
    start_date: date,
    end_date: date,
    event_types: list[str],
    status_filter: Optional[str] = None,
) -> list[dict]:
    """Retrieve events within a date range."""
    pass


# ============================================================================
# INDENTATION: 4 spaces (no tabs)
# ============================================================================

class EventService:
    """Service class for event business logic."""

    def __init__(self, repository: IEventRepository) -> None:
        """Initialize EventService with repository dependency."""
        self._repository = repository
        self._logger = logging.getLogger(__name__)


# ============================================================================
# BLANK LINES
# ============================================================================

# Two blank lines before top-level class/function definitions
# One blank line between method definitions inside a class
# No blank line after docstrings


# ============================================================================
# STRING QUOTES: Double quotes for strings
# ============================================================================

message = "This is the preferred style"
sql_query = "SELECT * FROM events WHERE type = 'project'"
```

### 2.2 Type Hints

All functions and methods MUST include type hints:

```python
from typing import Any, Optional, Union
from datetime import date, datetime


def calculate_progress(on_track: int, total: int) -> float:
    """
    Calculate progress percentage.

    Args:
        on_track: Number of items on track.
        total: Total number of items.

    Returns:
        Progress percentage as float (0.0 to 100.0).
    """
    if total == 0:
        return 0.0
    return round((on_track / total) * 100, 2)


async def fetch_events(
    year: int,
    month: Optional[int] = None,
    event_types: list[str] | None = None,
) -> list[dict[str, Any]]:
    """
    Fetch events with optional filtering.

    Args:
        year: The year to fetch events for.
        month: Optional month filter (1-12).
        event_types: Optional list of event types to filter.

    Returns:
        List of event dictionaries.
    """
    pass
```

### 2.3 Single Responsibility Principle (SRP)

Each function MUST do ONE thing only:

```python
# ============================================================================
# BAD: Function doing multiple things
# ============================================================================

def process_event(event_data: dict) -> dict:
    """DON'T DO THIS - Multiple responsibilities."""
    # Validates data
    if not event_data.get("name"):
        raise ValueError("Name required")
    
    # Transforms data
    event_data["name"] = event_data["name"].strip().title()
    
    # Saves to database
    db.save(event_data)
    
    # Sends notification
    send_email(event_data)
    
    return event_data


# ============================================================================
# GOOD: Separate functions for each responsibility
# ============================================================================

def validate_event_data(event_data: dict) -> None:
    """
    Validate event data for required fields.

    Args:
        event_data: Dictionary containing event information.

    Raises:
        ValidationError: If required fields are missing.
    """
    required_fields = ["name", "type", "scheduled_date"]
    
    for field in required_fields:
        if not event_data.get(field):
            raise ValidationError(f"Field '{field}' is required")


def normalize_event_name(name: str) -> str:
    """
    Normalize event name formatting.

    Args:
        name: Raw event name string.

    Returns:
        Cleaned and formatted event name.
    """
    return name.strip().title()


async def save_event(event_data: dict) -> dict:
    """
    Persist event to database.

    Args:
        event_data: Validated event dictionary.

    Returns:
        Saved event with generated ID.
    """
    return await repository.create(event_data)


async def notify_event_created(event: dict) -> None:
    """
    Send notification for newly created event.

    Args:
        event: Created event dictionary.
    """
    await notification_service.send(
        template="event_created",
        data=event,
    )
```

### 2.4 Function Length

Functions SHOULD NOT exceed 20-25 lines. Break into smaller functions:

```python
# ============================================================================
# GOOD: Small, focused functions
# ============================================================================

async def get_year_view(
    self,
    year: int,
    event_types: list[str],
) -> YearViewResponse:
    """
    Generate year view calendar data.

    Args:
        year: Target year for the view.
        event_types: List of event types to include.

    Returns:
        YearViewResponse with monthly breakdown.
    """
    self._logger.info(f"Generating year view for {year}")
    
    # Step 1: Fetch raw data
    events = await self._fetch_year_events(year, event_types)
    
    # Step 2: Aggregate by month
    monthly_data = self._aggregate_events_by_month(events)
    
    # Step 3: Calculate statistics
    statistics = self._calculate_year_statistics(monthly_data)
    
    # Step 4: Transform to response
    return self._transformer.to_year_view(year, monthly_data, statistics)


async def _fetch_year_events(
    self,
    year: int,
    event_types: list[str],
) -> list[dict]:
    """Fetch all events for a given year."""
    return await self._repository.get_by_year(year, event_types)


def _aggregate_events_by_month(
    self,
    events: list[dict],
) -> list[dict]:
    """Group events by month with counts."""
    monthly_buckets = {month: [] for month in range(1, 13)}
    
    for event in events:
        month = event["scheduled_date"].month
        monthly_buckets[month].append(event)
    
    return [
        self._build_month_summary(month, events)
        for month, events in monthly_buckets.items()
    ]


def _build_month_summary(
    self,
    month: int,
    events: list[dict],
) -> dict:
    """Build summary statistics for a single month."""
    total = len(events)
    on_track = sum(1 for e in events if e["status"] == "on-track")
    
    return {
        "month": month,
        "total": total,
        "on_track": on_track,
        "delayed": total - on_track,
    }
```

---

## 3. File Specifications

### 3.1 main.py

```python
"""
Event Scheduler API - Application Entry Point.

This module initializes the FastAPI application, registers routers,
configures middleware, and sets up event handlers for startup/shutdown.

Author: [Team Name]
Version: 1.0.0
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_v1_router
from app.core.config import get_settings
from app.core.error_handler import register_exception_handlers
from app.core.logging_config import setup_logging


# Initialize logger for this module
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager.

    Handles startup and shutdown events for the application.
    - Startup: Initialize connections, start background tasks.
    - Shutdown: Close connections, cleanup resources.

    Args:
        app: FastAPI application instance.

    Yields:
        None
    """
    # Startup
    logger.info("Starting Event Scheduler API...")
    setup_logging()
    logger.info("Application startup complete")
    
    yield
    
    # Shutdown
    logger.info("Shutting down Event Scheduler API...")
    logger.info("Application shutdown complete")


def create_application() -> FastAPI:
    """
    Application factory function.

    Creates and configures the FastAPI application instance
    with all middleware, routers, and handlers.

    Returns:
        Configured FastAPI application instance.
    """
    settings = get_settings()
    
    app = FastAPI(
        title=settings.app_name,
        description="API for Event Scheduler Application",
        version="1.0.0",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
        lifespan=lifespan,
    )
    
    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Register exception handlers
    register_exception_handlers(app)
    
    # Include API routers
    app.include_router(api_v1_router, prefix="/api/v1")
    
    logger.info(f"Application '{settings.app_name}' created successfully")
    
    return app


# Create application instance
app = create_application()
```

### 3.2 core/config.py

```python
"""
Application Configuration Module.

Handles all environment variables and application settings
using Pydantic BaseSettings for validation and type safety.

Environment variables are loaded from .env file and can be
overridden by actual environment variables.
"""

import logging
from functools import lru_cache
from typing import Optional

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


logger = logging.getLogger(__name__)


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.

    Attributes:
        app_name: Name of the application.
        app_env: Current environment (development/staging/production).
        debug: Enable debug mode.
        pocketbase_url: PocketBase server URL.
        pocketbase_admin_email: Admin email for PocketBase.
        pocketbase_admin_password: Admin password for PocketBase.
        jwt_secret_key: Secret key for JWT signing.
        jwt_algorithm: Algorithm for JWT encoding.
        jwt_expiry_minutes: Token expiration time in minutes.
        cors_origins: Allowed CORS origins.
        log_level: Logging level.
    """

    # Application Settings
    app_name: str = Field(
        default="Event Scheduler API",
        description="Name of the application",
    )
    app_env: str = Field(
        default="development",
        description="Current environment",
    )
    debug: bool = Field(
        default=False,
        description="Enable debug mode",
    )

    # PocketBase Settings
    pocketbase_url: str = Field(
        default="http://localhost:8090",
        description="PocketBase server URL",
    )
    pocketbase_admin_email: str = Field(
        description="Admin email for PocketBase authentication",
    )
    pocketbase_admin_password: str = Field(
        description="Admin password for PocketBase authentication",
    )

    # JWT Settings
    jwt_secret_key: str = Field(
        description="Secret key for JWT token signing",
    )
    jwt_algorithm: str = Field(
        default="HS256",
        description="Algorithm for JWT encoding",
    )
    jwt_expiry_minutes: int = Field(
        default=60,
        description="JWT token expiration time in minutes",
    )

    # CORS Settings
    cors_origins: list[str] = Field(
        default=["http://localhost:3000", "http://localhost:8080"],
        description="List of allowed CORS origins",
    )

    # Logging Settings
    log_level: str = Field(
        default="INFO",
        description="Logging level (DEBUG, INFO, WARNING, ERROR)",
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @field_validator("app_env")
    @classmethod
    def validate_environment(cls, value: str) -> str:
        """
        Validate application environment value.

        Args:
            value: Environment string to validate.

        Returns:
            Validated environment string in lowercase.

        Raises:
            ValueError: If environment is not valid.
        """
        allowed_envs = ["development", "staging", "production", "testing"]
        value_lower = value.lower()
        
        if value_lower not in allowed_envs:
            raise ValueError(
                f"Invalid environment: {value}. "
                f"Allowed: {', '.join(allowed_envs)}"
            )
        
        return value_lower

    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, value: str) -> str:
        """
        Validate logging level value.

        Args:
            value: Log level string to validate.

        Returns:
            Validated log level string in uppercase.

        Raises:
            ValueError: If log level is not valid.
        """
        allowed_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        value_upper = value.upper()
        
        if value_upper not in allowed_levels:
            raise ValueError(
                f"Invalid log level: {value}. "
                f"Allowed: {', '.join(allowed_levels)}"
            )
        
        return value_upper


@lru_cache
def get_settings() -> Settings:
    """
    Get cached application settings.

    Uses LRU cache to ensure settings are loaded only once
    and reused across the application.

    Returns:
        Settings instance with loaded configuration.
    """
    logger.debug("Loading application settings")
    return Settings()
```

### 3.3 core/logging_config.py

```python
"""
Logging Configuration Module.

Provides centralized logging configuration for the entire application.
Supports multiple output formats and destinations.
"""

import logging
import sys
from datetime import datetime
from typing import Optional

from app.core.config import get_settings


# Custom log format
LOG_FORMAT = (
    "%(asctime)s | %(levelname)-8s | %(name)s:%(funcName)s:%(lineno)d | %(message)s"
)
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


class ColoredFormatter(logging.Formatter):
    """
    Custom formatter with colored output for console logging.

    Provides color-coded log levels for better readability
    in terminal output.
    """

    # ANSI color codes
    COLORS = {
        "DEBUG": "\033[36m",     # Cyan
        "INFO": "\033[32m",      # Green
        "WARNING": "\033[33m",   # Yellow
        "ERROR": "\033[31m",     # Red
        "CRITICAL": "\033[35m",  # Magenta
        "RESET": "\033[0m",      # Reset
    }

    def format(self, record: logging.LogRecord) -> str:
        """
        Format log record with color coding.

        Args:
            record: Log record to format.

        Returns:
            Formatted log string with ANSI color codes.
        """
        color = self.COLORS.get(record.levelname, self.COLORS["RESET"])
        reset = self.COLORS["RESET"]
        
        record.levelname = f"{color}{record.levelname}{reset}"
        
        return super().format(record)


def setup_logging(log_level: Optional[str] = None) -> None:
    """
    Configure application-wide logging.

    Sets up logging handlers for console and optionally file output.
    Configures log format, level, and propagation.

    Args:
        log_level: Optional log level override. If not provided,
                   uses value from settings.
    """
    settings = get_settings()
    level = log_level or settings.log_level
    
    # Get root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    
    # Clear existing handlers
    root_logger.handlers.clear()
    
    # Console handler with colors
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(
        ColoredFormatter(LOG_FORMAT, datefmt=DATE_FORMAT)
    )
    root_logger.addHandler(console_handler)
    
    # Suppress noisy third-party loggers
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    
    logging.info(f"Logging configured with level: {level}")


def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance for a specific module.

    Args:
        name: Name for the logger, typically __name__.

    Returns:
        Configured logger instance.
    """
    return logging.getLogger(name)
```

### 3.4 core/exceptions.py

```python
"""
Custom Exception Classes.

Defines application-specific exceptions for different error scenarios.
All exceptions inherit from base ApplicationError for consistent handling.
"""

from typing import Any, Optional


class ApplicationError(Exception):
    """
    Base exception for all application errors.

    Attributes:
        message: Human-readable error message.
        code: Machine-readable error code.
        details: Additional error details.
        status_code: HTTP status code for API responses.
    """

    def __init__(
        self,
        message: str,
        code: str = "APPLICATION_ERROR",
        details: Optional[Any] = None,
        status_code: int = 500,
    ) -> None:
        """
        Initialize ApplicationError.

        Args:
            message: Human-readable error message.
            code: Machine-readable error code.
            details: Additional error details.
            status_code: HTTP status code.
        """
        self.message = message
        self.code = code
        self.details = details
        self.status_code = status_code
        super().__init__(self.message)

    def to_dict(self) -> dict[str, Any]:
        """
        Convert exception to dictionary for API response.

        Returns:
            Dictionary representation of the error.
        """
        return {
            "code": self.code,
            "message": self.message,
            "details": self.details,
        }


class NotFoundError(ApplicationError):
    """Exception raised when a requested resource is not found."""

    def __init__(
        self,
        resource: str,
        identifier: str,
        details: Optional[Any] = None,
    ) -> None:
        """
        Initialize NotFoundError.

        Args:
            resource: Type of resource not found (e.g., "Event", "Project").
            identifier: Identifier used in the search.
            details: Additional error details.
        """
        super().__init__(
            message=f"{resource} with identifier '{identifier}' not found",
            code="RESOURCE_NOT_FOUND",
            details=details,
            status_code=404,
        )


class ValidationError(ApplicationError):
    """Exception raised when data validation fails."""

    def __init__(
        self,
        message: str,
        field: Optional[str] = None,
        details: Optional[Any] = None,
    ) -> None:
        """
        Initialize ValidationError.

        Args:
            message: Validation error message.
            field: Name of the field that failed validation.
            details: Additional validation details.
        """
        error_details = {"field": field, **(details or {})}
        
        super().__init__(
            message=message,
            code="VALIDATION_ERROR",
            details=error_details,
            status_code=422,
        )


class UnauthorizedError(ApplicationError):
    """Exception raised when authentication fails."""

    def __init__(
        self,
        message: str = "Authentication required",
        details: Optional[Any] = None,
    ) -> None:
        """
        Initialize UnauthorizedError.

        Args:
            message: Error message.
            details: Additional error details.
        """
        super().__init__(
            message=message,
            code="UNAUTHORIZED",
            details=details,
            status_code=401,
        )


class ForbiddenError(ApplicationError):
    """Exception raised when user lacks permission."""

    def __init__(
        self,
        message: str = "Permission denied",
        details: Optional[Any] = None,
    ) -> None:
        """
        Initialize ForbiddenError.

        Args:
            message: Error message.
            details: Additional error details.
        """
        super().__init__(
            message=message,
            code="FORBIDDEN",
            details=details,
            status_code=403,
        )


class PocketBaseError(ApplicationError):
    """Exception raised when PocketBase operations fail."""

    def __init__(
        self,
        message: str,
        operation: str,
        details: Optional[Any] = None,
    ) -> None:
        """
        Initialize PocketBaseError.

        Args:
            message: Error message from PocketBase.
            operation: The operation that failed.
            details: Additional error details.
        """
        super().__init__(
            message=f"PocketBase error during {operation}: {message}",
            code="POCKETBASE_ERROR",
            details=details,
            status_code=502,
        )


class ConflictError(ApplicationError):
    """Exception raised when there's a resource conflict."""

    def __init__(
        self,
        message: str,
        details: Optional[Any] = None,
    ) -> None:
        """
        Initialize ConflictError.

        Args:
            message: Conflict description.
            details: Additional error details.
        """
        super().__init__(
            message=message,
            code="CONFLICT",
            details=details,
            status_code=409,
        )
```

### 3.5 core/error_handler.py

```python
"""
Global Exception Handler Module.

Registers exception handlers with FastAPI application
for consistent error response formatting across the API.
"""

import logging
from typing import Any

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import ValidationError as PydanticValidationError

from app.core.exceptions import ApplicationError
from app.core.responses import error_response


logger = logging.getLogger(__name__)


async def application_error_handler(
    request: Request,
    exc: ApplicationError,
) -> JSONResponse:
    """
    Handle custom application exceptions.

    Args:
        request: FastAPI request object.
        exc: ApplicationError instance.

    Returns:
        JSONResponse with formatted error.
    """
    logger.error(
        f"Application error: {exc.code} - {exc.message}",
        extra={
            "path": request.url.path,
            "method": request.method,
            "error_code": exc.code,
            "details": exc.details,
        },
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response(
            message=exc.message,
            code=exc.code,
            details=exc.details,
        ),
    )


async def validation_error_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    """
    Handle Pydantic validation errors from request parsing.

    Args:
        request: FastAPI request object.
        exc: RequestValidationError instance.

    Returns:
        JSONResponse with formatted validation errors.
    """
    errors = []
    
    for error in exc.errors():
        field = ".".join(str(loc) for loc in error["loc"])
        errors.append({
            "field": field,
            "message": error["msg"],
            "type": error["type"],
        })
    
    logger.warning(
        f"Validation error on {request.method} {request.url.path}",
        extra={"errors": errors},
    )
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=error_response(
            message="Validation failed",
            code="VALIDATION_ERROR",
            details=errors,
        ),
    )


async def generic_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """
    Handle unexpected exceptions.

    Catches all unhandled exceptions and returns a generic error response.
    Logs full exception details for debugging.

    Args:
        request: FastAPI request object.
        exc: Exception instance.

    Returns:
        JSONResponse with generic error message.
    """
    logger.exception(
        f"Unhandled exception on {request.method} {request.url.path}",
        extra={
            "exception_type": type(exc).__name__,
            "exception_message": str(exc),
        },
    )
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=error_response(
            message="An unexpected error occurred",
            code="INTERNAL_SERVER_ERROR",
            details=None,  # Don't expose internal details
        ),
    )


def register_exception_handlers(app: FastAPI) -> None:
    """
    Register all exception handlers with the FastAPI application.

    Args:
        app: FastAPI application instance.
    """
    app.add_exception_handler(ApplicationError, application_error_handler)
    app.add_exception_handler(RequestValidationError, validation_error_handler)
    app.add_exception_handler(Exception, generic_exception_handler)
    
    logger.info("Exception handlers registered successfully")
```

### 3.6 core/responses.py

```python
"""
Standardized API Response Module.

Provides consistent response formatting for all API endpoints.
Ensures uniform structure across success and error responses.
"""

from typing import Any, Optional


def success_response(
    data: Any,
    message: str = "Success",
    meta: Optional[dict[str, Any]] = None,
) -> dict[str, Any]:
    """
    Create standardized success response.

    Args:
        data: Response payload data.
        message: Success message.
        meta: Optional metadata (pagination, etc.).

    Returns:
        Formatted success response dictionary.

    Example:
        >>> success_response({"id": 1, "name": "Event"})
        {
            "success": True,
            "message": "Success",
            "data": {"id": 1, "name": "Event"},
            "meta": None
        }
    """
    return {
        "success": True,
        "message": message,
        "data": data,
        "meta": meta,
    }


def error_response(
    message: str,
    code: str = "ERROR",
    details: Optional[Any] = None,
) -> dict[str, Any]:
    """
    Create standardized error response.

    Args:
        message: Error message.
        code: Machine-readable error code.
        details: Additional error details.

    Returns:
        Formatted error response dictionary.

    Example:
        >>> error_response("Not found", "RESOURCE_NOT_FOUND")
        {
            "success": False,
            "error": {
                "code": "RESOURCE_NOT_FOUND",
                "message": "Not found",
                "details": None
            }
        }
    """
    return {
        "success": False,
        "error": {
            "code": code,
            "message": message,
            "details": details,
        },
    }


def paginated_response(
    data: list[Any],
    total: int,
    page: int,
    page_size: int,
    message: str = "Success",
) -> dict[str, Any]:
    """
    Create standardized paginated response.

    Args:
        data: List of items for current page.
        total: Total number of items.
        page: Current page number (1-indexed).
        page_size: Number of items per page.
        message: Success message.

    Returns:
        Formatted paginated response dictionary.

    Example:
        >>> paginated_response([{"id": 1}], total=100, page=1, page_size=20)
        {
            "success": True,
            "message": "Success",
            "data": [{"id": 1}],
            "meta": {
                "pagination": {
                    "total": 100,
                    "page": 1,
                    "page_size": 20,
                    "total_pages": 5,
                    "has_next": True,
                    "has_prev": False
                }
            }
        }
    """
    total_pages = (total + page_size - 1) // page_size if page_size > 0 else 0
    
    return {
        "success": True,
        "message": message,
        "data": data,
        "meta": {
            "pagination": {
                "total": total,
                "page": page,
                "page_size": page_size,
                "total_pages": total_pages,
                "has_next": page < total_pages,
                "has_prev": page > 1,
            },
        },
    }
```

### 3.7 core/dependencies.py

```python
"""
FastAPI Dependency Injection Module.

Provides reusable dependencies for route handlers including
database clients, authentication, and service factories.
"""

import logging
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.config import Settings, get_settings
from app.core.security import verify_jwt_token
from app.repositories.pocketbase.client import PocketBaseClient
from app.repositories.pocketbase.event_repository import EventRepository
from app.repositories.pocketbase.project_repository import ProjectRepository
from app.repositories.pocketbase.note_repository import NoteRepository
from app.services.calendar_service import CalendarService
from app.services.event_service import EventService
from app.services.project_service import ProjectService
from app.services.note_service import NoteService
from app.services.stats_service import StatsService


logger = logging.getLogger(__name__)
security = HTTPBearer()


async def get_pocketbase_client(
    settings: Annotated[Settings, Depends(get_settings)],
) -> PocketBaseClient:
    """
    Create PocketBase client dependency.

    Args:
        settings: Application settings.

    Yields:
        Configured PocketBase client instance.
    """
    logger.debug("Creating PocketBase client")
    
    client = PocketBaseClient(
        base_url=settings.pocketbase_url,
        admin_email=settings.pocketbase_admin_email,
        admin_password=settings.pocketbase_admin_password,
    )
    
    try:
        await client.authenticate()
        yield client
    finally:
        await client.close()


async def get_current_user(
    credentials: Annotated[
        HTTPAuthorizationCredentials,
        Depends(security),
    ],
    settings: Annotated[Settings, Depends(get_settings)],
) -> dict:
    """
    Validate JWT token and return current user.

    Args:
        credentials: HTTP Bearer token credentials.
        settings: Application settings.

    Returns:
        Decoded user payload from JWT.

    Raises:
        HTTPException: If token is invalid or expired.
    """
    token = credentials.credentials
    
    payload = verify_jwt_token(
        token=token,
        secret_key=settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )
    
    if payload is None:
        logger.warning("Invalid or expired JWT token")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    logger.debug(f"Authenticated user: {payload.get('sub')}")
    return payload


# ============================================================================
# Repository Dependencies
# ============================================================================

async def get_event_repository(
    client: Annotated[PocketBaseClient, Depends(get_pocketbase_client)],
) -> EventRepository:
    """
    Create EventRepository dependency.

    Args:
        client: PocketBase client instance.

    Returns:
        EventRepository instance.
    """
    return EventRepository(client)


async def get_project_repository(
    client: Annotated[PocketBaseClient, Depends(get_pocketbase_client)],
) -> ProjectRepository:
    """
    Create ProjectRepository dependency.

    Args:
        client: PocketBase client instance.

    Returns:
        ProjectRepository instance.
    """
    return ProjectRepository(client)


async def get_note_repository(
    client: Annotated[PocketBaseClient, Depends(get_pocketbase_client)],
) -> NoteRepository:
    """
    Create NoteRepository dependency.

    Args:
        client: PocketBase client instance.

    Returns:
        NoteRepository instance.
    """
    return NoteRepository(client)


# ============================================================================
# Service Dependencies
# ============================================================================

async def get_calendar_service(
    event_repo: Annotated[EventRepository, Depends(get_event_repository)],
) -> CalendarService:
    """
    Create CalendarService dependency.

    Args:
        event_repo: EventRepository instance.

    Returns:
        CalendarService instance.
    """
    return CalendarService(event_repository=event_repo)


async def get_event_service(
    event_repo: Annotated[EventRepository, Depends(get_event_repository)],
) -> EventService:
    """
    Create EventService dependency.

    Args:
        event_repo: EventRepository instance.

    Returns:
        EventService instance.
    """
    return EventService(event_repository=event_repo)


async def get_project_service(
    project_repo: Annotated[ProjectRepository, Depends(get_project_repository)],
    note_repo: Annotated[NoteRepository, Depends(get_note_repository)],
) -> ProjectService:
    """
    Create ProjectService dependency.

    Args:
        project_repo: ProjectRepository instance.
        note_repo: NoteRepository instance.

    Returns:
        ProjectService instance.
    """
    return ProjectService(
        project_repository=project_repo,
        note_repository=note_repo,
    )


async def get_note_service(
    note_repo: Annotated[NoteRepository, Depends(get_note_repository)],
) -> NoteService:
    """
    Create NoteService dependency.

    Args:
        note_repo: NoteRepository instance.

    Returns:
        NoteService instance.
    """
    return NoteService(note_repository=note_repo)


async def get_stats_service(
    event_repo: Annotated[EventRepository, Depends(get_event_repository)],
    project_repo: Annotated[ProjectRepository, Depends(get_project_repository)],
) -> StatsService:
    """
    Create StatsService dependency.

    Args:
        event_repo: EventRepository instance.
        project_repo: ProjectRepository instance.

    Returns:
        StatsService instance.
    """
    return StatsService(
        event_repository=event_repo,
        project_repository=project_repo,
    )
```

---

## 4. Naming Conventions

### 4.1 Files and Modules

| Type | Convention | Example |
|------|------------|---------|
| Module files | `snake_case.py` | `calendar_service.py` |
| Package directories | `snake_case/` | `repositories/` |
| Test files | `test_<module>.py` | `test_calendar_service.py` |

### 4.2 Classes

| Type | Convention | Example |
|------|------------|---------|
| Regular class | `PascalCase` | `CalendarService` |
| Exception class | `PascalCase` + `Error` | `NotFoundError` |
| Abstract/Interface | `I` prefix or `Interface` suffix | `IEventRepository` |
| Pydantic model | `PascalCase` | `EventResponse` |

### 4.3 Functions and Methods

| Type | Convention | Example |
|------|------------|---------|
| Public function | `snake_case` | `get_year_view()` |
| Private method | `_snake_case` | `_validate_date()` |
| Protected method | `_snake_case` | `_build_query()` |
| Async function | `snake_case` | `async def fetch_events()` |

### 4.4 Variables

| Type | Convention | Example |
|------|------------|---------|
| Local variable | `snake_case` | `event_count` |
| Instance attribute | `snake_case` | `self.event_repository` |
| Private attribute | `_snake_case` | `self._logger` |
| Constant | `UPPER_SNAKE_CASE` | `MAX_PAGE_SIZE` |
| Type alias | `PascalCase` | `EventDict = dict[str, Any]` |

### 4.5 API Endpoints

| Convention | Example |
|------------|---------|
| Plural nouns for collections | `/events`, `/projects` |
| Lowercase with hyphens | `/work-orders` |
| Version prefix | `/api/v1/` |
| Nested resources | `/projects/{id}/notes` |

---

## 5. Documentation Standards

### 5.1 Module Docstrings

Every module MUST have a docstring at the top:

```python
"""
Module Name and Brief Description.

Detailed description of what this module does, its purpose,
and how it fits into the larger application architecture.

Key Components:
    - Component1: Brief description.
    - Component2: Brief description.

Usage Example:
    >>> from app.services import CalendarService
    >>> service = CalendarService(repository)
    >>> result = await service.get_year_view(2025)

Author: Team Name
Version: 1.0.0
Since: 2025-01-01
"""
```

### 5.2 Class Docstrings

```python
class CalendarService:
    """
    Service for calendar-related business logic.

    Handles generation of various calendar views (year, month, week, day)
    and aggregation of events for display. Implements caching for
    frequently accessed data.

    Attributes:
        _event_repository: Repository for event data access.
        _transformer: Transformer for converting data to response format.
        _logger: Logger instance for this service.

    Example:
        >>> repo = EventRepository(client)
        >>> service = CalendarService(event_repository=repo)
        >>> year_view = await service.get_year_view(2025, ["project"])
    """
```

### 5.3 Function/Method Docstrings (Google Style)

```python
async def get_events_by_date_range(
    self,
    start_date: date,
    end_date: date,
    event_types: Optional[list[str]] = None,
    status: Optional[str] = None,
) -> list[EventResponse]:
    """
    Retrieve events within a specified date range.

    Fetches events from the repository filtered by date range
    and optional type/status filters. Results are sorted by
    scheduled date in ascending order.

    Args:
        start_date: Start date of the range (inclusive).
        end_date: End date of the range (inclusive).
        event_types: Optional list of event types to filter.
            Valid values: "project", "maintenance", "training".
            Defaults to all types if not specified.
        status: Optional status filter.
            Valid values: "on-track", "delayed".

    Returns:
        List of EventResponse objects matching the criteria,
        sorted by scheduled_date ascending.

    Raises:
        ValidationError: If start_date is after end_date.
        PocketBaseError: If database query fails.

    Example:
        >>> events = await service.get_events_by_date_range(
        ...     start_date=date(2025, 1, 1),
        ...     end_date=date(2025, 12, 31),
        ...     event_types=["project"],
        ... )
    """
```

### 5.4 Inline Comments

```python
def calculate_monthly_stats(events: list[dict]) -> dict:
    """Calculate statistics for a list of events."""
    
    # Initialize counters for each status type
    on_track_count = 0
    delayed_count = 0
    
    for event in events:
        # Check event status and increment appropriate counter
        if event.get("status") == "on-track":
            on_track_count += 1
        else:
            # All non "on-track" events are considered delayed
            delayed_count += 1
    
    # Calculate percentage (handle division by zero)
    total = len(events)
    progress = (on_track_count / total * 100) if total > 0 else 0.0
    
    return {
        "total": total,
        "on_track": on_track_count,
        "delayed": delayed_count,
        "progress_percent": round(progress, 2),
    }
```

---

## 6. Logging Standards

### 6.1 Logger Initialization

Every module MUST initialize its own logger:

```python
"""Module description."""

import logging

# Initialize module logger - MUST be at module level
logger = logging.getLogger(__name__)
```

### 6.2 Log Levels Usage

| Level | When to Use | Example |
|-------|-------------|---------|
| `DEBUG` | Detailed diagnostic info | Variable values, query params |
| `INFO` | Normal operation events | Request received, task completed |
| `WARNING` | Unexpected but handled | Missing optional field, retry attempt |
| `ERROR` | Error that's caught | Database connection failed |
| `CRITICAL` | System cannot continue | Configuration missing |

### 6.3 Logging Patterns

```python
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class EventService:
    """Service for event operations."""

    def __init__(self, repository: IEventRepository) -> None:
        """Initialize service."""
        self._repository = repository
        self._logger = logging.getLogger(__name__)

    async def get_event_by_id(self, event_id: str) -> Optional[dict]:
        """
        Fetch event by ID.

        Args:
            event_id: Unique event identifier.

        Returns:
            Event dictionary or None if not found.
        """
        # DEBUG: Log entry with parameters
        self._logger.debug(
            "Fetching event",
            extra={"event_id": event_id},
        )
        
        try:
            event = await self._repository.find_by_id(event_id)
            
            if event is None:
                # WARNING: Expected condition that might need attention
                self._logger.warning(
                    f"Event not found: {event_id}",
                    extra={"event_id": event_id},
                )
                return None
            
            # INFO: Successful operation
            self._logger.info(
                f"Event retrieved successfully: {event_id}",
                extra={
                    "event_id": event_id,
                    "event_type": event.get("type"),
                },
            )
            
            return event
            
        except Exception as exc:
            # ERROR: Something went wrong
            self._logger.error(
                f"Failed to fetch event {event_id}: {exc}",
                extra={
                    "event_id": event_id,
                    "error_type": type(exc).__name__,
                },
                exc_info=True,  # Include stack trace
            )
            raise


async def startup_check() -> None:
    """Verify application can start."""
    logger.info("Running startup checks...")
    
    if not settings.pocketbase_url:
        # CRITICAL: Cannot continue without this
        logger.critical(
            "PocketBase URL not configured - cannot start application"
        )
        raise SystemExit(1)
    
    logger.info("Startup checks completed successfully")
```

### 6.4 Structured Logging with Extra

Always use `extra` parameter for structured data:

```python
# Good: Structured logging
logger.info(
    "Event created successfully",
    extra={
        "event_id": event.id,
        "event_type": event.type,
        "user_id": current_user.id,
        "duration_ms": elapsed_time,
    },
)

# Avoid: String concatenation with sensitive data
# logger.info(f"User {user.email} created event {event.id}")  # DON'T DO THIS
```

---

## 7. Error Handling

### 7.1 Exception Hierarchy

```
ApplicationError (base)
├── NotFoundError (404)
├── ValidationError (422)
├── UnauthorizedError (401)
├── ForbiddenError (403)
├── ConflictError (409)
└── PocketBaseError (502)
```

### 7.2 Error Handling Patterns

```python
import logging
from app.core.exceptions import NotFoundError, ValidationError, PocketBaseError

logger = logging.getLogger(__name__)


async def update_event(
    self,
    event_id: str,
    update_data: EventUpdate,
) -> EventResponse:
    """
    Update an existing event.

    Args:
        event_id: ID of event to update.
        update_data: New event data.

    Returns:
        Updated event response.

    Raises:
        NotFoundError: If event doesn't exist.
        ValidationError: If update data is invalid.
        PocketBaseError: If database update fails.
    """
    # Validate input first
    self._validate_update_data(update_data)
    
    # Check existence
    existing = await self._repository.find_by_id(event_id)
    
    if existing is None:
        logger.warning(f"Attempted to update non-existent event: {event_id}")
        raise NotFoundError(
            resource="Event",
            identifier=event_id,
        )
    
    # Check business rules
    if existing["status"] == "completed":
        raise ValidationError(
            message="Cannot update completed events",
            field="status",
            details={"current_status": "completed"},
        )
    
    try:
        # Perform update
        updated = await self._repository.update(event_id, update_data.model_dump())
        
        logger.info(
            f"Event updated: {event_id}",
            extra={"event_id": event_id, "updated_fields": list(update_data.model_dump().keys())},
        )
        
        return self._transformer.to_response(updated)
        
    except Exception as exc:
        logger.error(
            f"Failed to update event {event_id}: {exc}",
            exc_info=True,
        )
        raise PocketBaseError(
            message=str(exc),
            operation="update",
            details={"event_id": event_id},
        )


def _validate_update_data(self, data: EventUpdate) -> None:
    """
    Validate event update data.

    Args:
        data: Update data to validate.

    Raises:
        ValidationError: If validation fails.
    """
    if data.scheduled_date and data.scheduled_date < date.today():
        raise ValidationError(
            message="Scheduled date cannot be in the past",
            field="scheduled_date",
        )
```

### 7.3 Try-Except Guidelines

```python
# ============================================================================
# GOOD: Specific exception handling
# ============================================================================

try:
    result = await repository.find_by_id(event_id)
except ConnectionError as exc:
    logger.error(f"Database connection failed: {exc}")
    raise PocketBaseError(message="Connection failed", operation="find")
except TimeoutError as exc:
    logger.error(f"Database timeout: {exc}")
    raise PocketBaseError(message="Request timeout", operation="find")


# ============================================================================
# AVOID: Catching generic Exception without re-raising
# ============================================================================

# DON'T DO THIS
try:
    result = await repository.find_by_id(event_id)
except Exception:
    return None  # Silently swallowing errors


# ============================================================================
# GOOD: If catching generic Exception, log and re-raise
# ============================================================================

try:
    result = await repository.find_by_id(event_id)
except Exception as exc:
    logger.exception(f"Unexpected error: {exc}")
    raise  # Re-raise the original exception
```

---

## 8. Testing Standards

### 8.1 Test File Structure

```python
"""
Unit tests for CalendarService.

Tests cover all calendar view generation functionality
including year, month, week, and day views.
"""

import pytest
from datetime import date
from unittest.mock import AsyncMock, MagicMock

from app.services.calendar_service import CalendarService
from app.schemas.calendar import YearViewResponse


# ============================================================================
# Fixtures
# ============================================================================

@pytest.fixture
def mock_event_repository() -> AsyncMock:
    """Create mock EventRepository."""
    repository = AsyncMock()
    repository.get_by_year.return_value = [
        {
            "id": "event-1",
            "name": "Test Event",
            "type": "project",
            "status": "on-track",
            "scheduled_date": date(2025, 3, 15),
        },
    ]
    return repository


@pytest.fixture
def calendar_service(mock_event_repository: AsyncMock) -> CalendarService:
    """Create CalendarService with mocked dependencies."""
    return CalendarService(event_repository=mock_event_repository)


# ============================================================================
# Test Cases
# ============================================================================

class TestGetYearView:
    """Tests for get_year_view method."""

    @pytest.mark.asyncio
    async def test_returns_all_twelve_months(
        self,
        calendar_service: CalendarService,
    ) -> None:
        """Year view should contain all 12 months."""
        # Arrange
        year = 2025
        event_types = ["project", "maintenance", "training"]

        # Act
        result = await calendar_service.get_year_view(year, event_types)

        # Assert
        assert len(result.months) == 12
        assert result.year == year

    @pytest.mark.asyncio
    async def test_filters_by_event_type(
        self,
        calendar_service: CalendarService,
        mock_event_repository: AsyncMock,
    ) -> None:
        """Should only include specified event types."""
        # Arrange
        year = 2025
        event_types = ["project"]

        # Act
        await calendar_service.get_year_view(year, event_types)

        # Assert
        mock_event_repository.get_by_year.assert_called_once_with(
            year, event_types
        )

    @pytest.mark.asyncio
    async def test_calculates_progress_correctly(
        self,
        calendar_service: CalendarService,
        mock_event_repository: AsyncMock,
    ) -> None:
        """Progress percentage should be calculated correctly."""
        # Arrange
        mock_event_repository.get_by_year.return_value = [
            {"id": "1", "status": "on-track", "scheduled_date": date(2025, 3, 1)},
            {"id": "2", "status": "on-track", "scheduled_date": date(2025, 3, 2)},
            {"id": "3", "status": "delayed", "scheduled_date": date(2025, 3, 3)},
        ]

        # Act
        result = await calendar_service.get_year_view(2025, ["project"])

        # Assert
        march = result.months[2]  # Index 2 = March
        assert march.on_track == 2
        assert march.delayed == 1
        assert march.progress_percent == 67  # 2/3 * 100


class TestGetMonthView:
    """Tests for get_month_view method."""

    @pytest.mark.asyncio
    async def test_returns_correct_days_in_month(
        self,
        calendar_service: CalendarService,
    ) -> None:
        """Month view should have correct number of days."""
        # Arrange
        year = 2025
        month = 2  # February 2025 has 28 days

        # Act
        result = await calendar_service.get_month_view(year, month)

        # Assert
        assert result.days_in_month == 28
```

### 8.2 Test Naming Convention

```python
# Pattern: test_<action>_<expected_result>_<condition>

def test_get_event_returns_none_when_not_found() -> None:
    """Should return None when event ID doesn't exist."""
    pass


def test_create_event_raises_validation_error_when_date_is_past() -> None:
    """Should raise ValidationError for past dates."""
    pass


def test_update_event_succeeds_with_valid_data() -> None:
    """Should update event when data is valid."""
    pass
```

### 8.3 Test Coverage Requirements

- **Minimum coverage:** 80%
- **Critical paths:** 100% (authentication, data validation)
- **Happy paths:** Required for all public methods
- **Error paths:** Required for all exception cases

---

## 9. API Response Standards

### 9.1 Success Response Format

```json
{
    "success": true,
    "message": "Events retrieved successfully",
    "data": {
        "items": [...],
        "count": 10
    },
    "meta": {
        "pagination": {
            "total": 100,
            "page": 1,
            "page_size": 20,
            "total_pages": 5,
            "has_next": true,
            "has_prev": false
        }
    }
}
```

### 9.2 Error Response Format

```json
{
    "success": false,
    "error": {
        "code": "VALIDATION_ERROR",
        "message": "Validation failed",
        "details": [
            {
                "field": "scheduled_date",
                "message": "Date cannot be in the past",
                "type": "value_error"
            }
        ]
    }
}
```

### 9.3 HTTP Status Codes

| Code | Meaning | When to Use |
|------|---------|-------------|
| 200 | OK | Successful GET, PUT, PATCH |
| 201 | Created | Successful POST creating resource |
| 204 | No Content | Successful DELETE |
| 400 | Bad Request | Malformed request syntax |
| 401 | Unauthorized | Missing/invalid authentication |
| 403 | Forbidden | Valid auth but no permission |
| 404 | Not Found | Resource doesn't exist |
| 409 | Conflict | Resource state conflict |
| 422 | Unprocessable | Validation failed |
| 500 | Server Error | Unexpected server error |
| 502 | Bad Gateway | External service (PocketBase) error |

---

## 10. Database Schema

### 10.1 PocketBase Collections

#### Events Collection

```javascript
// Collection: events
{
    "id": "string (auto)",
    "name": "string (required)",
    "type": "select [project, maintenance, training] (required)",
    "status": "select [on-track, delayed] (required)",
    "scheduled_date": "date (required)",
    "description": "text (optional)",
    "priority": "select [low, medium, high] (default: medium)",
    "created": "datetime (auto)",
    "updated": "datetime (auto)"
}
```

#### Projects Collection

```javascript
// Collection: projects
{
    "id": "string (auto)",
    "event_id": "relation (events)",
    "sales_order": "string (required)",
    "work_order": "string (required)",
    "customer": "string (required)",
    "account": "string (optional)",
    "product_description": "text (required)",
    "quantity": "number (required)",
    "department": "string (optional)",
    "expected_delivery": "date (required)",
    "revised_delivery": "date (optional)",
    "location": "string (optional)",
    "priority": "select [low, medium, high, critical]",
    "created": "datetime (auto)",
    "updated": "datetime (auto)"
}
```

#### BOM Items Collection

```javascript
// Collection: bom_items
{
    "id": "string (auto)",
    "project_id": "relation (projects)",
    "part_id": "string (required)",
    "description": "text (required)",
    "required_qty": "number (required)",
    "status": "select [available, partial, not-available]",
    "work_order": "string (optional)",
    "po_number": "string (optional)",
    "est_arrival": "date (optional)",
    "actual_arrival": "date (optional)",
    "is_critical": "bool (default: false)",
    "created": "datetime (auto)",
    "updated": "datetime (auto)"
}
```

#### Work Orders Collection

```javascript
// Collection: work_orders
{
    "id": "string (auto)",
    "project_id": "relation (projects)",
    "wo_number": "string (required)",
    "product_code": "string (required)",
    "description": "text (required)",
    "quantity": "number (required)",
    "status": "select [not-started, in-progress, completed, pending]",
    "commitment_date": "date (required)",
    "blocker": "text (optional)",
    "is_critical": "bool (default: false)",
    "created": "datetime (auto)",
    "updated": "datetime (auto)"
}
```

#### Notes Collection

```javascript
// Collection: notes
{
    "id": "string (auto)",
    "project_id": "relation (projects)",
    "author_name": "string (required)",
    "author_role": "string (optional)",
    "author_initials": "string (required, max: 3)",
    "category": "select [general, update, delay-reason, escalation]",
    "content": "text (required)",
    "created": "datetime (auto)",
    "updated": "datetime (auto)"
}
```

---

## 11. Environment Configuration

### 11.1 .env.example

```bash
# ============================================================================
# Application Settings
# ============================================================================
APP_NAME="Event Scheduler API"
APP_ENV=development
DEBUG=true

# ============================================================================
# PocketBase Configuration
# ============================================================================
POCKETBASE_URL=http://localhost:8090
POCKETBASE_ADMIN_EMAIL=admin@example.com
POCKETBASE_ADMIN_PASSWORD=your-secure-password

# ============================================================================
# JWT Configuration
# ============================================================================
JWT_SECRET_KEY=your-256-bit-secret-key-here
JWT_ALGORITHM=HS256
JWT_EXPIRY_MINUTES=60

# ============================================================================
# CORS Configuration
# ============================================================================
CORS_ORIGINS=["http://localhost:3000","http://localhost:8080"]

# ============================================================================
# Logging Configuration
# ============================================================================
LOG_LEVEL=INFO
```

---

## 12. Dependencies

### 12.1 requirements.txt

```txt
# Web Framework
fastapi==0.109.0
uvicorn[standard]==0.27.0

# Data Validation
pydantic==2.5.3
pydantic-settings==2.1.0

# HTTP Client
httpx==0.26.0

# Authentication
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4

# Date/Time
python-dateutil==2.8.2

# Async Support
anyio==4.2.0

# Environment
python-dotenv==1.0.0
```

### 12.2 requirements-dev.txt

```txt
-r requirements.txt

# Testing
pytest==7.4.4
pytest-asyncio==0.23.3
pytest-cov==4.1.0
httpx==0.26.0

# Code Quality
black==23.12.1
isort==5.13.2
flake8==7.0.0
mypy==1.8.0

# Pre-commit
pre-commit==3.6.0
```

---

## 13. Quick Reference Commands

```bash
# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run tests
pytest
pytest --cov=app --cov-report=html

# Code formatting
black app/
isort app/

# Type checking
mypy app/

# Linting
flake8 app/
```

---

## 14. Implementation Checklist

### Phase 1: Core Setup
- [ ] Create project structure
- [ ] Implement `core/config.py`
- [ ] Implement `core/logging_config.py`
- [ ] Implement `core/exceptions.py`
- [ ] Implement `core/responses.py`
- [ ] Implement `core/error_handler.py`
- [ ] Create `main.py` with basic app

### Phase 2: Data Layer
- [ ] Implement `repositories/pocketbase/client.py`
- [ ] Implement `repositories/pocketbase/base_repository.py`
- [ ] Implement `repositories/interfaces/`
- [ ] Implement specific repositories (event, project, note)

### Phase 3: Business Logic
- [ ] Implement `services/interfaces/`
- [ ] Implement `services/calendar_service.py`
- [ ] Implement `services/event_service.py`
- [ ] Implement `services/project_service.py`
- [ ] Implement `services/note_service.py`
- [ ] Implement `services/stats_service.py`

### Phase 4: API Layer
- [ ] Implement `schemas/` (all Pydantic models)
- [ ] Implement `transformers/`
- [ ] Implement `api/v1/` routes
- [ ] Implement `core/dependencies.py`

### Phase 5: Testing & Documentation
- [ ] Write unit tests
- [ ] Write integration tests
- [ ] Generate API documentation
- [ ] Create README.md

---

## End of Specification

**Document Version:** 1.0.0  
**Last Updated:** 2025-01-01  
**Author:** Development Team