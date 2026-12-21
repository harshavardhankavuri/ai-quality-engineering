from pathlib import Path

import pytest

from assessment.flaky_detector import find_flaky, load_runs, render_flaky_report

RUNS = Path(__file__).parent.parent / "assessment" / "data" / "runs.json"


def test_load_runs():
    assert len(load_runs(RUNS)) == 4


def test_load_runs_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_runs(tmp_path / "missing.json")


@pytest.mark.parametrize("content", ['[{"TC-1": "PA', '{"TC-1": "PASS"}'])
def test_load_runs_names_the_bad_file(content, tmp_path):
    path = tmp_path / "bad_runs.json"
    path.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError, match="bad_runs.json"):
        load_runs(path)


def test_find_flaky_in_sample_file():
    assert find_flaky(load_runs(RUNS)) == [
        {"id": "TC-004", "passes": 2, "failures": 2},
        {"id": "TC-002", "passes": 3, "failures": 1},
    ]


def test_find_flaky_breaks_ties_by_id():
    runs = [{"B": "PASS", "A": "FAIL"}, {"B": "FAIL", "A": "PASS"}]
    assert [test["id"] for test in find_flaky(runs)] == ["A", "B"]


@pytest.mark.parametrize("runs", [[], [{}], [{"A": "PASS"}, {"A": "SKIP"}], [{"A": "FAIL"}]])
def test_find_flaky_returns_empty_list_when_none(runs):
    assert find_flaky(runs) == []


def test_report_has_one_line_per_test():
    lines = render_flaky_report([
        {"id": "TC-004", "passes": 21, "failures": 37}, {"id": "TC-002", "passes": 3, "failures": 1},
    ]).strip().splitlines()
    assert len(lines) == 2
    assert "TC-004" in lines[0] and "21" in lines[0] and "37" in lines[0]


def test_report_with_no_flaky_tests():
    assert render_flaky_report([]) == "No flaky tests found."
