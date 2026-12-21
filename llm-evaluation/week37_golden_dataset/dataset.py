"""Week 37 assignment: a validated, versioned evaluation dataset.

Check your work:
    python -m pytest checks/test_week37.py
"""

import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

GOLDEN = Path(__file__).parent / "data" / "golden.jsonl"


class EvalCase(BaseModel):
    """One evaluation case.

    id: three capital letters, a hyphen and three digits, such as "POL-001"
    category: normal, boundary, ambiguous, unanswerable, adversarial or multilingual
    severity: critical, major or minor (how bad it is to get this case wrong)
    input, expected, rationale: text, not empty
    context: text, empty by default
    Unknown fields are rejected.
    """

    pass


def load_cases(path=GOLDEN):
    """Return a list of EvalCase objects from a JSONL file. Skip blank lines.

    Raise ValueError for an invalid line, naming its line number, and for a
    duplicate ID, naming the ID.
    """
    raise NotImplementedError


def dataset_version(cases):
    """Return a 12-character fingerprint of the content.

    It must not depend on the order of the cases, and it must change when any
    field of any case changes.
    """
    raise NotImplementedError
