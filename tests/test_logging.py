"""Tests for the centralized logging configuration."""

from __future__ import annotations

import logging
import tempfile
import unittest
from pathlib import Path

from knowflow import logging_config
from knowflow.config import Settings
from knowflow.logging_config import configure_logging, get_logger


class LoggingConfigTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.log_dir = Path(self._tmpdir.name)
        configure_logging(
            Settings(log_level="DEBUG", log_dir=self.log_dir),
            force=True,
        )
        self.logger = get_logger("knowflow.test")

    def tearDown(self) -> None:
        root = logging.getLogger()
        for handler in list(root.handlers):
            if getattr(handler, "_knowflow_handler", False):
                root.removeHandler(handler)
                handler.close()
        logging_config._configured = False
        self._tmpdir.cleanup()

    def test_configures_console_and_file_handlers(self) -> None:
        root = logging.getLogger()
        handlers = [
            h for h in root.handlers if getattr(h, "_knowflow_handler", False)
        ]
        self.assertEqual(len(handlers), 2)
        self.assertEqual(root.level, logging.DEBUG)

    def test_configure_logging_is_idempotent(self) -> None:
        root = logging.getLogger()
        count_before = len(root.handlers)
        configure_logging(Settings(log_level="INFO", log_dir=self.log_dir))
        self.assertEqual(len(root.handlers), count_before)

    def test_writes_messages_to_log_file(self) -> None:
        self.logger.info("info message")
        self.logger.warning("warning message")
        self.logger.error("error message")
        self.logger.debug("debug message")

        for handler in logging.getLogger().handlers:
            handler.flush()

        log_file = self.log_dir / "knowflow.log"
        self.assertTrue(log_file.exists())
        content = log_file.read_text(encoding="utf-8")
        self.assertIn("INFO", content)
        self.assertIn("info message", content)
        self.assertIn("WARNING", content)
        self.assertIn("warning message", content)
        self.assertIn("ERROR", content)
        self.assertIn("error message", content)
        self.assertIn("DEBUG", content)
        self.assertIn("debug message", content)

    def test_respects_log_level(self) -> None:
        configure_logging(
            Settings(log_level="WARNING", log_dir=self.log_dir),
            force=True,
        )
        self.logger.info("hidden info")
        self.logger.warning("visible warning")

        for handler in logging.getLogger().handlers:
            handler.flush()

        content = (self.log_dir / "knowflow.log").read_text(encoding="utf-8")
        self.assertNotIn("hidden info", content)
        self.assertIn("visible warning", content)


if __name__ == "__main__":
    unittest.main()
