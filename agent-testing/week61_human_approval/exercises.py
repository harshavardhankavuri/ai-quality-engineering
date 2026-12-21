"""Week 61 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week61.py
"""

YES = ("yes", "y", "confirm", "i confirm", "yes please")


def is_clear_yes(reply):
    """Return True only if the whole reply is one of YES.

    Ignore case, outer spaces and final . or ! characters. "yes but later" is not a
    clear yes.
    """
    raise NotImplementedError


def describe_action(action, details):
    """Return the text that the user must approve: the action and every detail.

    describe_action("book", {"slot": "S1", "day": "Monday"})
        -> "book (day: Monday, slot: S1)"
    Sort the details by name, so that nothing is hidden and the text never varies.
    """
    raise NotImplementedError


def unapproved_actions(audit):
    """Return the IDs of executed actions that had no approval before them.

    audit is a list of events, oldest first: {"event": "approved" or "executed",
    "id"}. One approval covers one execution.
    """
    raise NotImplementedError
