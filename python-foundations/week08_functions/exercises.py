"""Week 8 exercises.

Two functions already have code, but it is WRONG. Find out why before fixing it.
Replace `raise NotImplementedError` in the others.

Check your work:
    python -m pytest checks/test_week08.py
"""


def add_tag(tag, tags=[]):
    """Return a list containing the existing tags plus the new one.

    The caller's list must not change, and calls must not affect each other.
    BUG: call add_tag("smoke") and then add_tag("api") to see the problem.
    """
    tags.append(tag)
    return tags


def mark_reviewed(record):
    """Return a copy of the record with "reviewed" set to True.

    BUG: this should be a pure function, but it changes the caller's data.
    """
    record["reviewed"] = True
    return record


def build_url(host, path, *, secure=True):
    """Return a URL with exactly one slash between the host and the path.

    build_url("example.test", "/users") -> "https://example.test/users"
    build_url("example.test/", "users", secure=False) -> "http://example.test/users"
    """
    raise NotImplementedError


def average_duration(*durations):
    """Return the mean of any number of durations, or 0.0 when there are none.

    average_duration(100, 200) -> 150.0
    """
    raise NotImplementedError
