"""Week 46 assignment: ingest a folder of documents.

Run it from the rag-knowledge-assistant folder:
    python week46_ingestion/ingest.py corpus

Check your work:
    python -m pytest checks/test_week46.py
"""

import sys
from dataclasses import dataclass
from pathlib import Path

try:
    from week46_ingestion.exercises import clean_text, content_hash, html_to_text
except ModuleNotFoundError:  # when this file is run directly
    from exercises import clean_text, content_hash, html_to_text

SUPPORTED = (".md", ".txt", ".html")


@dataclass(frozen=True)
class Document:
    """One ingested document. source is the path inside the folder, with "/" separators."""

    source: str
    title: str
    text: str
    content_hash: str


def find_title(text, source):
    """Return the first Markdown heading ("# Title"), or the file name without its
    extension if there is no heading."""
    raise NotImplementedError


def read_document(path, source):
    """Read one file and return a Document with clean text.

    Raise ValueError, with a reason, if the type is not supported, the file is not
    valid UTF-8, or there is no text in it.
    """
    raise NotImplementedError


def ingest_folder(folder):
    """Read every file in the folder and its subfolders, in path order.

    Return (documents, failures). Each failure is {"source": ..., "reason": ...}.
    One bad file must not stop the others. A copy of an earlier document is a
    failure whose reason names the first source. A missing folder raises
    FileNotFoundError.
    """
    raise NotImplementedError


def main():
    documents, failures = ingest_folder(sys.argv[1] if len(sys.argv) > 1 else "corpus")
    for document in documents:
        print(f"OK    {document.source}: {document.title} ({len(document.text)} characters)")
    for failure in failures:
        print(f"FAIL  {failure['source']}: {failure['reason']}", file=sys.stderr)


if __name__ == "__main__":
    main()
