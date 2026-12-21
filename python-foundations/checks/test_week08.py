import inspect

import pytest

from week08_functions import report_tool
from week08_functions.exercises import add_tag, average_duration, build_url, mark_reviewed

VALID = {"id": "TC-1", "name": "Login", "status": "PASS", "duration_ms": 10}


# --- exercises.py ---

def test_add_tag_calls_do_not_affect_each_other():
    assert add_tag("smoke") == ["smoke"]
    assert add_tag("api") == ["api"]


def test_add_tag_does_not_change_callers_list():
    tags = ["smoke"]
    assert add_tag("api", tags) == ["smoke", "api"]
    assert tags == ["smoke"]


def test_mark_reviewed_is_pure():
    record = {"id": "TC-1"}
    assert mark_reviewed(record) == {"id": "TC-1", "reviewed": True}
    assert record == {"id": "TC-1"}


@pytest.mark.parametrize("host", ["example.test", "example.test/"])
@pytest.mark.parametrize("path", ["users", "/users"])
def test_build_url(host, path):
    assert build_url(host, path) == "https://example.test/users"
    assert build_url(host, path, secure=False) == "http://example.test/users"


@pytest.mark.parametrize("durations, expected", [((100, 200), 150.0), ((7,), 7.0), ((), 0.0)])
def test_average_duration(durations, expected):
    assert average_duration(*durations) == expected


# --- report_tool.py ---

def test_parse_line():
    assert report_tool.parse_line(" TC-1 , Login,PASS, 10") == VALID


@pytest.mark.parametrize("line", ["", "TC-1,Login,PASS", "TC-1,Login,PASS,10,extra"])
def test_parse_line_rejects_wrong_number_of_parts(line):
    with pytest.raises(ValueError):
        report_tool.parse_line(line)


def test_validate_record_accepts_valid_record():
    assert report_tool.validate_record(VALID) == []


@pytest.mark.parametrize("field, value", [("id", ""), ("status", "BROKEN"), ("duration_ms", -1)])
def test_validate_record_names_the_invalid_field(field, value):
    problems = report_tool.validate_record({**VALID, field: value})
    assert len(problems) == 1
    assert field in problems[0]


def test_validate_record_reports_every_problem():
    record = {"id": "", "name": "Login", "status": "BROKEN", "duration_ms": -1}
    assert len(report_tool.validate_record(record)) == 3


def test_calculate_summary():
    records = [VALID, VALID, {**VALID, "status": "FAIL"}, {**VALID, "status": "SKIP"},
               {**VALID, "status": "FAIL"}, {**VALID, "status": "FAIL"}]
    assert report_tool.calculate_summary(records) == {
        "total": 6, "passed": 2, "failed": 3, "skipped": 1, "pass_rate": 33.3,
    }


def test_calculate_summary_with_no_records():
    assert report_tool.calculate_summary([]) == {
        "total": 0, "passed": 0, "failed": 0, "skipped": 0, "pass_rate": 0.0,
    }


def test_render_report_returns_title_and_values():
    summary = {"total": 96, "passed": 71, "failed": 17, "skipped": 8, "pass_rate": 74.0}
    report = report_tool.render_report(summary, title="Nightly")
    for expected in ("Nightly", "96", "71", "17", "8", "74.0"):
        assert expected in report
    assert "Test run" in report_tool.render_report(summary)


def test_main_prints_a_report(capsys):
    report_tool.main()
    assert "33.3" in capsys.readouterr().out


def test_at_least_five_functions_have_docstrings():
    functions = [
        function for _, function in inspect.getmembers(report_tool, inspect.isfunction)
        if function.__module__ == report_tool.__name__
    ]
    documented = [function.__name__ for function in functions if function.__doc__]
    assert len(documented) >= 5, f"Only these have docstrings: {documented}"
