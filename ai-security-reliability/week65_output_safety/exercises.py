"""Week 65 exercises. Every input is text that a model generated.

Check your work:
    python -m pytest checks/test_week65.py
"""


def to_html(text):
    """Return the text as safe HTML: escape everything, then turn "\\n" into "<br>"."""
    raise NotImplementedError


def is_safe_link(url, allowed_hosts):
    """Return True only for an https link to one of the allowed hosts, exactly.

    "https://example.com.evil.test" is not "example.com". Reject a link that has a user
    name, such as "https://example.com@evil.test", and one that has spaces or control
    characters.
    """
    raise NotImplementedError


def to_csv_cell(text):
    """Return text that a spreadsheet will not run as a formula.

    If the first character that is not a space is = + - or @, put a single quote (') in
    front of the whole text.
    """
    raise NotImplementedError
