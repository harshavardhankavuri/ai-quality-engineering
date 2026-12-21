import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from week10_project_structure.exercises import find_missing, local_file, module_name, parse_requirement

WEEK = Path(__file__).resolve().parent.parent / "week10_project_structure"
PACKAGE = WEEK / "results-analyser"
VALID = [{"id": "TC-1", "name": "Login", "status": "PASS", "duration_ms": 10},
         {"id": "TC-2", "name": "Pay", "status": "FAIL", "duration_ms": 20}]


@pytest.mark.parametrize("path, expected", [
    ("src/analyser/cli.py", "analyser.cli"),
    ("src/analyser/__init__.py", "analyser"),
    ("src/a/b/c.py", "a.b.c"),
])
def test_module_name(path, expected):
    assert module_name(path) == expected


@pytest.mark.parametrize("line, expected", [
    ("httpx>=0.27,<1", ("httpx", ">=0.27,<1")),
    ("pytest", ("pytest", "")),
    ("PyYAML == 6.0  # pinned", ("PyYAML", "== 6.0")),
])
def test_parse_requirement(line, expected):
    assert parse_requirement(line) == expected


def test_find_missing():
    assert find_missing(["json", "no_such_module_xyz", "pathlib"]) == ["no_such_module_xyz"]


def test_local_file_ignores_working_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert Path(local_file("notes.md")) == WEEK / "notes.md"


def run_package(tmp_path, content):
    source = tmp_path / "run.json"
    source.write_text(content, encoding="utf-8")
    return subprocess.run(
        [sys.executable, "-m", "results_analyser", str(source), "--output-dir", str(tmp_path / "out")],
        cwd=tmp_path, capture_output=True, text=True,
        env={**os.environ, "PYTHONPATH": str(PACKAGE / "src")},
    )


@pytest.mark.parametrize("name", ["README.md", "pyproject.toml", "src/results_analyser/__init__.py",
                                  "src/results_analyser/__main__.py", "tests"])
def test_package_layout(name):
    assert (PACKAGE / name).exists()


def test_pyproject_declares_the_package():
    text = (PACKAGE / "pyproject.toml").read_text(encoding="utf-8")
    for expected in ("[build-system]", "[project]", "name", "version", "requires-python"):
        assert expected in text


def test_package_runs_from_another_folder(tmp_path):
    result = run_package(tmp_path, json.dumps(VALID))
    assert result.returncode == 0, result.stderr
    summary = json.loads((tmp_path / "out" / "summary.json").read_text(encoding="utf-8"))
    assert summary["total"] == 2 and summary["failures"] == ["TC-2"]


def test_package_rejects_corrupt_input_without_a_traceback(tmp_path):
    result = run_package(tmp_path, '[{"id": ')
    assert result.returncode == 1
    assert result.stderr.strip()
    assert "Traceback" not in result.stderr and "No module named" not in result.stderr
