import pytest

from week28_nlp_to_genai.exercises import count_next_words, generate, next_word_probabilities


def test_count_next_words():
    assert count_next_words("A b a b a c") == {"a": {"b": 2, "c": 1}, "b": {"a": 2}}
    assert count_next_words("alone") == {}


def test_next_word_probabilities():
    model = {"a": {"b": 3, "c": 1}}
    assert next_word_probabilities(model, "a") == {"b": 0.75, "c": 0.25}
    assert next_word_probabilities(model, "z") == {}


def test_generate_follows_the_most_likely_path():
    model = count_next_words("the test passed the test failed the test passed")
    assert generate(model, "the", 3) == "the test passed"


@pytest.mark.parametrize("start, limit, expected", [("c", 5, "c"), ("a", 1, "a"), ("a", 5, "a b a b a")])
def test_generate_stops(start, limit, expected):
    assert generate({"a": {"d": 1, "b": 1}, "b": {"a": 1}}, start, limit) == expected
