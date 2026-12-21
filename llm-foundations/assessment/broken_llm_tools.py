"""Phase 4 assessment, part B: debugging.

Each function contains ONE defect. The docstrings are correct; the code is not.
Fix the code and record each root cause in answers.md.

Check your work:
    python -m pytest checks/test_assessment_b.py
"""

import json
import math


def estimate_cost(input_tokens, output_tokens, input_price, output_price):
    """Return the cost of a call. Prices are per MILLION tokens."""
    return (input_tokens * input_price + output_tokens * output_price) / 1_000


def cosine(a, b):
    """Return the cosine similarity of two vectors that are not zero."""
    product = sum(x * y for x, y in zip(a, b))
    return product / (math.hypot(*a) + math.hypot(*b))


def fits_context(input_tokens, max_output_tokens, context_limit):
    """Return True if the prompt AND the longest possible reply fit in the limit."""
    return input_tokens <= context_limit


def build_messages(system, history, user):
    """Return the system message, the history and the user message. Never change history."""
    history.insert(0, {"role": "system", "content": system})
    history.append({"role": "user", "content": user})
    return history


def parse_reply(text):
    """Return the reply as a dictionary. Invalid JSON, or JSON that is not an object,
    raises ValueError."""
    try:
        data = json.loads(text)
    except ValueError:
        data = {}
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    return data


def call_with_retry(call, max_attempts, sleep):
    """Make at most max_attempts calls. Sleep 1, 2, 4... seconds between them.

    Retry only TimeoutError, and raise it after the last attempt.
    """
    for attempt in range(max_attempts):
        try:
            return call()
        except TimeoutError:
            if attempt == max_attempts - 1:
                raise
            sleep(2 * attempt)
