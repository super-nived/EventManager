"""
Logging configuration helpers.
"""

import logging
import sys

from app.core.config import get_settings


def setup_logging() -> None:
    """
    Configure root logging based on settings.
    """
    settings = get_settings()
    log_level = getattr(logging, settings.log_level.upper(), logging.INFO)
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )
