"""Week 32 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week32.py
"""


def find_variables(template):
    """Return the sorted variable names in a template such as "Hi {name}".

    Hint: string.Formatter().parse().
    """
    raise NotImplementedError


def render(template, **values):
    """Fill the template. Raise ValueError that names every missing or unused value.

    An unused value usually means a typing mistake, so reject it.
    """
    raise NotImplementedError


def build_messages(system, examples, user):
    """Return a list of chat messages: system, then each example, then the user.

    Each message is {"role": ..., "content": ...}. examples is a list of
    (input, ideal answer) pairs. Each becomes a "user" and an "assistant" message.
    """
    raise NotImplementedError
