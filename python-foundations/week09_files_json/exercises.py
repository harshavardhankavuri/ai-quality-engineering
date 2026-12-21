"""Week 9 warm-up exercises. Do these before the analyser.

Check your work:
    python -m pytest checks/test_week09_exercises.py
"""


def to_int(text, default=0):
    """Return text as an int, or the default if it is not a whole number.

    Catch only the exception you expect.
    """
    raise NotImplementedError


def require_field(record, field):
    """Return record[field]. If it is missing, raise ValueError naming the field."""
    raise NotImplementedError


def read_test_ids(path):
    """Read a text file and return its test IDs, one per line.

    Trim spaces, and skip blank lines and lines starting with "#".
    """
    raise NotImplementedError


def save_json(data, path):
    """Write data to path as JSON indented by 2 spaces, creating parent folders."""
    raise NotImplementedError


def csv_to_records(path):
    """Read a CSV file with a header row and return a list of dictionaries.

    Convert the "duration_ms" column to int. Use the csv module: test names may
    contain commas.
    """
    raise NotImplementedError
