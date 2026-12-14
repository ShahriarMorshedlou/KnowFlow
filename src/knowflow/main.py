"""Command-line entry point for KnowFlow."""

from __future__ import annotations

from knowflow.config import get_settings


def main() -> int:
    """Run the KnowFlow application."""
    settings = get_settings()
    print(f"{settings.app_name} is ready.")
    return 0
