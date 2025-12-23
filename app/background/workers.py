"""
Background workers.
"""

import logging

logger = logging.getLogger(__name__)


async def start_workers() -> None:
    """
    Start long-running background workers.
    """
    logger.info("Starting background workers (stub)")
