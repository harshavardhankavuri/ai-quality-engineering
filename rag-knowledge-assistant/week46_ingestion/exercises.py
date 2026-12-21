"""Week 46 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week46.py
"""

from html.parser import HTMLParser


def clean_text(text):
    """Tidy extracted text.

    Remove outer spaces from every line, collapse repeated spaces, and allow at most
    one blank line between paragraphs. Remove blank lines at the start and end.
    """
    raise NotImplementedError


def content_hash(text):
    """Return a SHA-256 hex digest that ignores case and differences in spacing."""
    raise NotImplementedError


class TextExtractor(HTMLParser):
    """Collects visible text from HTML. Ignores everything inside script and style tags."""

    def __init__(self):
        super().__init__()
        self.parts = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        """Called for each opening tag."""
        raise NotImplementedError

    def handle_endtag(self, tag):
        """Called for each closing tag."""
        raise NotImplementedError

    def handle_data(self, data):
        """Called for each piece of text. Add visible text to self.parts."""
        raise NotImplementedError


def html_to_text(html):
    """Return the visible text of an HTML document, one piece per line."""
    raise NotImplementedError
