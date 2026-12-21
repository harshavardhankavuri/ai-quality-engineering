import pytest

from assessment.flaky_evaluation import compare_versions, release_advice, summarise_cases


def runs(count=4, **cases):
    """runs(a=3) makes 4 runs in which case "a" passes 3 times."""
    return [{name: index < passes for name, passes in cases.items()} for index in range(count)]


def test_summarise_cases():
    data = runs(a=4, b=0, c=1) + [{"new": True}]
    summary = summarise_cases(data)
    assert {name: row["status"] for name, row in summary.items()} == {
        "a": "stable pass", "b": "stable fail", "c": "flaky", "new": "not enough runs"}
    assert summary["c"] == {"runs": 4, "pass_rate": 0.25, "status": "flaky"}
    assert summarise_cases([]) == {}


def test_compare_versions():
    result = compare_versions(runs(a=4, b=0, c=3, d=4, gone=4), runs(a=1, b=4, c=2, d=4, added=4))
    assert result == {"worse": ["a"], "better": ["b"], "unclear": ["added", "gone"]}


def test_minimum_change_is_included():
    before, after = runs(10, a=10), runs(10, a=7)
    assert compare_versions(before, after, 0.3)["worse"] == ["a"]
    assert compare_versions(before, after, 0.31)["worse"] == []


def test_too_few_runs_is_unclear():
    assert compare_versions(runs(a=4), runs(2, a=0))["unclear"] == ["a"]


@pytest.mark.parametrize("worse, unclear, expected", [
    (["a"], [], "block"), (["b"], [], "run again"), ([], ["a"], "run again"), ([], ["b"], "release"),
    ([], [], "release"),
])
def test_release_advice(worse, unclear, expected):
    assert release_advice({"worse": worse, "better": [], "unclear": unclear}, ["a"]) == expected
