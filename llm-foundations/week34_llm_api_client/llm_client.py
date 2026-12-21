"""Week 34 assignment: a bounded, testable LLM client.

Simplified wire format:
    POST /generate  {"model": ..., "prompt": ..., "max_tokens": ...}
    200             {"text": ..., "usage": {"input_tokens": ..., "output_tokens": ...}}
    error           {"error": "message"}

Check your work:
    python -m pytest checks/test_week34.py
"""

import time
from dataclasses import dataclass

import httpx

try:
    from week34_llm_api_client.exercises import retry_delay
except ModuleNotFoundError:  # when this file is run directly
    from exercises import retry_delay

RETRYABLE = (429, 500, 502, 503, 504)


class LLMError(Exception):
    """A failed call. .kind is "auth", "rate_limit", "server", "timeout",
    "connection", "request" or "bad_response"."""

    def __init__(self, kind, message):
        super().__init__(f"{kind}: {message}")
        self.kind = kind


@dataclass(frozen=True)
class LLMResult:
    """A successful call."""

    text: str
    input_tokens: int
    output_tokens: int
    attempts: int


class LLMClient:
    """Calls a model with a timeout and bounded retries."""

    def __init__(self, base_url, api_key, model, timeout_s=30.0, max_attempts=3,
                 transport=None, sleep=time.sleep):
        self._http = httpx.Client(base_url=base_url, timeout=timeout_s, transport=transport,
                                  headers={"Authorization": f"Bearer {api_key}"})
        self.model = model
        self.max_attempts = max_attempts
        self._sleep = sleep

    def generate(self, prompt, max_tokens=256):
        """Return an LLMResult or raise LLMError.

        Retry timeouts, connection errors and RETRYABLE statuses, waiting
        self._sleep(retry_delay(...)) between tries. Respect a Retry-After header.
        Make at most max_attempts calls, and do not sleep after the last one.

        kind: 401 or 403 is "auth", 429 "rate_limit", 5xx "server", any other 4xx
        "request". A 200 whose body does not match the format is "bad_response"
        and is not retried.
        """
        raise NotImplementedError
