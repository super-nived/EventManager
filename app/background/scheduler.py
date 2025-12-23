"""
Job scheduling configuration.
"""

import logging

logger = logging.getLogger(__name__)


async def schedule_jobs() -> None:
    """
    Configure scheduled jobs.
    """
    logger.info("Scheduling background jobs (stub)")
