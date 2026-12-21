"""Week 34 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week34.py
"""


def read_api_key(environment, name="LLM_API_KEY"):
    """Return the key from a dictionary such as os.environ, without outer spaces.

    If it is missing or blank, raise RuntimeError that names the variable.
    """
    raise NotImplementedError


def retry_delay(attempt, retry_after=None, base=1.0, maximum=30.0):
    """Return the seconds to wait before the next try. attempt counts from 0.

    Use base * 2 ** attempt. If the server sent retry_after (text, in seconds),
    use that instead. Ignore it if it is not a number. Never exceed maximum or go
    below 0.
    """
    raise NotImplementedError


def join_stream(events):
    """Join the text of a streamed response.

    events is a list of dictionaries: {"type": "text", "text": ...} and finally
    {"type": "done"}. Ignore other types. If "done" never arrives, raise
    ConnectionError, because the answer may have been cut off.
    """
    raise NotImplementedError
