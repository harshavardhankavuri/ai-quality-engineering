import subprocess
import sys
from pathlib import Path

from week01_environment.exercises import greeting, in_virtual_environment, python_version

HELLO = Path(__file__).parent.parent / "week01_environment" / "hello.py"


def test_greeting_uses_name():
    assert greeting("Asha") == "Hello, Asha! Welcome to Python."


def test_greeting_trims_spaces():
    assert greeting("  Sam Lee ") == "Hello, Sam Lee! Welcome to Python."


def test_python_version_matches_interpreter():
    assert sys.version.startswith(python_version() + ".")


def test_detects_virtual_environment(monkeypatch):
    monkeypatch.setattr(sys, "prefix", "/project/.venv")
    monkeypatch.setattr(sys, "base_prefix", "/usr")
    assert in_virtual_environment() is True


def test_detects_global_python(monkeypatch):
    monkeypatch.setattr(sys, "prefix", "/usr")
    monkeypatch.setattr(sys, "base_prefix", "/usr")
    assert in_virtual_environment() is False


def test_hello_script_greets_the_user():
    result = subprocess.run(
        [sys.executable, str(HELLO)], input="Asha\n", capture_output=True, text=True, timeout=10
    )
    assert result.returncode == 0, result.stderr
    assert "Asha" in result.stdout, "hello.py should print a greeting containing the name"
