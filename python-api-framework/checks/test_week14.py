import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from week14_pytest_parametrise.exercises import boundary_values, combinations, make_case_id

WEEK = Path(__file__).resolve().parent.parent / "week14_pytest_parametrise"
BUGS = [
    ("99 accepted", "100 <= status", "99 <= status"),
    ("600 accepted", "status <= 599", "status <= 600"),
    ("500 is not FAIL", "status >= 500", "status > 500"),
    ("400 is not INVESTIGATE", "status >= 400", "status > 400"),
    ("2000 ms counted as slow", "time_ms > 2000", "time_ms >= 2000"),
    ("slow responses ignored", " or time_ms > 2000", ""),
    ("file name missing from error", 'f"{path.name} is not valid JSON"', '"bad file"'),
    ("JSON object accepted", "if not isinstance(records, list):", "if False:"),
    ("results reversed", "for record in records]", "for record in records[::-1]]"),
]


def test_boundary_values():
    assert boundary_values(1, 10) == [0, 1, 2, 9, 10, 11]


def test_make_case_id():
    assert make_case_id({"method": "GET", "status": 404}) == "get-404"


def test_combinations():
    result = combinations(method=["GET", "PUT"], status=[200, 404])
    assert len(result) == 4
    assert result[0] == {"method": "GET", "status": 200}
    assert {"method": "PUT", "status": 404} in result


def run_suite(folder, old="", new=""):
    source = (WEEK / "status_rules.py").read_text(encoding="utf-8")
    (folder / "status_rules.py").write_text(source.replace(old, new) if old else source, encoding="utf-8")
    for name in ("conftest.py", "test_status_rules.py"):
        shutil.copy(WEEK / name, folder)
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "."],
                          cwd=folder, capture_output=True, text=True)


def test_suite_passes_on_correct_code(tmp_path):
    result = run_suite(tmp_path)
    assert result.returncode == 0, result.stdout


def test_suite_uses_parametrise_ids_and_fixtures():
    tests = (WEEK / "test_status_rules.py").read_text(encoding="utf-8")
    fixtures = (WEEK / "conftest.py").read_text(encoding="utf-8")
    assert "parametrize(" in tests and ("ids=" in tests or "id=" in tests)
    assert fixtures.count("@pytest.fixture") >= 2 and "tmp_path)" in fixtures


@pytest.mark.parametrize("old, new", [bug[1:] for bug in BUGS], ids=[bug[0] for bug in BUGS])
def test_suite_catches_planted_bug(old, new, tmp_path):
    assert run_suite(tmp_path, old, new).returncode == 1, "Your tests did not notice this bug"
