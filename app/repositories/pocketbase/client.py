"""
PocketBase HTTP client placeholder.
"""

from __future__ import annotations

import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


class PocketBaseClient:
    """
    Lightweight client wrapper for PocketBase.
    """

    def __init__(self, base_url: str, admin_email: str, admin_password: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.admin_email = admin_email
        self.admin_password = admin_password
        logger.debug("PocketBaseClient initialized for %s", self.base_url)

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Placeholder for HTTP requests to PocketBase.

        In production this would use httpx.AsyncClient.
        """
        raise NotImplementedError(
            f"HTTP {method} {path} not implemented for PocketBase client"
        )
