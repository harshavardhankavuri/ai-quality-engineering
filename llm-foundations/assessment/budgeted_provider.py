"""Phase 4 assessment, part C: build something new.

Repeated experiments can be slow and expensive. Wrap any provider so that it never
pays twice for the same call and never exceeds a budget.

A provider has complete(prompt, **settings), which returns
{"text": ..., "input_tokens": ..., "output_tokens": ...}.

Check your work:
    python -m pytest checks/test_assessment_c.py
"""


class BudgetExceeded(Exception):
    """Raised instead of making a call that could exceed the budget."""


def cache_key(prompt, settings):
    """Return the same text for the same prompt and settings, in any settings order."""
    raise NotImplementedError


class BudgetedProvider:
    """Wraps a provider with a cache and a total token budget."""

    def __init__(self, provider, token_budget):
        """Start with an empty cache and no tokens used."""
        raise NotImplementedError

    def complete(self, prompt, max_output_tokens, **settings):
        """Return the provider's reply, or a cached copy of it.

        - The same prompt, max_output_tokens and settings return the cached reply,
          even when the budget is spent.
        - Before a new call, estimate its largest size as len(prompt) // 4 + 1 +
          max_output_tokens. If that does not fit in the remaining budget, raise
          BudgetExceeded and do not call the provider.
        - Pass max_output_tokens and the settings on to the provider.
        - After a call, count the tokens that were really used.
        - If the provider raises, count an error, cache nothing and let it raise.
        - Changing a returned reply must not change the cache.
        """
        raise NotImplementedError

    def report(self):
        """Return {"calls", "cache_hits", "errors", "tokens_used"}.

        calls counts every request sent to the provider, including failed ones.
        """
        raise NotImplementedError
