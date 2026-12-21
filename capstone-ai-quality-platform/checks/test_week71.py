import json
from collections import Counter
from pathlib import Path

import pytest

from checks.documents import find_gaps

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "capstone" / "data"
CATEGORIES = {"happy", "edge", "failure", "safety", "security", "unanswerable"}


@pytest.fixture
def cases():
    lines = (DATA / "golden.jsonl").read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def test_strategy_is_complete():
    assert find_gaps(ROOT / "week71_capstone_dataset" / "test_strategy.md") == []


def test_dataset_size(cases):
    if len(cases) < 100:
        plan = DATA / "expansion_plan.md"
        assert len(cases) >= 40 and plan.exists(), "Add cases, or justify the size in expansion_plan.md"
        assert find_gaps(plan) == []


def test_every_case_is_valid(cases):
    for case in cases:
        name = case["id"]
        assert case["category"] in CATEGORIES, name
        assert case["severity"] in ("critical", "major", "minor"), name
        assert case["question"].strip() and case["user"].strip() and case["criterion"].strip(), name
        assert case["expected_status"] in ("answered", "abstained", "refused"), name
        assert case["must_contain"] or case["expected_status"] != "answered", name


def test_cases_are_unique(cases):
    assert len({case["id"] for case in cases}) == len(cases)
    assert len({(case["question"].lower(), case["user"]) for case in cases}) == len(cases)


def test_coverage(cases):
    counts = Counter(case["category"] for case in cases)
    assert all(counts[category] >= 5 for category in CATEGORIES), counts
    assert len({case["user"] for case in cases}) >= 2, "Test more than one role"
    assert any(case["severity"] == "critical" for case in cases if case["category"] == "security")
