"""Week 65 assignment: safe handling of generated text in downstream systems.

Check your work:
    python -m pytest checks/test_week65.py
"""

import re

try:
    from week65_output_safety.exercises import is_safe_link, to_html
except ModuleNotFoundError:  # when this file is run directly
    from exercises import is_safe_link, to_html

ALLOWED_HOSTS = {"example.com", "docs.example.com"}
SORT_COLUMNS = {"name", "created"}
COMMANDS = {"status": {"api", "worker"}, "version": set()}


def render_answer(answer):
    """Return HTML for a generated answer that may have Markdown links, [label](url).

    Escape everything. A link that passes is_safe_link() becomes
    <a href="URL" rel="noopener noreferrer">LABEL</a>. For any other link, show only its
    label. Hint: build the result piece by piece with re.finditer().
    """
    raise NotImplementedError


def find_customers(db, generated):
    """Run a search that a model asked for, and return the matching names as a list.

    generated is {"name_contains": text, "sort_by": text}. The table is
    customers(name, created). Never put generated text into the SQL itself: pass the
    value as a parameter, and take the column from SORT_COLUMNS. Raise ValueError for
    another column, or a name that is not text. "%" and "_" in the name are ordinary
    characters.
    """
    raise NotImplementedError


def build_command(generated):
    """Turn generated text into a safe argument list, such as ["status", "api"].

    The text must be one command from COMMANDS, followed by exactly one of its allowed
    arguments, or by nothing if it has none. Raise ValueError for anything else. The
    result is a list, so that no shell ever reads it.
    """
    raise NotImplementedError
