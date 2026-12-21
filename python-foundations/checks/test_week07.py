import pytest

from week07_dicts_sets.exercises import (
    compare_runs,
    group_ids_by_status,
    newly_failing,
    response_time,
    unique_by_id,
)


@pytest.mark.parametrize(
    "case, expected",
    [({"id": "A", "response": {"time_ms": 120}}, 120),
     ({"id": "A", "response": {"time_ms": 0}}, 0),
     ({"id": "A", "response": {}}, None),
     ({"id": "A"}, None)],
)
def test_response_time(case, expected):
    assert response_time(case) == expected


def test_unique_by_id_keeps_first_in_order():
    cases = [{"id": "B", "n": 1}, {"id": "A", "n": 2}, {"id": "B", "n": 3}]
    assert unique_by_id(cases) == [{"id": "B", "n": 1}, {"id": "A", "n": 2}]


def test_group_ids_by_status():
    cases = [{"id": "A", "status": "PASS"}, {"id": "B"}, {"id": "C", "status": "PASS"}]
    assert group_ids_by_status(cases) == {"PASS": ["A", "C"], "UNKNOWN": ["B"]}


def test_group_ids_by_status_with_no_cases():
    assert group_ids_by_status([]) == {}


def test_compare_runs():
    previous = [{"id": "C"}, {"id": "A"}, {"id": "B"}]
    current = [{"id": "D"}, {"id": "B"}, {"id": "C"}, {"id": "C"}]
    assert compare_runs(previous, current) == {
        "added": ["D"], "removed": ["A"], "common": ["B", "C"],
    }


def test_compare_runs_with_empty_previous_run():
    assert compare_runs([], [{"id": "A"}]) == {"added": ["A"], "removed": [], "common": []}


def test_newly_failing():
    previous = [{"id": "D", "status": "PASS"}, {"id": "A", "status": "PASS"},
                {"id": "B", "status": "FAIL"}, {"id": "C", "status": "PASS"}, {"id": "E"}]
    current = [{"id": "D", "status": "FAIL"}, {"id": "A", "status": "FAIL"},
               {"id": "B", "status": "FAIL"}, {"id": "C"}, {"id": "E", "status": "FAIL"},
               {"id": "NEW", "status": "FAIL"}]
    assert newly_failing(previous, current) == ["A", "D"]
