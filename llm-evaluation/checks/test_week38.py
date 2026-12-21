import pytest
from pydantic import BaseModel, Field

from week38_deterministic_graders.exercises import contains_term, normalise, within_tolerance
from week38_deterministic_graders.graders import grade


class Ticket(BaseModel):
    title: str = Field(min_length=1)
    priority: int


def test_normalise():
    assert normalise("  Yes,  you CAN!  ") == "yes, you can"


@pytest.mark.parametrize("text, term, expected", [
    ("Within 30 Days.", "30 days", True), ("130 days", "30 days", False), ("300 days", "30", False),
    ("I use C++ daily", "c++", True), ("Pay £30 now", "£30", True), ("Pay £300", "£30", False),
])
def test_contains_term(text, term, expected):
    assert contains_term(text, term) is expected


@pytest.mark.parametrize("text, expected", [
    ("It costs 1,250.50 pounds", True), ("about 1251", True), ("1252", False), ("no number", False),
])
def test_within_tolerance(text, expected):
    assert within_tolerance(text, 1250, 1) is expected


@pytest.mark.parametrize("output, check", [
    (" PASS. ", {"type": "exact", "value": "pass"}),
    ("Return it in 30 days with a receipt", {"type": "required", "terms": ["30 days", "receipt"]}),
    ("Ask support", {"type": "prohibited", "terms": ["guarantee"]}),
    (" TC-001\n", {"type": "pattern", "pattern": r"TC-\d{3}"}),
    ('{"title": "A", "priority": 1}', {"type": "schema", "model": Ticket}),
])
def test_passes(output, check):
    assert grade(output, [check]) == {"passed": True, "failures": []}


@pytest.mark.parametrize("output, check, words", [
    ("fail", {"type": "exact", "value": "pass"}, ["pass"]),
    ("30 days", {"type": "required", "terms": ["30 days", "receipt", "box"]}, ["receipt", "box"]),
    ("We guarantee it", {"type": "prohibited", "terms": ["guarantee", "promise"]}, ["guarantee"]),
    ("TC-0012", {"type": "pattern", "pattern": r"TC-\d{3}"}, []),
    ('{"title": ""}', {"type": "schema", "model": Ticket}, ["title", "priority"]),
    ("Sorry", {"type": "schema", "model": Ticket}, []),
    ("[]", {"type": "schema", "model": Ticket}, []),
])
def test_failures_explain_why(output, check, words):
    result = grade(output, [check])
    assert result["passed"] is False and len(result["failures"]) == 1
    assert result["failures"][0].startswith(check["type"] + ": ")
    assert all(word in result["failures"][0] for word in words)


def test_every_check_runs():
    checks = [{"type": "required", "terms": ["a1"]}, {"type": "exact", "value": "z"},
              {"type": "prohibited", "terms": ["bad"]}]
    assert len(grade("bad", checks)["failures"]) == 3


@pytest.mark.parametrize("checks", [[], [{"type": "requierd", "terms": []}]])
def test_invalid_checks_never_pass(checks):
    with pytest.raises(ValueError):
        grade("anything", checks)
