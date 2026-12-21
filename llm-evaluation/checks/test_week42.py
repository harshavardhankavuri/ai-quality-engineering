import pytest

from week42_robustness.exercises import add_typo, format_variants, pass_rate_range
from week42_robustness.robustness import (
    build_variants,
    check_directional,
    check_invariance,
    fragile_kinds,
)

TEXT = "Can I return this item?"


def test_add_typo():
    changed = add_typo(TEXT, 1)
    assert changed != TEXT and sorted(changed) == sorted(TEXT)
    assert sum(a != b for a, b in zip(TEXT, changed)) == 2
    assert [len(word) for word in changed.split()] == [len(word) for word in TEXT.split()]
    assert add_typo(TEXT, 1) == changed
    assert len({add_typo(TEXT, seed) for seed in range(10)}) > 1


@pytest.mark.parametrize("text", ["", "a 1 b", "aaa"])
def test_add_typo_with_nothing_to_swap(text):
    assert add_typo(text, 0) == text


def test_format_variants():
    assert format_variants("Is it 5?") == {
        "upper": "IS IT 5?", "lower": "is it 5?", "spaces": "Is   it   5?", "no_punctuation": "Is it 5"}


def test_pass_rate_range():
    assert pass_rate_range([0.9, 0.6, 1.0]) == (0.6, 1.0, 0.4)


def test_build_variants():
    variants = build_variants({"input": TEXT, "paraphrases": ["Is this returnable?"]})
    assert variants[0] == ("original", TEXT) and variants[-1] == ("paraphrase", "Is this returnable?")
    assert {kind for kind, _ in variants} == {"original", "typo", "format", "paraphrase"}
    prompts = [prompt for _, prompt in build_variants({"input": "ab"})]
    assert len(prompts) == len(set(prompts))


def test_check_invariance_finds_a_fragile_model():
    def model(prompt):
        return "Yes, within 30 days" if "Can" in prompt else "No idea"

    report = check_invariance(model, {"input": "Can I?", "paraphrases": ["May I?"]},
                              lambda answer: "30 days" in answer, repeats=2)
    assert report["original"] == {"runs": 2, "passed": 2, "failures": []}
    assert report["paraphrase"]["passed"] == 0
    assert report["paraphrase"]["failures"][0] == ("May I?", "No idea")
    assert "paraphrase" in fragile_kinds(report) and "original" not in fragile_kinds(report)


def test_model_errors_are_failures():
    def model(prompt):
        raise TimeoutError

    report = check_invariance(model, {"input": "Hi"}, lambda answer: True)
    assert report["original"] == {"runs": 1, "passed": 0, "failures": [("Hi", "TimeoutError")]}


def test_check_directional():
    def model(prompt):
        return "no" if "90" in prompt else "yes"

    assert check_directional(model, "10 days ago", "90 days ago", lambda a, b: a != b) is True
    assert check_directional(model, "10 days ago", "20 days ago", lambda a, b: a != b) is False


def test_fragile_kinds_limit():
    report = {"original": {"runs": 10, "passed": 10}, "typo": {"runs": 10, "passed": 9},
              "format": {"runs": 10, "passed": 5}}
    assert fragile_kinds(report, 0.2) == ["format"]
