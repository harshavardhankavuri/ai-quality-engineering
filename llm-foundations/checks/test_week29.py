import pytest

from week29_tokenisation.exercises import fit_to_budget, merge_pair, most_common_pair
from week29_tokenisation.tokeniser import build_vocabulary, encode, tokenise, train


def test_most_common_pair():
    assert most_common_pair(list("xabab")) == ("a", "b")
    assert most_common_pair(list("abcd")) == ("a", "b")
    assert most_common_pair(["a"]) is None


def test_merge_pair():
    tokens = ["a", "b", "c", "a", "b"]
    assert merge_pair(tokens, ("a", "b")) == ["ab", "c", "ab"]
    assert merge_pair(["a", "a", "a"], ("a", "a")) == ["aa", "a"]
    assert len(tokens) == 5


@pytest.mark.parametrize("budget, expected", [(0, []), (3, ["aa"]), (5, ["aa", "bbb"]), (99, ["aa", "bbb", "c"])])
def test_fit_to_budget(budget, expected):
    assert fit_to_budget(["aa", "bbb", "c"], len, budget) == expected


def test_train_learns_in_order_and_stops():
    assert train("ababab", 1) == [("a", "b")]
    assert train("ababab", 10)[0] == ("a", "b")
    assert train("abcd", 10) == []


def test_tokenise_loses_nothing():
    text = "the test, the tests"
    learned = train(text, 10)
    assert "".join(tokenise("the contest", learned)) == "the contest"
    assert len(tokenise(text, learned)) < len(text)


def test_familiar_text_needs_fewer_tokens():
    learned = train("the test passed. " * 5, 30)
    assert len(tokenise("the test passed", learned)) < len(tokenise("xyz 12345 qwrtz", learned))


def test_vocabulary_and_encode():
    learned = [("a", "b")]
    vocabulary = build_vocabulary("babab", learned)
    assert vocabulary == {"a": 0, "b": 1, "ab": 2}
    assert encode("abba?", learned, vocabulary) == [2, 1, 0, -1]
