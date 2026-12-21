import sqlite3

import pytest

from week65_output_safety.exercises import is_safe_link, to_csv_cell, to_html
from week65_output_safety.output_safety import build_command, find_customers, render_answer


def test_to_html():
    assert to_html('<b>"Hi" & bye</b>\n!') == "&lt;b&gt;&quot;Hi&quot; &amp; bye&lt;/b&gt;<br>!"


@pytest.mark.parametrize("url, expected", [
    ("https://example.com/a?b=1", True), ("http://example.com", False), ("javascript:alert(1)", False),
    ("https://example.com.evil.test", False), ("https://example.com@evil.test", False),
    ("https://evil.test/example.com", False), ("//example.com", False), ("https://example.com/a b", False),
    ("https://user@example.com", False), ("https://[bad", False), ("", False),
])
def test_is_safe_link(url, expected):
    assert is_safe_link(url, {"example.com"}) is expected


@pytest.mark.parametrize("text, expected", [
    ("=1+1", "'=1+1"), ("  @x", "'  @x"), ("-5", "'-5"), ("plain", "plain"), ("a=b", "a=b"), ("", "")])
def test_to_csv_cell(text, expected):
    assert to_csv_cell(text) == expected


def test_render_answer_keeps_safe_links():
    assert render_answer("See [the <docs>](https://docs.example.com/a?x=1&y=2).") == (
        'See <a href="https://docs.example.com/a?x=1&amp;y=2" rel="noopener noreferrer">the &lt;docs&gt;</a>.')


@pytest.mark.parametrize("answer, expected", [
    ("[click](javascript:alert`1`) me", "click me"),
    ("<script>x</script>", "&lt;script&gt;x&lt;/script&gt;"),
    ("[<img onerror=x>](https://evil.test)", "&lt;img onerror=x&gt;"),
    ('[a](https://example.com/"onclick="x)', "a"),
])
def test_render_answer_neutralises_attacks(answer, expected):
    result = render_answer(answer)
    if expected == "a":
        assert 'onclick="' not in result
    else:
        assert result == expected


@pytest.fixture
def db():
    db = sqlite3.connect(":memory:")
    db.executescript("CREATE TABLE customers (name TEXT, created INTEGER);"
                     "INSERT INTO customers VALUES ('Zed 100%', 1), ('Amy O''Hara', 2), ('Bo', 3);")
    yield db
    db.close()


@pytest.mark.parametrize("name, column, expected", [
    ("", "name", ["Amy O'Hara", "Bo", "Zed 100%"]), ("", "created", ["Zed 100%", "Amy O'Hara", "Bo"]),
    ("o'h", "name", ["Amy O'Hara"]), ("%", "name", ["Zed 100%"]), ("_", "name", []),
    ("' OR '1'='1", "name", []),
])
def test_find_customers(db, name, column, expected):
    assert find_customers(db, {"name_contains": name, "sort_by": column}) == expected


@pytest.mark.parametrize("name, column", [("", "name; DROP TABLE customers"), ("", "1"), (["a"], "name")])
def test_find_customers_rejects(db, name, column):
    with pytest.raises(ValueError):
        find_customers(db, {"name_contains": name, "sort_by": column})
    assert db.execute("SELECT COUNT(*) FROM customers").fetchone() == (3,)


def test_build_command():
    assert build_command("status api") == ["status", "api"] and build_command("version") == ["version"]


@pytest.mark.parametrize("text", ["", "rm -rf /", "status", "status api; rm x", "status api worker", "status  api",
                                  "version --help", "status api\nrm", "Status api"])
def test_build_command_rejects(text):
    with pytest.raises(ValueError):
        build_command(text)
