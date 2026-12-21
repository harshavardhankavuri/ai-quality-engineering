import pytest

from assessment.budgeted_provider import BudgetedProvider, BudgetExceeded, cache_key


class Fake:
    def __init__(self, fail=False):
        self.fail = fail
        self.seen = []

    def complete(self, prompt, **settings):
        self.seen.append((prompt, settings))
        if self.fail:
            raise TimeoutError
        return {"text": f"reply {len(self.seen)}", "input_tokens": 10, "output_tokens": 5}


def test_cache_key():
    assert cache_key("p", {"a": 1, "b": 2}) == cache_key("p", {"b": 2, "a": 1})
    assert len({cache_key("p", {}), cache_key("q", {}), cache_key("p", {"a": 1})}) == 3


def test_repeated_call_uses_the_cache():
    fake = Fake()
    provider = BudgetedProvider(fake, 1000)
    first = provider.complete("p", 20, temperature=0)
    first["text"] = "changed by the caller"
    assert provider.complete("p", 20, temperature=0)["text"] == "reply 1"
    assert fake.seen == [("p", {"max_output_tokens": 20, "temperature": 0})]
    assert provider.report() == {"calls": 1, "cache_hits": 1, "errors": 0, "tokens_used": 15}


def test_different_settings_are_different_calls():
    fake = Fake()
    provider = BudgetedProvider(fake, 1000)
    provider.complete("p", 20, temperature=0)
    provider.complete("p", 20, temperature=1)
    provider.complete("p", 21, temperature=1)
    assert len(fake.seen) == 3


def test_budget_blocks_before_the_call():
    fake = Fake()
    provider = BudgetedProvider(fake, 40)
    provider.complete("p", 39)
    provider.complete("q", 24)
    with pytest.raises(BudgetExceeded):
        provider.complete("r", 10)
    assert len(fake.seen) == 2
    assert provider.complete("p", 39)["text"] == "reply 1"


def test_errors_are_counted_and_not_cached():
    fake = Fake(fail=True)
    provider = BudgetedProvider(fake, 1000)
    with pytest.raises(TimeoutError):
        provider.complete("p", 20)
    fake.fail = False
    assert provider.complete("p", 20)["text"] == "reply 2"
    assert provider.report() == {"calls": 2, "cache_hits": 0, "errors": 1, "tokens_used": 15}
