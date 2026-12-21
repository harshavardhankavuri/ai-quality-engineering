import pytest

from week26_nlp_foundations import text_classifier as clf
from week26_nlp_foundations.exercises import (
    bag_of_words,
    build_vocabulary,
    inverse_document_frequency,
    tokenise,
)


def test_tokenise():
    assert tokenise("Can't log in! Error 500") == ["can't", "log", "in", "error", "500"]
    assert tokenise("  ...") == []


def test_vocabulary_and_bag():
    vocabulary = build_vocabulary(["Login failed", "login ok"])
    assert vocabulary == ["failed", "login", "ok"]
    assert bag_of_words("login LOGIN error", vocabulary) == [0, 2, 0]


def test_inverse_document_frequency():
    texts = ["the login", "the refund"]
    assert inverse_document_frequency("the", texts) == 0.0
    assert inverse_document_frequency("refund", texts) == pytest.approx(0.6931, abs=1e-4)
    assert inverse_document_frequency("crash", texts) == 0.0


@pytest.fixture(scope="module")
def model():
    return clf.train(*clf.load_tickets())


@pytest.mark.parametrize("text, label", [
    ("I cannot log in to my account", "access"),
    ("please refund my payment", "billing"),
    ("THE APP CRASHES", "bug"),
    ("my pasword is wrong and my account is locked", "access"),
])
def test_clear_tickets(model, text, label):
    assert clf.classify(model, text)["label"] == label


@pytest.mark.parametrize("text", ["", "   ", "Bonjour tout le monde"])
def test_text_without_known_words_is_unknown(model, text):
    assert clf.has_known_words(model, text) is False
    assert clf.classify(model, text) == {"label": "unknown", "confidence": 0.0}


def test_low_confidence_is_unknown(model):
    assert clf.classify(model, "refund", min_confidence=1.1)["label"] == "unknown"


def test_long_text(model):
    result = clf.classify(model, "I cannot log in to my account. " * 2000)
    assert result["label"] == "access" and 0 < result["confidence"] <= 1


def test_wrong_type_is_rejected(model):
    with pytest.raises(TypeError):
        clf.classify(model, None)
