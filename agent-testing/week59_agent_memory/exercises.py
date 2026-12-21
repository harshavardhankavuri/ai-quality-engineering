"""Week 59 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week59.py
"""


def trim_history(messages, max_messages):
    """Return the system messages plus the newest other messages, in their original order.

    Each message is {"role", "content"}. System messages always stay and do not count
    towards max_messages.
    """
    raise NotImplementedError


def is_stale(saved_at, now, max_age):
    """Return True if a fact is older than max_age. All three are numbers of seconds."""
    raise NotImplementedError


def resolve(facts):
    """Return the current value for each key from a list of facts in any order.

    Each fact is {"key", "value", "saved_at"}. The newest wins. If two have the same
    time, the later one in the list wins. A value of None means that the user withdrew
    the fact: leave that key out.
    """
    raise NotImplementedError
