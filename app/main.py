"""
Event Scheduler API - Application Entry Point.

Initializes FastAPI, registers routers, configures middleware, and sets up
lifespan handlers for startup and shutdown.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_v1_router
from app.core.config import get_settings
from app.core.error_handler import register_exception_handlers
from app.core.logging_config import setup_logging

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager.

    Handles startup and shutdown events for the application.
    """
    logger.info("Starting Event Scheduler API...")
    setup_logging()
    logger.info("Application startup complete")

    yield

    logger.info("Shutting down Event Scheduler API...")
    logger.info("Application shutdown complete")


def create_application() -> FastAPI:
    """
    Application factory function.

    Creates and configures the FastAPI application instance with middleware,
    routers, and exception handlers.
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

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    register_exception_handlers(app)
    app.include_router(api_v1_router, prefix="/api/v1")

    logger.info("Application '%s' created successfully", settings.app_name)
    return app


app = create_application()
