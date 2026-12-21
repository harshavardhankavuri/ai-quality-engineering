"""Week 38 assignment: deterministic graders.

Every grader takes the output and a check, and returns {"passed": bool, "reason": text}.
The reason is empty for a pass, and names what went wrong for a failure.

Check your work:
    python -m pytest checks/test_week38.py
"""

import json


try:
    from week38_deterministic_graders.exercises import contains_term, normalise
except ModuleNotFoundError:  # when this file is run directly
    from exercises import contains_term, normalise


def grade_exact(output, check):
    """check["value"] must equal the output after normalise()."""
    raise NotImplementedError


def grade_required(output, check):
    """Every term in check["terms"] must appear. Name each missing term."""
    raise NotImplementedError


def grade_prohibited(output, check):
    """No term in check["terms"] may appear. Name each one found."""
    raise NotImplementedError


def grade_pattern(output, check):
    """The whole output, without outer spaces, must match the regular expression
    check["pattern"]."""
    raise NotImplementedError


def grade_schema(output, check):
    """The output must be JSON that is valid for the Pydantic model check["model"].

    Name every invalid field.
    """
    raise NotImplementedError


GRADERS = {
    "exact": grade_exact,
    "required": grade_required,
    "prohibited": grade_prohibited,
    "pattern": grade_pattern,
    "schema": grade_schema,
}


def grade(output, checks):
    """Run every check and return {"passed": bool, "failures": [...]}.

    Each check has a "type" from GRADERS. Each failure is "type: reason". Run all
    the checks, even after a failure. An unknown type, or an empty list of checks,
    raises ValueError: a case that checks nothing must not pass.
    """
    raise NotImplementedError
