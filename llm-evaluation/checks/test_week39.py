import pytest

from week39_semantic_evaluation.exercises import compare_with_humans, token_f1
from week39_semantic_evaluation.grader_comparison import (
    best_threshold,
    evaluate,
    facts_grader,
    load_labelled,
    similarity_grader,
)


@pytest.mark.parametrize("reference, answer, expected", [
    ("a b c", "C b a", 1.0), ("a b", "c d", 0.0), ("a b c d", "a b", 2 / 3), ("a", "a a a", 0.5), ("a", "", 0.0),
])
def test_token_f1(reference, answer, expected):
    assert token_f1(reference, answer) == pytest.approx(expected)


def test_compare_with_humans():
    assert compare_with_humans([True, True, False, False], [True, False, True, False]) == {
        "agreement": 0.5, "false_pass": 1, "false_fail": 1}


def test_similarity_accepts_wrong_facts():
    result = evaluate(load_labelled(), similarity_grader(0.7))
    assert result["false_pass"] == 3 and {"B", "D", "H"} <= set(result["disagreements"])
    assert "C" in result["disagreements"], "A correct paraphrase is rejected"


def test_facts_grader_fails_differently():
    result = evaluate(load_labelled(), facts_grader)
    assert result["disagreements"] == ["D", "E"]
    assert (result["false_pass"], result["false_fail"]) == (1, 1)


def test_best_threshold_prefers_fewer_false_passes():
    rows = load_labelled()
    assert best_threshold(rows, [0.3, 0.7, 0.95]) == 0.95
    assert best_threshold(rows[:1], [0.9, 0.2]) == 0.2
