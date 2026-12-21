import pytest

from week51_rag_evaluation.exercises import context_precision, context_recall, faithfulness
from week51_rag_evaluation.rag_eval import choose_for_review, diagnose, report


@pytest.mark.parametrize("flags, expected", [
    ([True, False, True], 5 / 6), ([True, True, False], 1.0), ([False, False, True], 1 / 3), ([False], 0.0), ([], 0.0),
])
def test_context_precision(flags, expected):
    assert context_precision(flags) == pytest.approx(expected)


def test_recall_and_faithfulness():
    assert context_recall({"a": True, "b": False}) == 0.5 and context_recall({}) == 0.0
    assert faithfulness({"a": True, "b": True, "c": False, "d": True}) == 0.75
    assert faithfulness({}) is None


def case(name="A", **changes):
    return {"id": name, "answerable": True, "in_index": True, "relevant_flags": [True],
            "answer_claims": {"x": True}, "abstained": False, "correct": False, **changes}


@pytest.mark.parametrize("changes, expected", [
    ({"correct": True, "relevant_flags": []}, "ok"),
    ({"answerable": False, "in_index": False}, "should abstain"),
    ({"in_index": False, "relevant_flags": []}, "missing document"),
    ({"relevant_flags": [False, False], "abstained": True}, "retrieval miss"),
    ({"abstained": True, "answer_claims": {}}, "wrong refusal"),
    ({"answer_claims": {"x": True, "y": False}}, "unsupported claim"),
    ({}, "wrong answer"),
    ({"answer_claims": {}}, "wrong answer"),
])
def test_diagnose(changes, expected):
    assert diagnose(case(**changes)) == expected


def test_report():
    result = report([
        case("A", correct=True), case("B", relevant_flags=[False, True], answer_claims={"x": False}),
        case("C", relevant_flags=[]), case("D", answerable=False, relevant_flags=[], answer_claims={},
                                           abstained=True, correct=True)])
    assert result["correct_rate"] == 0.5
    assert result["context_precision"] == pytest.approx(0.5)
    assert result["faithfulness"] == pytest.approx(2 / 3)
    assert result["errors"] == {"unsupported claim": ["B"], "retrieval miss": ["C"]}
    assert report([]) == {"correct_rate": None, "context_precision": None, "faithfulness": None, "errors": {}}


def test_choose_for_review():
    scores = {"a": 0.9, "b": 0.0, "c": None, "d": 0.2, "e": 0.2}
    assert choose_for_review(scores, {"b"}, 3) == ["c", "d", "e"]
