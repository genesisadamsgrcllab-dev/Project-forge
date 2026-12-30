"""Rotating local logs with best-effort secret redaction."""

import logging
import re
from logging.handlers import RotatingFileHandler

from forge.core.config import Settings

_SECRET = re.compile(r"(?i)\b(password|token|secret|api[_-]?key)(\s*[=:]\s*)(\S+)")


class RedactingFormatter(logging.Formatter):
    """Mask values that look like credentials, including inside tracebacks."""

    def format(self, record: logging.LogRecord) -> str:
        return _SECRET.sub(r"\1\2[redacted]", super().format(record))


def configure_logging(settings: Settings) -> logging.Handler:
    directory = settings.home / "logs"
    directory.mkdir(parents=True, exist_ok=True)
    handler = RotatingFileHandler(
        directory / "forge.log", maxBytes=1_000_000, backupCount=3, encoding="utf-8"
    )
    handler.setFormatter(RedactingFormatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
    logger = logging.getLogger("forge")
    logger.addHandler(handler)
    logger.setLevel(settings.log_level)
    return handler
