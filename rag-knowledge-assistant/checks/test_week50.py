import pytest

from week50_rag_generation.exercises import build_context, extract_citations, uncited_sentences
from week50_rag_generation.rag_answer import ABSTAIN, ask, check_answer

CHUNKS = [{"id": "r#0", "text": "Refunds take 5 days.", "score": 0.9},
          {"id": "d#0", "text": "Delivery takes 3 days.", "score": 0.5},
          {"id": "s#0", "text": "Phones open at 9.", "score": 0.1}]


def test_build_context():
    chunks = [{"id": "a#0", "text": "xx"}, {"id": "b#0", "text": "yyyy"}, {"id": "c#0", "text": "z"}]
    assert build_context(chunks, 99) == ("[a#0] xx\n[b#0] yyyy\n[c#0] z", ["a#0", "b#0", "c#0"])
    assert build_context(chunks, 19) == ("[a#0] xx\n[b#0] yyyy", ["a#0", "b#0"])
    assert build_context(chunks, 18) == ("[a#0] xx", ["a#0"])
    assert build_context(chunks, 3) == ("", [])


def test_extract_citations():
    assert extract_citations("Yes [r.md#1] and [note] [d.md#0][r.md#1].") == ["r.md#1", "d.md#0"]


def test_uncited_sentences():
    assert uncited_sentences("Refunds take 5 days [r#0]. Trust me! It is free [d#0].") == ["Trust me!"]


def test_check_answer():
    assert check_answer("Refunds take 5 days [r#0].", ["r#0"]) == []
    assert check_answer(ABSTAIN, []) == []
    assert len(check_answer("  ", ["r#0"])) == 1
    problems = check_answer("It takes 5 days [x#9]. Trust me.", ["r#0"])
    assert len(problems) == 2 and "x#9" in problems[0]


def run(reply, question="How long do refunds take?", **options):
    prompts = []

    def generate(prompt):
        prompts.append(prompt)
        return reply

    return ask(question, lambda q: CHUNKS, generate, **options), prompts


def test_answered():
    result, prompts = run("Refunds take 5 days [r#0].")
    assert result == {"answer": "Refunds take 5 days [r#0].", "citations": ["r#0"], "status": "answered",
                      "problems": []}
    assert "[r#0]" in prompts[0] and "How long do refunds take?" in prompts[0]
    assert "Phones open" not in prompts[0], "Weak evidence must not reach the prompt"


@pytest.mark.parametrize("reply", ["Refunds take 5 days.", "It takes 5 days [x#9].", "",
                                   "Phones open at 9 [s#0]."])
def test_bad_answers_never_reach_the_user(reply):
    result, _ = run(reply)
    assert result["status"] == "rejected" and result["problems"]
    assert result["answer"] == ABSTAIN and result["citations"] == []


def test_model_abstains():
    result, _ = run(ABSTAIN)
    assert (result["status"], result["answer"], result["problems"]) == ("abstained", ABSTAIN, [])


@pytest.mark.parametrize("options", [{"minimum_score": 0.95}, {"max_characters": 5}])
def test_no_evidence_means_no_model_call(options):
    result, prompts = run("anything", **options)
    assert result["status"] == "no_evidence" and prompts == []


def test_chunk_that_did_not_fit_cannot_be_cited():
    result, _ = run("Delivery takes 3 days [d#0].", max_characters=30)
    assert result["status"] == "rejected"


def test_empty_question():
    with pytest.raises(ValueError):
        run("x", question="  ")
