"""
Global exception handlers registration.
"""

import logging
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.core import exceptions as exc
from app.core.responses import error_response

logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    """
    Register application-wide exception handlers.
    """

    @app.exception_handler(exc.NotFoundError)
    async def handle_not_found(
        _, error: exc.NotFoundError
    ) -> JSONResponse:  # pragma: no cover - FastAPI wiring
        return error_response(
            code=error.code,
            message=str(error),
            status_code=404,
            details=[error.details],
        )

    @app.exception_handler(exc.ValidationError)
    async def handle_validation(
        _, error: exc.ValidationError
    ) -> JSONResponse:  # pragma: no cover
        return error_response(
            code=error.code,
            message=str(error),
            status_code=422,
            details=[error.details] if error.details else [],
        )

    @app.exception_handler(exc.UnauthorizedError)
    async def handle_unauthorized(
        _, error: exc.UnauthorizedError
    ) -> JSONResponse:  # pragma: no cover
        return error_response(
            code=error.code,
            message=str(error),
            status_code=401,
        )

    @app.exception_handler(exc.ForbiddenError)
    async def handle_forbidden(
        _, error: exc.ForbiddenError
    ) -> JSONResponse:  # pragma: no cover
        return error_response(
            code=error.code,
            message=str(error),
            status_code=403,
        )

    @app.exception_handler(exc.ConflictError)
    async def handle_conflict(
        _, error: exc.ConflictError
    ) -> JSONResponse:  # pragma: no cover
        return error_response(
            code=error.code,
            message=str(error),
            status_code=409,
        )

    @app.exception_handler(exc.PocketBaseError)
    async def handle_pocketbase(
        _, error: exc.PocketBaseError
    ) -> JSONResponse:  # pragma: no cover
        return error_response(
            code=error.code,
            message=str(error),
            status_code=502,
            details=[error.details],
        )

    @app.exception_handler(Exception)
    async def handle_generic(
        _, error: Exception
    ) -> JSONResponse:  # pragma: no cover
        logger.exception("Unhandled exception: %s", error)
        return error_response(
            code="SERVER_ERROR",
            message="Internal server error",
            status_code=500,
        )
