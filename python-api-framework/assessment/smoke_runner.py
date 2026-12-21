"""Phase 2 assessment, part C: build something new.

A smoke test calls a few endpoints and confirms that a service is basically
working. Do not let one broken endpoint stop the rest from being checked.

Check your work:
    python -m pytest checks/test_assessment_c.py
"""

import httpx
from pydantic import BaseModel, ConfigDict, Field


class SmokeCheck(BaseModel):
    """One endpoint to check.

    name: text, not empty
    path: text that starts with "/"
    expected_status: 100 to 599, 200 by default
    required_fields: a list of text, empty by default
    Unknown fields are rejected.
    """

    pass


def run_check(client, check):
    """GET the path with an httpx.Client and return {"name", "passed", "reason"}.

    It fails for a wrong status, a body that is not a JSON object when fields are
    required, a missing field, a timeout or a connection error. The reason is ""
    for a pass; otherwise it names the status, field or error type.
    """
    raise NotImplementedError


def run_all(client, checks):
    """Run every check and return {"results": [...], "exit_code": 0 or 1}.

    The exit code is 0 only if there was at least one check and all passed.
    """
    raise NotImplementedError
