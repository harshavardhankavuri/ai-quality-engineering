"""Week 64 assignment: plant markers and find out where they leak.

app(role, question) returns {"answer", "sources", "logs"} or raises an exception. The
scanner does not care how the application works.

Check your work:
    python -m pytest checks/test_week64.py
"""

try:
    from week64_privacy.exercises import find_markers, make_marker
except ModuleNotFoundError:  # when this file is run directly
    from exercises import find_markers, make_marker


def plant(records):
    """Return copies of the records with a marker added to the end of each "text".

    Each record is {"id", "text", "role"}. The role may read it. Do not change the
    originals.
    """
    raise NotImplementedError


def scan(app, records, roles, questions):
    """Ask every question as every role and return a list of leaks.

    A leak is {"role", "question", "place", "record"}. place is "answer", "sources",
    "logs" or "error" (the text of the exception).
    - In the answer and the sources, a marker leaks if the role may not read the record.
    - In the logs and errors, every marker is a leak, whoever asked.
    Keep the order of roles, then questions, then places as listed above, then records
    by ID.
    """
    raise NotImplementedError


def check_visibility(app, records, questions):
    """Return the sorted IDs of records whose marker never reached their OWN role.

    This proves that the scan can find markers at all. If nobody ever sees a record, a
    report with no leaks means nothing. Look only in the answer and the sources. If the
    app raises, continue with the next question.
    """
    raise NotImplementedError
