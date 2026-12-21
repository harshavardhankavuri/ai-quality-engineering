import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from week13_pytest_fundamentals.exercises import is_collected, is_test_file, parse_summary

WEEK = Path(__file__).resolve().parent.parent / "week13_pytest_fundamentals"

# Each planted bug: (name, original code, broken code)
BUGS = [
    ("ID length ignored", "len(text) == 6 and ", ""),
    ("ID prefix ignored", 'text.startswith("TC-") and ', ""),
    ("ID digits ignored", " and text[3:].isdigit()", ""),
    ("repeated spaces kept", '" ".join(name.split())', "name.strip()"),
    ("empty name accepted", "if not cleaned:", "if False:"),
    ("negative part accepted", "part < 0 or ", ""),
    ("part above total accepted", " or part > total", ""),
    ("zero total crashes", "if total == 0:", "if False:"),
    ("not rounded", "round(part / total * 100, 1)", "part / total * 100"),
    ("95 is not GREEN", ">= 95", "> 95"),
    ("80 is not AMBER", ">= 80", "> 80"),
    ("GREEN starts too low", ">= 95", ">= 94"),
]


@pytest.mark.parametrize("name, expected", [
    ("test_login.py", True), ("login_test.py", True), ("tests.py", False),
    ("login.py", False), ("test_login.txt", False),
])
def test_is_test_file(name, expected):
    assert is_test_file(name) is expected


@pytest.mark.parametrize("name, kind, expected", [
    ("test_ok", "function", True), ("check_ok", "function", False),
    ("TestLogin", "class", True), ("LoginTest", "class", False),
])
def test_is_collected(name, kind, expected):
    assert is_collected(name, kind) is expected


def test_parse_summary():
    assert parse_summary("== 1 failed, 4 passed, 2 skipped in 0.12s ==") == {
        "failed": 1, "passed": 4, "skipped": 2}
    assert parse_summary("no tests ran in 0.01s") == {}


def run_suite(folder, old="", new=""):
    source = (WEEK / "validators.py").read_text(encoding="utf-8")
    (folder / "validators.py").write_text(source.replace(old, new) if old else source, encoding="utf-8")
    shutil.copy(WEEK / "test_validators.py", folder)
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "."],
                          cwd=folder, capture_output=True, text=True)


def test_suite_passes_on_correct_code_with_20_tests(tmp_path):
    result = run_suite(tmp_path)
    assert result.returncode == 0, result.stdout
    assert parse_summary(result.stdout.strip().splitlines()[-1])["passed"] >= 20


@pytest.mark.parametrize("old, new", [bug[1:] for bug in BUGS], ids=[bug[0] for bug in BUGS])
def test_suite_catches_planted_bug(old, new, tmp_path):
    result = run_suite(tmp_path, old, new)
    assert result.returncode == 1, "Your tests did not notice this bug"
