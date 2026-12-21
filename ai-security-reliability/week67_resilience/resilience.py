"""Week 67 assignment: a circuit breaker and graceful degradation.

Check your work:
    python -m pytest checks/test_week67.py
"""

import time

FALLBACK = "The assistant is temporarily unavailable. Please try again later or contact support."


class CircuitOpen(Exception):
    """Raised instead of calling a service that keeps failing."""


class CircuitBreaker:
    """Stops calling a service after repeated failures.

    closed:    calls go through. After `threshold` failures in a row, it opens.
    open:      calls raise CircuitOpen at once. After `cooldown` seconds, the next call is
               let through as a trial.
    half-open: a successful trial closes the breaker. A failed one opens it again and
               starts a new cooldown.
    """

    def __init__(self, threshold=3, cooldown=30, clock=time.monotonic):
        """Start closed, with no failures."""
        raise NotImplementedError

    @property
    def state(self):
        """Return "closed", "open" or "half-open"."""
        raise NotImplementedError

    def call(self, function):
        """Call function() and return its result, or raise CircuitOpen without calling it.

        Any exception from the function counts as a failure, and goes to the caller. A
        success resets the count.
        """
        raise NotImplementedError


def answer_with_fallback(question, retrieve, generate, breaker, log, attempts=2):
    """Answer a question and always return something safe: {"answer", "mode", "sources"}.

    1. retrieve(question) returns a list of {"id", "text"}. If it raises, the mode is
       "unavailable". Never ask the model without evidence.
    2. With no chunks, the mode is "no_evidence".
    3. Call generate(question, chunks) through the breaker, up to `attempts` times in total.
       Retry only TimeoutError. Success: the mode is "normal".
    4. If generation fails, or the circuit is open, the mode is "search_only": the answer
       is "I cannot write an answer right now. These passages may help:" followed by the
       text of each chunk on its own line.
    The answer is FALLBACK for "unavailable", and "I don't know." for "no_evidence".
    sources has the chunk IDs for "normal" and "search_only", otherwise [].

    For every exception, including CircuitOpen, call log(stage, name): the stage is
    "retrieval" or "generation", and the name is the exception type.
    """
    raise NotImplementedError
