"""Application configuration for KnowFlow."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    """Runtime settings for the KnowFlow application."""

    app_name: str = "KnowFlow"
    debug: bool = False


def get_settings() -> Settings:
    """Load settings from environment variables with safe defaults."""
    return Settings(
        app_name=os.getenv("KNOWFLOW_APP_NAME", "KnowFlow"),
        debug=os.getenv("KNOWFLOW_DEBUG", "").lower() in {"1", "true", "yes"},
    )
