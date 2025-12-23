"""
Custom exception hierarchy for the application.
"""

from typing import Any, Optional


class ApplicationError(Exception):
    """
    Base application error with optional metadata.
    """

    def __init__(
        self,
        message: str,
        *,
        code: str = "APPLICATION_ERROR",
        details: Optional[dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.details = details or {}


class NotFoundError(ApplicationError):
    """
    Raised when a resource is not found.
    """

    def __init__(self, resource: str, identifier: str) -> None:
        super().__init__(
            f"{resource} not found",
            code="NOT_FOUND",
            details={"resource": resource, "identifier": identifier},
        )


class ValidationError(ApplicationError):
    """
    Raised when validation fails.
    """

    def __init__(self, message: str, field: Optional[str] = None) -> None:
        super().__init__(
            message,
            code="VALIDATION_ERROR",
            details={"field": field} if field else {},
        )


class UnauthorizedError(ApplicationError):
    """
    Raised when authentication fails.
    """

    def __init__(self, message: str = "Unauthorized") -> None:
        super().__init__(message, code="UNAUTHORIZED")


class ForbiddenError(ApplicationError):
    """
    Raised when user lacks permission.
    """

    def __init__(self, message: str = "Forbidden") -> None:
        super().__init__(message, code="FORBIDDEN")


class ConflictError(ApplicationError):
    """
    Raised when resource state conflicts.
    """

    def __init__(self, message: str) -> None:
        super().__init__(message, code="CONFLICT")


class PocketBaseError(ApplicationError):
    """
    Raised for PocketBase communication failures.
    """

    def __init__(self, message: str, operation: str) -> None:
        super().__init__(
            message,
            code="POCKETBASE_ERROR",
            details={"operation": operation},
        )
