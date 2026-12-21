"""Week 56 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week56.py
"""


def next_state(transitions, state, event):
    """Return the state that follows an event. transitions maps (state, event) to a state.

    An event that is not allowed raises ValueError that names the state and the event.
    """
    raise NotImplementedError


def find_unreachable(transitions, start):
    """Return the sorted states that can never be reached from the start state.

    Consider every state in the table, whether it appears as a source or a target.
    """
    raise NotImplementedError


def missing_details(details, required):
    """Return the required names that are absent, None or blank text, in order."""
    raise NotImplementedError
