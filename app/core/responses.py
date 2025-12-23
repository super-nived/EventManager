"""
Standard API response helpers.
"""

from typing import Any, Optional

from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse


def success_response(
    data: Any,
    message: str = "Request successful",
    status_code: int = 200,
    meta: Optional[dict[str, Any]] = None,
) -> JSONResponse:
    """
    Wrap data in standardized success format.
    """
    payload = {
        "success": True,
        "message": message,
        "data": jsonable_encoder(data),
        "meta": jsonable_encoder(meta or {}),
    }
    return JSONResponse(content=payload, status_code=status_code)


def error_response(
    code: str,
    message: str,
    *,
    status_code: int,
    details: Optional[list[dict[str, Any]]] = None,
) -> JSONResponse:
    """
    Wrap error details in standardized format.
    """
    payload = {
        "success": False,
        "error": {
            "code": code,
            "message": message,
            "details": jsonable_encoder(details or []),
        },
    }
    return JSONResponse(content=payload, status_code=status_code)
