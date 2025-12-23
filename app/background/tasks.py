"""
Background task definitions.
"""

import logging

logger = logging.getLogger(__name__)


async def recalculate_all_statuses() -> None:
    """
    Placeholder for nightly status recalculation.
    """
    logger.info("Recalculating event statuses (stub)")


async def sync_erp_data() -> None:
    """
    Placeholder for ERP sync.
    """
    logger.info("Syncing ERP data (stub)")


async def generate_report() -> None:
    """
    Placeholder for report generation.
    """
    logger.info("Generating report (stub)")
