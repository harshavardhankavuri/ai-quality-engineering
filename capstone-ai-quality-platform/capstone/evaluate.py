"""Offline evaluation of the capstone assistant, with a quality gate.

Run it from the capstone-ai-quality-platform folder:
    python -m capstone.evaluate --output-dir output

Check your work:
    python -m pytest checks/test_week73.py
"""

import argparse
import json
import sys
from pathlib import Path

DATASET = Path(__file__).parent / "data" / "golden.jsonl"
MINIMUM_PASS_RATE = 0.9


def grade(case, response):
    """Return a list of problems. An empty list means that the case passed.

    - the status is not case["expected_status"]
    - a text in case["must_contain"] is missing from the answer, ignoring case (name it)
    - the status is "answered", but there are no citations
    """
    raise NotImplementedError


def evaluate(ask, cases):
    """Run every case and return {"total", "passed", "pass_rate", "failures", "versions"}.

    ask(question, user) returns a response. If it raises, the case fails with the exception
    type as its problem. Each failure is {"id", "severity", "trace_id", "problems"}, where
    the trace_id is None after an exception. versions is the "versions" of the last
    response, or {}.
    """
    raise NotImplementedError


def gate(report, minimum=MINIMUM_PASS_RATE):
    """Return the reasons to block release. An empty list means that it may go ahead.

    Block for no cases, any critical failure (name the ID) and a pass rate below minimum.
    """
    raise NotImplementedError


def main(argv=None, ask=None):
    """Evaluate the assistant, write report.json with the gate's reasons under
    "blocked_by", print a summary and return 0 (release) or 1 (block)."""
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
