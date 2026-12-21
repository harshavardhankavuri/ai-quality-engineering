"""Phase 1 mini-project: test-result analyser.

Run it from the python-foundations folder:
    python week09_files_json/analyser.py week09_files_json/data/valid_run.json

Check your work:
    python -m pytest checks/test_week09_analyser.py

The command-line arguments are set up for you. Everything else is yours.
Read the specification in this folder's README.md first.
"""

import argparse
import sys
from pathlib import Path

REQUIRED_FIELDS = ("id", "name", "status", "duration_ms")
VALID_STATUSES = ("PASS", "FAIL", "SKIP")


def load_results(path):
    """Read a JSON file and return its list of records.

    A missing file raises FileNotFoundError. Corrupt JSON, or JSON that is not
    a list, raises ValueError with the file name in the message.
    """
    raise NotImplementedError


def validate_results(records):
    """Return a list of problems, as strings. An empty list means all are valid.

    Each problem names the record's position (counting from 1) and the field.
    """
    raise NotImplementedError


def summarise(records):
    """Return total, passed, failed, skipped, pass_rate and failures.

    pass_rate is passed / total as a percentage, rounded to 1 decimal place, or
    0.0 with no records. failures is a list of the failed test IDs.
    """
    raise NotImplementedError


def render_text_report(summary):
    """Return a readable report that includes the totals and every failed ID."""
    raise NotImplementedError


def write_reports(summary, output_dir):
    """Write summary.json and summary.txt, creating output_dir if needed."""
    raise NotImplementedError


def main(argv=None):
    """Run the analyser and return an exit code: 0 for success, 1 for bad input."""
    parser = argparse.ArgumentParser(description="Analyse a JSON file of test results.")
    parser.add_argument("input", type=Path, help="JSON file of test results")
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    args = parser.parse_args(argv)

    # TODO: load, validate, summarise and write the reports, then print the text.
    # For bad input, print a clear message to sys.stderr, write no reports, return 1.
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
