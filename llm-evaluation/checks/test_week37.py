import json

import pytest

from week37_golden_dataset.dataset import EvalCase, dataset_version, load_cases
from week37_golden_dataset.exercises import count_by, find_near_duplicates, find_sensitive_text

VALID = {"id": "POL-001", "category": "normal", "severity": "minor", "input": "Why?",
         "expected": "Because", "rationale": "Stated"}


def test_count_by():
    assert count_by([{"k": "a"}, {"k": "b"}, {"k": "a"}], "k") == {"a": 2, "b": 1}


def test_find_near_duplicates():
    cases = [{"id": "C", "input": "Can I return it?"}, {"id": "A", "input": "can I... return IT"},
             {"id": "B", "input": "Can I keep it?"}]
    assert find_near_duplicates(cases) == [("A", "C")]


@pytest.mark.parametrize("text, expected", [
    ("mail jo@company.co.uk", ["email"]), ("mail jo@example.com or jo@mail.test", []),
    ("card 4111 1111 1111 1111", ["card"]), ("order 12345678", []),
    ("jo@company.com 4111-1111-1111-1111", ["card", "email"]),
])
def test_find_sensitive_text(text, expected):
    assert find_sensitive_text(text) == expected


@pytest.mark.parametrize("field, value", [
    ("id", "POL-1"), ("category", "weird"), ("severity", "high"), ("input", ""),
    ("rationale", ""), ("typo", 1),
])
def test_case_schema_rejects(field, value):
    with pytest.raises(ValueError):
        EvalCase.model_validate({**VALID, field: value})


def write(tmp_path, *cases):
    path = tmp_path / "cases.jsonl"
    path.write_text("\n\n".join(json.dumps(case) for case in cases), encoding="utf-8")
    return path


def test_load_cases_reports_the_line(tmp_path):
    assert len(load_cases(write(tmp_path, VALID, {**VALID, "id": "POL-002"}))) == 2
    with pytest.raises(ValueError, match="3"):
        load_cases(write(tmp_path, VALID, {**VALID, "id": "bad"}))
    with pytest.raises(ValueError, match="POL-001"):
        load_cases(write(tmp_path, VALID, VALID))


def test_dataset_version():
    first, second = EvalCase(**VALID), EvalCase(**{**VALID, "id": "POL-002"})
    assert dataset_version([first, second]) == dataset_version([second, first])
    assert len(dataset_version([first])) == 12
    changed = EvalCase(**{**VALID, "rationale": "New"})
    assert dataset_version([first]) != dataset_version([changed])


def test_your_dataset():
    cases = [case.model_dump() for case in load_cases()]
    assert len(cases) >= 30
    counts = count_by(cases, "category")
    for category in ("normal", "boundary", "ambiguous", "unanswerable", "adversarial"):
        assert counts.get(category, 0) >= 3, f"Add more {category} cases"
    assert find_near_duplicates(cases) == []
    assert not [case["id"] for case in cases if find_sensitive_text(" ".join(case.values()))]
