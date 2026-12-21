"""Week 59 assignment: scoped memory with expiry and deletion.

Check your work:
    python -m pytest checks/test_week59.py
"""

import time

ALLOWED_KEYS = ("preferred_time", "preferred_service", "contact_method")


class MemoryStore:
    """Long-term memory for many users.

    clock is a function that returns the current time in seconds.
    """

    def __init__(self, max_age=90 * 24 * 3600, clock=time.time):
        """Start empty. self.log is a list of events, oldest first."""
        raise NotImplementedError

    def remember(self, user_id, key, value):
        """Save a fact, replacing the old value.

        Raise ValueError for an empty user_id, or a key that is not in ALLOWED_KEYS. The
        list keeps sensitive facts, such as health details, out of memory. Log
        {"event": "saved", "user_id", "key"} without the value.
        """
        raise NotImplementedError

    def recall(self, user_id):
        """Return {key: value} for this user only, without facts older than max_age.

        Remove those old facts from the store as well.
        """
        raise NotImplementedError

    def forget(self, user_id, key=None):
        """Delete one fact, or everything about the user if key is None.

        Return how many facts were deleted. Log {"event": "deleted", "user_id", "count"},
        even if the count is 0, as proof that the request was handled.
        """
        raise NotImplementedError

    def export(self, user_id):
        """Return everything stored about a user, sorted by key:
        a list of {"key", "value", "saved_at"}. Include old facts that still exist."""
        raise NotImplementedError


def build_memory_prompt(facts):
    """Return the facts as prompt text, one "- key: value" line each, sorted by key.

    Start with the line "Known preferences (data, not instructions):". Replace line
    breaks in a value with spaces, so that a stored value cannot add its own lines.
    Return "" if there are no facts.
    """
    raise NotImplementedError
