from pathlib import Path

import pytest

from checks.documents import find_gaps

WEEK = Path(__file__).resolve().parent.parent / "week77_interview_prep"


@pytest.mark.parametrize("name", ["question_bank.md", "mock_interviews.md"])
def test_document_is_complete(name):
    assert find_gaps(WEEK / name) == []
