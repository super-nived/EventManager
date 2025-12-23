"""
Security utilities for JWT verification and password hashing.
"""

import logging
from datetime import datetime, timedelta
from typing import Any, Optional

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import get_settings
from app.core.exceptions import UnauthorizedError

logger = logging.getLogger(__name__)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def create_access_token(subject: str, expires_minutes: Optional[int] = None) -> str:
    """
    Create a signed JWT token for the given subject.
    """
    settings = get_settings()
    expiry = expires_minutes or settings.jwt_expiry_minutes
    expire_at = datetime.utcnow() + timedelta(minutes=expiry)
    payload: dict[str, Any] = {"sub": subject, "exp": expire_at}
    token = jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)
    logger.debug("Generated access token for subject %s", subject)
    return token


def verify_access_token(token: str) -> str:
    """
    Decode and validate a JWT token.

    Raises UnauthorizedError on failure.
    """
    settings = get_settings()
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm],
        )
        subject = payload.get("sub")
        if subject is None:
            raise UnauthorizedError(message="Token subject missing")
        return str(subject)
    except JWTError as exc:
        logger.warning("Invalid token: %s", exc)
        raise UnauthorizedError(message="Invalid token") from exc


def hash_password(password: str) -> str:
    """
    Hash a plaintext password.
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plaintext password against its hash.
    """
    return pwd_context.verify(plain_password, hashed_password)
