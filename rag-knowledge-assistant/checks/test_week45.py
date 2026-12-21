from week45_rag_architecture.exercises import answer, build_prompt, retrieve

DOCUMENTS = {
    "returns": "Refunds are paid within 5 working days.",
    "delivery": "Delivery takes 3 working days.",
    "support": "How long is the phone queue?",
}


def test_retrieve_ranks_by_shared_keywords():
    assert retrieve("When are refunds paid?", DOCUMENTS) == [("returns", DOCUMENTS["returns"])]
    sources = [source for source, _ in retrieve("working days for delivery", DOCUMENTS)]
    assert sources == ["delivery", "returns"]
    assert len(retrieve("working days", DOCUMENTS, top_k=1)) == 1
    assert retrieve("working days", DOCUMENTS, top_k=1)[0][0] == "delivery"


def test_retrieve_returns_nothing_for_unknown_topics():
    assert retrieve("Do you sell gift cards?", DOCUMENTS) == []


def test_build_prompt():
    prompt = build_prompt("How long?", [("returns", "5 days"), ("faq", "Ask us")])
    assert "[returns] 5 days" in prompt and "[faq] Ask us" in prompt and "How long?" in prompt


def test_answer_uses_evidence():
    prompts = []

    def generate(prompt):
        prompts.append(prompt)
        return "5 working days"

    result = answer("When are refunds paid?", DOCUMENTS, generate)
    assert result == {"answer": "5 working days", "sources": ["returns"]}
    assert "Refunds are paid" in prompts[0]


def test_no_evidence_means_no_model_call():
    def generate(prompt):
        raise AssertionError("The model must not be called without evidence")

    assert answer("gift cards?", DOCUMENTS, generate) == {"answer": "I don't know.", "sources": []}
