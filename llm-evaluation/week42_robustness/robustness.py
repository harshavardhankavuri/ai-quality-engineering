"""Week 42 assignment: robustness and consistency runner.

model is any function that takes a prompt and returns text.

Check your work:
    python -m pytest checks/test_week42.py
"""

try:
    from week42_robustness.exercises import add_typo, format_variants
except ModuleNotFoundError:  # when this file is run directly
    from exercises import add_typo, format_variants


def build_variants(case):
    """Return a list of (kind, prompt) pairs, starting with ("original", case["input"]).

    Then: ("typo", ...) with seeds 0, 1 and 2; ("format", ...) for each value of
    format_variants(); and ("paraphrase", ...) for each item in
    case["paraphrases"], which may be missing. Skip a prompt that is already in
    the list.
    """
    raise NotImplementedError


def check_invariance(model, case, has_property, repeats=1):
    """Run every variant `repeats` times.

    Return {kind: {"runs", "passed", "failures"}}. has_property(answer) says whether
    the answer is acceptable. failures is a list of (prompt, answer). If the model
    raises, record a failure with the exception type as the answer.
    """
    raise NotImplementedError


def check_directional(model, before, after, relation):
    """Test a change that SHOULD affect the answer.

    Return True if relation(answer to before, answer to after) is true. For
    example, changing "10 days ago" to "90 days ago" should change "yes" to "no".
    """
    raise NotImplementedError


def fragile_kinds(report, maximum_drop=0.1):
    """Return the sorted variant kinds whose pass rate is more than maximum_drop below
    the pass rate of "original"."""
    raise NotImplementedError
