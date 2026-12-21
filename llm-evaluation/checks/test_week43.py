import re
from pathlib import Path

import pytest
import yaml

from week43_promptfoo.exercises import compare_with_baseline, failing_tests, may_merge

CONFIG = Path(__file__).resolve().parent.parent / "week43_promptfoo" / "promptfooconfig.yaml"


def test_compare_with_baseline():
    baseline = {"a": True, "b": True, "c": False, "d": False, "old": True}
    current = {"a": True, "b": False, "c": True, "d": False, "new": False}
    assert compare_with_baseline(baseline, current) == {
        "regressed": ["b"], "fixed": ["c"], "added": ["new"], "missing": ["old"]}


@pytest.mark.parametrize("regressed, missing, expected", [([], [], True), (["a"], [], False), ([], ["a"], False)])
def test_may_merge(regressed, missing, expected):
    assert may_merge({"regressed": regressed, "fixed": [], "added": ["x"], "missing": missing}) is expected


def test_failing_tests():
    results = [{"success": False, "testCase": {"description": "Refunds"}},
               {"success": True, "testCase": {"description": "Hours"}}, {"success": False, "testCase": {}}]
    assert failing_tests(results) == ["Refunds", "unnamed"]


@pytest.fixture
def config():
    return yaml.safe_load(CONFIG.read_text(encoding="utf-8"))


def test_config_compares_two_prompts(config):
    assert len(config["prompts"]) >= 2
    assert config["providers"]
    assert config["defaultTest"]["assert"]
    assert "TODO" not in config["description"]


def test_config_has_enough_checked_tests(config):
    assert len(config["tests"]) >= 5
    assert all(test.get("assert") and test.get("vars") for test in config["tests"])


def test_config_has_no_secrets():
    text = CONFIG.read_text(encoding="utf-8")
    assert not re.search(r"\bsk-[A-Za-z0-9_-]{8,}", text)
    for key, value in re.findall(r"(?i)(api_?key|token|secret)\s*:\s*(\S+)", text):
        assert value.strip("\"'").startswith("{{"), f"{key} must come from the environment"
