"""Centralized logging configuration for KnowFlow.

Call :func:`configure_logging` once from the application entry point. Other
modules should only obtain loggers with :func:`get_logger`; they must never
configure handlers or the root logger themselves.

Never log secrets, API keys, tokens, passwords, or other sensitive data.
"""

from __future__ import annotations

import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

from knowflow.config import Settings, get_settings

LOG_FORMAT = (
    "%(asctime)s | %(levelname)-8s | %(name)s | "
    "%(filename)s:%(lineno)d | %(message)s"
)
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

LOG_FILE_NAME = "knowflow.log"
MAX_LOG_BYTES = 5 * 1024 * 1024  # 5 MB
BACKUP_COUNT = 3  # keep knowflow.log.1 ... knowflow.log.3

_configured = False


def _resolve_level(level_name: str) -> int:
    """Convert a level name to a logging level, defaulting to INFO."""
    level = logging.getLevelName(level_name.upper())
    return level if isinstance(level, int) else logging.INFO


def configure_logging(
    settings: Settings | None = None,
    *,
    force: bool = False,
) -> None:
    """Configure the root logger for the whole application.

    Safe to call more than once: subsequent calls are no-ops unless ``force``
    is true. Handlers write to both the console (stderr) and a rotating log
    file in the configured log directory.
    """
    global _configured
    if _configured and not force:
        return

    if settings is None:
        settings = get_settings()

    root_logger = logging.getLogger()

    if force:
        for handler in list(root_logger.handlers):
            if getattr(handler, "_knowflow_handler", False):
                root_logger.removeHandler(handler)
                handler.close()

    level = _resolve_level(settings.log_level)
    formatter = logging.Formatter(fmt=LOG_FORMAT, datefmt=DATE_FORMAT)

    console_handler = logging.StreamHandler(sys.stderr)
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    console_handler._knowflow_handler = True  # type: ignore[attr-defined]

    log_dir: Path = Path(settings.log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)
    file_handler = RotatingFileHandler(
        log_dir / LOG_FILE_NAME,
        maxBytes=MAX_LOG_BYTES,
        backupCount=BACKUP_COUNT,
        encoding="utf-8",
    )
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)
    file_handler._knowflow_handler = True  # type: ignore[attr-defined]

    root_logger.setLevel(level)
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)

    _configured = True


def get_logger(name: str | None = None) -> logging.Logger:
    """Return a logger for a module without configuring logging.

    Typical usage: ``logger = get_logger(__name__)``.
    """
    return logging.getLogger(name)
