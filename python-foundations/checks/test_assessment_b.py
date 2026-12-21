import pytest

from assessment.broken_report import (
    collect_ids,
    count_failures,
    is_slow,
    parse_duration,
    pass_rate,
    slowest,
)


def make(test_id, status="PASS", duration_ms=100):
    return {"id": test_id, "status": status, "duration_ms": duration_ms}


def test_count_failures():
    assert count_failures([make("A", "FAIL"), make("B"), make("C", "FAIL")]) == 2


def test_pass_rate():
    assert pass_rate([make("A"), make("B", "FAIL")]) == 50.0


def test_pass_rate_with_no_results():
    assert pass_rate([]) == 0.0


def test_collect_ids():
    assert collect_ids([make("A")]) == ["A"]
    assert collect_ids([make("B")]) == ["B"]


def test_slowest():
    results = [make("A", duration_ms=1), make("B", duration_ms=9), make("C", duration_ms=5)]
    assert slowest(results)["id"] == "B"
    assert [result["id"] for result in results] == ["A", "B", "C"]


@pytest.mark.parametrize(
    "text, expected", [("900", False), ("1000", False), ("1001", True), ("20000", True)]
)
def test_is_slow(text, expected):
    assert is_slow(text, 1000) is expected


def test_parse_duration():
    assert parse_duration("120") == 120
    with pytest.raises(ValueError):
        parse_duration("fast")
