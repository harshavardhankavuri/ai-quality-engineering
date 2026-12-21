"""Week 12 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week12.py
"""

SECRET_WORDS = ("token", "password", "secret", "authorization")


class MissingSettingError(Exception):
    """Raised when a required setting is absent."""


def require_setting(settings, name):
    """Return settings[name].

    If it is missing or empty, raise MissingSettingError. The message must name
    the setting. Do not chain or leak any other setting's value.
    """
    raise NotImplementedError


def redact(data):
    """Return a copy of a dictionary with secret values replaced by "***".

    A key is secret if it contains any of SECRET_WORDS, ignoring case. Redact
    nested dictionaries too. Do not change the original.
    """
    raise NotImplementedError


def log_result(logger, test_id, status, duration_ms, slow_ms=1000):
    """Log one message that includes the test ID.

    ERROR for "FAIL", WARNING for any other result slower than slow_ms, and
    INFO for everything else.
    """
    raise NotImplementedError
