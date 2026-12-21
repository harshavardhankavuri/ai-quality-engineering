import re
from pathlib import Path

import pytest

from checks.documents import find_gaps

WEEK = Path(__file__).resolve().parent.parent / "week78_final_assessment"


@pytest.mark.parametrize("name", ["final_assessment.md", "portfolio_index.md", "plan_90_days.md"])
def test_document_is_complete(name):
    assert find_gaps(WEEK / name) == []


def test_scores_are_numbers():
    scores = (WEEK / "final_assessment.md").read_text(encoding="utf-8").split("## Scores")[1].split("## ")[0]
    values = re.findall(r"^\| [A-Z][^|]+\|\s*([^|]*?)\s*\|", scores, re.MULTILINE)[1:]
    assert len(values) == 6 and all(re.fullmatch(r"[1-5]", value) for value in values), values
