"""Smoke tests for the KnowFlow application skeleton."""

from __future__ import annotations

import unittest

from knowflow.config import Settings
from knowflow.main import main


class SmokeTest(unittest.TestCase):
    def test_settings_defaults(self) -> None:
        settings = Settings()
        self.assertEqual(settings.app_name, "KnowFlow")
        self.assertFalse(settings.debug)

    def test_main_returns_zero(self) -> None:
        self.assertEqual(main(), 0)
