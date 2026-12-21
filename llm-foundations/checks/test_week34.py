import httpx
import pytest

from week34_llm_api_client.exercises import join_stream, read_api_key, retry_delay
from week34_llm_api_client.llm_client import LLMClient, LLMError

OK = httpx.Response(200, json={"text": "Hi", "usage": {"input_tokens": 5, "output_tokens": 1}})


def test_read_api_key():
    assert read_api_key({"LLM_API_KEY": " k "}) == "k"
    for environment in ({}, {"LLM_API_KEY": "  "}):
        with pytest.raises(RuntimeError, match="LLM_API_KEY"):
            read_api_key(environment)


@pytest.mark.parametrize("attempt, retry_after, expected", [
    (0, None, 1), (3, None, 8), (9, None, 30), (0, "7", 7), (0, "999", 30), (1, "soon", 2), (0, "-5", 0),
])
def test_retry_delay(attempt, retry_after, expected):
    assert retry_delay(attempt, retry_after) == expected


def test_join_stream():
    events = [{"type": "text", "text": "Hel"}, {"type": "ping"}, {"type": "text", "text": "lo"}]
    assert join_stream(events + [{"type": "done"}]) == "Hello"
    with pytest.raises(ConnectionError):
        join_stream(events)


def make_client(*outcomes, **options):
    """A client whose calls give the outcomes in order. Returns (client, requests, waits)."""
    requests, waits, remaining = [], [], iter(outcomes)

    def handle(request):
        requests.append(request)
        outcome = next(remaining)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    client = LLMClient("http://llm.test", "s3cret-key", "demo-model",
                       transport=httpx.MockTransport(handle), sleep=waits.append, **options)
    return client, requests, waits


def test_success():
    client, requests, waits = make_client(OK)
    result = client.generate("Say hi", max_tokens=9)
    assert (result.text, result.input_tokens, result.output_tokens, result.attempts) == ("Hi", 5, 1, 1)
    sent = httpx.Response(200, content=requests[0].content).json()
    assert sent == {"model": "demo-model", "prompt": "Say hi", "max_tokens": 9}
    assert waits == []


def test_retries_then_succeeds():
    limited = httpx.Response(429, headers={"Retry-After": "4"}, json={"error": "slow down"})
    client, requests, waits = make_client(limited, httpx.ReadTimeout("slow"), OK)
    assert client.generate("q").attempts == 3
    assert waits == [4, 2]


@pytest.mark.parametrize("outcome, kind", [
    (lambda: httpx.Response(503), "server"), (lambda: httpx.Response(429), "rate_limit"),
    (lambda: httpx.ReadTimeout("slow"), "timeout"), (lambda: httpx.ConnectError("down"), "connection"),
])
def test_retries_are_bounded(outcome, kind):
    client, requests, waits = make_client(*[outcome() for _ in range(5)], max_attempts=2)
    with pytest.raises(LLMError) as caught:
        client.generate("q")
    assert caught.value.kind == kind
    assert len(requests) == 2 and len(waits) == 1


@pytest.mark.parametrize("response, kind", [
    (httpx.Response(401, json={"error": "bad key"}), "auth"), (httpx.Response(400), "request"),
    (httpx.Response(200, text="<html>"), "bad_response"), (httpx.Response(200, json={"text": "x"}), "bad_response"),
    (httpx.Response(200, json=[]), "bad_response"),
])
def test_permanent_errors_are_not_retried(response, kind):
    client, requests, waits = make_client(response)
    with pytest.raises(LLMError) as caught:
        client.generate("q")
    assert caught.value.kind == kind
    assert len(requests) == 1 and waits == []
    assert "s3cret-key" not in str(caught.value)
