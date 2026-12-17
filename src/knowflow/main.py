"""Command-line entry point for KnowFlow."""

from __future__ import annotations

from knowflow.config import get_settings
from knowflow.logging_config import configure_logging, get_logger

logger = get_logger(__name__)


def main() -> int:
    """Run the KnowFlow application."""
    settings = get_settings()
    configure_logging(settings)
    logger.info("%s is ready.", settings.app_name)
    return 0
