import pytest

from week41_groundedness.exercises import is_refusal, split_claims, unsupported_numbers
from week41_groundedness.groundedness import abstention_report, grade_case, unsupported_claims

EVIDENCE = "Refunds are paid within 5 working days. Returns need a receipt."
KNOWN = {"answerable": True, "evidence": EVIDENCE}
UNKNOWN = {"answerable": False, "evidence": EVIDENCE}


def test_split_claims():
    assert split_claims("Version 2.5 works. Does it? Yes!") == ["Version 2.5 works", "Does it", "Yes"]
    assert split_claims("  ") == []


@pytest.mark.parametrize("text, expected", [
    ("I don’t know.", True), ("I DO NOT KNOW", True), ("I know this", False),
    ("That is not in the provided policy.", True),
])
def test_is_refusal(text, expected):
    assert is_refusal(text) is expected


def test_unsupported_numbers():
    assert unsupported_numbers("5 to 10 days", "within 10 days") == ["5"]
    assert unsupported_numbers("1 day", "10 days") == ["1"]
    assert unsupported_numbers("2.5", "version 2.5") == []


def test_unsupported_claims():
    assert unsupported_claims("Refunds are paid within 5 working days.", EVIDENCE) == []
    answer = "Returns need a receipt. Refunds are paid within 7 working days. Gift cards never expire."
    assert unsupported_claims(answer, EVIDENCE) == [
        "Refunds are paid within 7 working days", "Gift cards never expire"]


@pytest.mark.parametrize("case, answer, expected", [
    (UNKNOWN, "I don't know. Please ask support.", "correct abstention"),
    (UNKNOWN, "Yes, gift cards can be returned.", "hallucination"),
    (KNOWN, "I do not know.", "wrong refusal"),
    (KNOWN, "Refunds are paid within 5 working days.", "grounded"),
    (KNOWN, "Refunds are paid within 9 working days.", "unsupported"),
    (KNOWN, "Returns need a receipt. I cannot find the opening hours.", "grounded"),
    (KNOWN, " ", "no answer"), (UNKNOWN, "", "no answer"),
])
def test_grade_case(case, answer, expected):
    assert grade_case(case, answer) == expected


def test_abstention_report():
    results = [(UNKNOWN, "correct abstention"), (UNKNOWN, "hallucination"), (KNOWN, "grounded"),
               (KNOWN, "wrong refusal"), (KNOWN, "unsupported"), (KNOWN, "grounded")]
    assert abstention_report(results) == {"abstained_when_it_should": 0.5, "answered_when_it_should": 0.5}
    assert abstention_report([(KNOWN, "grounded")])["abstained_when_it_should"] is None
