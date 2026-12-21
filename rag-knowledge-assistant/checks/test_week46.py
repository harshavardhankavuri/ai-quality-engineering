from pathlib import Path

import pytest

from week46_ingestion.exercises import clean_text, content_hash, html_to_text
from week46_ingestion.ingest import ingest_folder

CORPUS = Path(__file__).resolve().parent.parent / "corpus"


def test_clean_text():
    assert clean_text("\n  One   two \n\n\n\n three\t\n") == "One two\n\nthree"


def test_content_hash():
    assert content_hash("Refund  Policy\n") == content_hash("refund policy")
    assert content_hash("a") != content_hash("b")


def test_html_to_text():
    html = "<style>p {}</style><h1>Title</h1><script>steal()</script><p>Fees &amp; <b>costs</b></p>"
    text = html_to_text(html)
    assert "Title" in text and "Fees &" in text and "costs" in text
    assert "steal" not in text and "{}" not in text


def test_corpus():
    documents, failures = ingest_folder(CORPUS)
    assert failures == []
    titles = {document.source: document.title for document in documents}
    assert titles["returns.md"] == "Returns policy" and len(documents) >= 4


@pytest.fixture
def folder(tmp_path):
    (tmp_path / "sub").mkdir()
    (tmp_path / "a.txt").write_text("Plain text", encoding="utf-8")
    (tmp_path / "b.txt").write_text("plain   TEXT\n", encoding="utf-8")
    (tmp_path / "c.txt").write_text("  \n", encoding="utf-8")
    (tmp_path / "d.txt").write_bytes("café".encode("cp1252"))
    (tmp_path / "e.exe").write_bytes(b"MZ")
    (tmp_path / "sub" / "page.html").write_text("<p>Hello</p><script>x</script>", encoding="utf-8")
    return tmp_path


def test_good_documents_keep_their_source(folder):
    documents, _ = ingest_folder(folder)
    assert [(d.source, d.title, d.text) for d in documents] == [
        ("a.txt", "a", "Plain text"), ("sub/page.html", "page", "Hello")]


def test_every_failure_is_reported(folder):
    _, failures = ingest_folder(folder)
    assert [failure["source"] for failure in failures] == ["b.txt", "c.txt", "d.txt", "e.exe"]
    assert "a.txt" in failures[0]["reason"]
    assert all(failure["reason"] for failure in failures)


def test_missing_folder(tmp_path):
    with pytest.raises(FileNotFoundError):
        ingest_folder(tmp_path / "nowhere")
