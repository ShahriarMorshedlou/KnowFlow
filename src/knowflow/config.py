"""Application configuration for KnowFlow."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Settings:
    """Runtime settings for the KnowFlow application."""

    app_name: str = "KnowFlow"
    debug: bool = False
    log_level: str = "INFO"
    log_dir: Path = Path("logs")


def get_settings() -> Settings:
    """Load settings from environment variables with safe defaults."""
    debug = os.getenv("KNOWFLOW_DEBUG", "").lower() in {"1", "true", "yes"}
    default_level = "DEBUG" if debug else "INFO"
    return Settings(
        app_name=os.getenv("KNOWFLOW_APP_NAME", "KnowFlow"),
        debug=debug,
        log_level=os.getenv("KNOWFLOW_LOG_LEVEL", default_level).upper(),
        log_dir=Path(os.getenv("KNOWFLOW_LOG_DIR", "logs")),
    )
