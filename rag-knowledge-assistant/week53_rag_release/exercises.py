"""Week 53 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week53.py
"""


def corpus_version(documents):
    """Return a 12-character fingerprint of {source: text}.

    It must not depend on the order, and must change if any text or name changes, or
    if a document is added or removed.
    """
    raise NotImplementedError


def needs_evaluation(previous, current):
    """Return the sorted names of the settings that changed or are new.

    Both are dictionaries, such as {"corpus": "ab12", "prompt": 3}. A setting that
    was removed also counts as a change.
    """
    raise NotImplementedError


def slowest_stage(timings):
    """Return (stage, share of the total time rounded to 2 decimals) for the slowest stage.

    timings is a list of requests, each a dictionary of {stage: milliseconds}.
    """
    raise NotImplementedError
