"""Week 12 assignment: structured logging and clear configuration errors.

Check your work:
    python -m pytest checks/test_week12.py
"""

import json
import logging


class ConfigError(Exception):
    """Raised when configuration is missing or invalid."""


class JsonFormatter(logging.Formatter):
    """Formats each log record as one line of JSON."""

    def format(self, record):
        """Return JSON with "level", "logger" and "message".

        If the record has a "context" attribute (from extra={"context": {...}}),
        include it. If it has exception information, add an "error" key that
        contains the exception type and message.
        """
        raise NotImplementedError


def configure_logging(stream, level=logging.INFO):
    """Return the "api_framework" logger, writing JSON lines to stream.

    Calling this twice must not produce duplicate log lines.
    """
    raise NotImplementedError


def load_config(path):
    """Read a JSON config file and return {"base_url": ..., "timeout_s": ...}.

    timeout_s defaults to 5. Raise ConfigError, with the file name in the
    message, when the file is missing, is not valid JSON, has no base_url, or
    has a timeout_s that is not a positive number. Chain the original exception
    where there is one.
    """
    raise NotImplementedError
