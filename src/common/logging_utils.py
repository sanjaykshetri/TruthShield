"""Utilities for configuring application logging."""

import logging
import os

LOG_FORMAT = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"


def configure_logging(level: str | None = None) -> None:
    """Configure root logging once using a shared format.

    Parameters
    ----------
    level:
        Optional log level override (for example, "INFO" or "DEBUG").
    """
    resolved_level = (level or os.getenv("TRUSTSHIELD_LOG_LEVEL", "INFO")).upper()

    root_logger = logging.getLogger()
    if root_logger.handlers:
        root_logger.setLevel(resolved_level)
        return

    logging.basicConfig(level=resolved_level, format=LOG_FORMAT)


def get_logger(name: str) -> logging.Logger:
    """Return a named logger for module-level usage."""
    return logging.getLogger(name)
