"""
Route-specific dependencies for API v1.
"""

from typing import Optional

from fastapi import Depends, Header

from app.core.security import verify_access_token


def get_bearer_token(authorization: Optional[str] = Header(default=None)) -> Optional[str]:
    """
    Extract bearer token from Authorization header.
    """
    if authorization and authorization.lower().startswith("bearer "):
        return authorization.split(" ", maxsplit=1)[1]
    return None


def require_current_user(token: Optional[str] = Depends(get_bearer_token)) -> str:
    """
    Validate and return current user subject.
    """
    if not token:
        from app.core.exceptions import UnauthorizedError

        raise UnauthorizedError(message="Authorization header missing")
    return verify_access_token(token)
