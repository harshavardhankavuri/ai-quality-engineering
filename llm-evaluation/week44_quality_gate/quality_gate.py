"""Week 44 assignment: an evaluation quality gate.

Run it from the llm-evaluation folder:
    python week44_quality_gate/quality_gate.py week44_quality_gate/data/results.json

Each result in the file has:
    "id", "severity" ("critical", "major" or "minor"), "passed" (bool),
    "graded_by" ("deterministic", "judge" or "human"), "valid_format" (bool),
    "latency_ms" and "cost" (numbers)

Check your work:
    python -m pytest checks/test_week44.py
"""

import argparse
import json
import sys
from pathlib import Path

try:
    from week44_quality_gate.exercises import percentile, wilson_interval
except ModuleNotFoundError:  # when this file is run directly
    from exercises import percentile, wilson_interval

LIMITS = {"min_cases": 5, "pass_rate": 0.8, "format_rate": 0.95, "p95_latency_ms": 3000, "total_cost": 1.0}
GRADERS = ("deterministic", "judge", "human")


def measure(results):
    """Return the facts as a dictionary. results has at least one item.

    Keys: "cases", "pass_rate", "pass_rate_range" (the Wilson interval), "format_rate",
    "p95_latency_ms", "total_cost", "critical_failures" (a list of IDs) and "by_grader":
    {grader: {"cases", "passed"}} for each grader in GRADERS.
    """
    raise NotImplementedError


def decide(facts, limits):
    """Return a list of reasons to block release. An empty list means it may go ahead.

    Block for: any critical failure (name every ID), too few cases, and each of
    pass_rate, format_rate, p95_latency_ms and total_cost that is beyond its limit
    (name it). A value equal to its limit is acceptable.
    """
    raise NotImplementedError


def render(facts, reasons):
    """Return a readable report.

    It shows the decision ("RELEASE" or "BLOCK") and every reason, and has three
    separate sections called "Measured", "Judge estimates" and "Human-reviewed",
    each with its own passed and total counts.
    """
    raise NotImplementedError


def main(argv=None):
    """Read the results file, print the report and return 0 (release) or 1 (block).

    A missing, corrupt or empty file also returns 1, with a message on stderr.
    """
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
