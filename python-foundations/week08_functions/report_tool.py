"""Week 8 assignment: earlier exercises refactored into an importable module.

Run it from the python-foundations folder:
    python week08_functions/report_tool.py

Check your work:
    python -m pytest checks/test_week08.py

The comments describe what each function must do. Replace them with your own
docstrings and add type hints: both are part of this week's definition of done.
"""

SAMPLE_LINES = [
    "TC-001,Login with valid user,PASS,420",
    "TC-002,Search returns results,FAIL,1850",
    "TC-003,Checkout as guest,SKIP,0",
]


def parse_line(line):
    # "TC-001,Login,PASS,420" ->
    #     {"id": "TC-001", "name": "Login", "status": "PASS", "duration_ms": 420}
    # Trim spaces around each part. duration_ms is an int.
    # A line without exactly 4 parts raises ValueError.
    raise NotImplementedError


def validate_record(record):
    # Return a list of problems, as strings. An empty list means the record is valid.
    # - "id" must not be empty; the problem text mentions "id"
    # - "status" must be PASS, FAIL or SKIP; the problem text mentions "status"
    # - "duration_ms" must not be negative; the problem text mentions "duration_ms"
    # Report every problem, not just the first.
    raise NotImplementedError


def calculate_summary(records):
    # Return {"total", "passed", "failed", "skipped", "pass_rate"}.
    # pass_rate is passed / total as a percentage, rounded to 1 decimal place.
    # With no records it is 0.0.
    raise NotImplementedError


def render_report(summary, title="Test run"):
    # Return (do not print) a multi-line report containing the title and
    # every value in the summary.
    raise NotImplementedError


def main():
    # Parse SAMPLE_LINES, validate the records, calculate the summary and
    # print the report.
    raise NotImplementedError


if __name__ == "__main__":
    main()
