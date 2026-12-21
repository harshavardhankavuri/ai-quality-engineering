import json
from pathlib import Path

import pytest

from week09_files_json import analyser

DATA = Path(__file__).parent.parent / "week09_files_json" / "data"
VALID = {"id": "TC-1", "name": "Login", "status": "PASS", "duration_ms": 10}
VALID_RUN_SUMMARY = {
    "total": 8, "passed": 5, "failed": 2, "skipped": 1, "pass_rate": 62.5,
    "failures": ["TC-003", "TC-006"],
}


def test_load_results():
    assert len(analyser.load_results(DATA / "valid_run.json")) == 8


def test_load_results_missing_file():
    with pytest.raises(FileNotFoundError):
        analyser.load_results(DATA / "does_not_exist.json")


@pytest.mark.parametrize("name", ["corrupt.json", "not_a_list.json"])
def test_load_results_names_the_bad_file(name):
    with pytest.raises(ValueError, match=name):
        analyser.load_results(DATA / name)


def test_validate_results_accepts_valid_records():
    assert analyser.validate_results([VALID, {**VALID, "duration_ms": 1.5}]) == []


@pytest.mark.parametrize("field", ["id", "name", "status", "duration_ms"])
def test_validate_results_reports_missing_field(field):
    broken = {key: value for key, value in VALID.items() if key != field}
    problems = analyser.validate_results([VALID, broken])
    assert len(problems) == 1
    assert field in problems[0]
    assert "2" in problems[0], "The problem should name the record's position"


@pytest.mark.parametrize(
    "field, value", [("status", "BROKEN"), ("duration_ms", -5), ("duration_ms", "fast")]
)
def test_validate_results_reports_invalid_value(field, value):
    problems = analyser.validate_results([{**VALID, field: value}])
    assert len(problems) == 1
    assert field in problems[0]


def test_validate_results_handles_record_that_is_not_an_object():
    assert len(analyser.validate_results(["not a record"])) == 1


def test_summarise():
    assert analyser.summarise(analyser.load_results(DATA / "valid_run.json")) == VALID_RUN_SUMMARY


def test_summarise_empty_run():
    assert analyser.summarise([]) == {
        "total": 0, "passed": 0, "failed": 0, "skipped": 0, "pass_rate": 0.0, "failures": [],
    }


def test_text_report_includes_pass_rate_and_failures():
    report = analyser.render_text_report(VALID_RUN_SUMMARY)
    for expected in ("8", "62.5", "TC-003", "TC-006"):
        assert expected in report


def test_main_writes_both_reports(tmp_path, capsys):
    output = tmp_path / "reports"
    assert analyser.main([str(DATA / "valid_run.json"), "--output-dir", str(output)]) == 0
    written = json.loads((output / "summary.json").read_text(encoding="utf-8"))
    assert written == VALID_RUN_SUMMARY
    assert "TC-003" in (output / "summary.txt").read_text(encoding="utf-8")
    assert "62.5" in capsys.readouterr().out


def test_main_accepts_empty_run(tmp_path):
    assert analyser.main([str(DATA / "empty_run.json"), "--output-dir", str(tmp_path)]) == 0


@pytest.mark.parametrize(
    "name", ["does_not_exist.json", "corrupt.json", "not_a_list.json", "invalid_records.json"]
)
def test_main_fails_clearly_on_bad_input(name, tmp_path, capsys):
    output = tmp_path / "reports"
    assert analyser.main([str(DATA / name), "--output-dir", str(output)]) == 1
    assert capsys.readouterr().err.strip(), "Explain the problem on stderr"
    assert not (output / "summary.json").exists(), "Do not write a report for bad input"
