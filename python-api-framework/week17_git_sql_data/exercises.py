"""Week 17 exercises: SQL from Python.

Each function receives an open sqlite3 connection to this database:

    cases(id TEXT, name TEXT, area TEXT)
    results(case_id TEXT, run INTEGER, status TEXT, duration_ms INTEGER)

Write the SQL. Pass every value as a ? parameter.

Check your work:
    python -m pytest checks/test_week17.py
"""


def cases_in_area(db, area):
    """Return the IDs of the cases in an area, sorted by ID."""
    raise NotImplementedError


def failures_in_run(db, run):
    """Return (case ID, case name) for each failure in a run, sorted by ID. Use JOIN."""
    raise NotImplementedError


def never_run(db):
    """Return the IDs of cases with no results at all, sorted. Use LEFT JOIN."""
    raise NotImplementedError


def average_duration_by_area(db):
    """Return {area: average duration_ms} for areas that have results. Use GROUP BY."""
    raise NotImplementedError
