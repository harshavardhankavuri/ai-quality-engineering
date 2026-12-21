import pytest

from assessment.broken_llm_tools import (
    build_messages,
    call_with_retry,
    cosine,
    estimate_cost,
    fits_context,
    parse_reply,
)


def test_estimate_cost():
    assert estimate_cost(1_000_000, 500_000, 1.0, 4.0) == 3.0


def test_cosine():
    assert cosine([3, 4], [6, 8]) == pytest.approx(1.0)


@pytest.mark.parametrize("tokens, reply, expected", [(900, 100, True), (901, 100, False), (1000, 0, True)])
def test_fits_context(tokens, reply, expected):
    assert fits_context(tokens, reply, 1000) is expected


def test_build_messages():
    history = [{"role": "user", "content": "Hi"}]
    roles = [message["role"] for message in build_messages("s", history, "q")]
    assert roles == ["system", "user", "user"]
    assert len(history) == 1


@pytest.mark.parametrize("text", ["not json", "[1]"])
def test_parse_reply_rejects(text):
    with pytest.raises(ValueError):
        parse_reply(text)


def test_parse_reply():
    assert parse_reply('{"a": 1}') == {"a": 1}


def test_call_with_retry():
    waits = []

    def call():
        raise TimeoutError

    with pytest.raises(TimeoutError):
        call_with_retry(call, 4, waits.append)
    assert waits == [1, 2, 4]
