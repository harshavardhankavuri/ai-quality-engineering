"""Week 58 assignment: book exactly once, even when the service is unreliable.

Check your work:
    python -m pytest checks/test_week58.py
"""

try:
    from week58_failure_recovery.exercises import idempotency_key, is_looping, retry
except ModuleNotFoundError:  # when this file is run directly
    from exercises import idempotency_key, is_looping, retry


def book_once(service, session_id, slot, attempts=3, sleep=lambda seconds: None):
    """Book a slot and return {"status", "booking"}.

    Use one idempotency key for every attempt.
    "booked"    the service returned the booking
    "recovered" every attempt timed out, but service.find(key) shows that it was saved
    "unknown"   every attempt timed out, and find() returns nothing or also times out.
                The booking is None: never claim success or failure.
    "rejected"  the service raised ValueError. The booking is None. Do not retry.
    """
    raise NotImplementedError


class GuardedRunner:
    """Runs tool calls with limits on the total and on repeated calls."""

    def __init__(self, tools, max_calls=10, repeat_limit=3):
        self.tools = tools
        self.max_calls = max_calls
        self.repeat_limit = repeat_limit
        self.calls = []

    def run(self, name, arguments):
        """Run a tool and return {"status", "result"}.

        "stopped: call limit" if max_calls have already been made.
        "stopped: loop" if this call would be the repeat_limit-th identical one in a row.
        Neither of these runs the tool or counts as a call. Their result is None.
        "empty" if the tool returned None or an empty list, so that the agent changes its
        request instead of inventing a result. Otherwise "ok".
        """
        raise NotImplementedError
