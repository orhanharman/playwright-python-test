"""
Logger utility for consistent logging across the framework.
Supports both console and file logging with configurable levels.
"""

import logging
import sys
from pathlib import Path

# Try to import config, fallback to defaults
try:
    import playwright_config as config
except ImportError:
    class Config:
        LOG_LEVEL = "INFO"
        LOG_FILE = Path(__file__).parent.parent / "logs" / "test_execution.log"
    config = Config()


class Logger:
    """Centralized logger configuration."""

    _loggers = {}

    def __init__(self, name: str):
        self.name = name

    def get_logger(self) -> logging.Logger:
        """Get or create a logger with consistent formatting."""
        if self.name in self._loggers:
            return self._loggers[self.name]

        logger = logging.getLogger(self.name)
        logger.setLevel(config.LOG_LEVEL)

        # Prevent duplicate handlers
        if logger.hasHandlers():
            return logger

        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(config.LOG_LEVEL)

        # File handler
        log_file = config.LOG_FILE
        log_file.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(config.LOG_LEVEL)

        # Formatter
        formatter = logging.Formatter(
            "[%(asctime)s] [%(name)s] [%(levelname)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        # Add handlers
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

        self._loggers[self.name] = logger
        return logger
