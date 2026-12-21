"""Week 48 assignment: a small persistent vector store in SQLite.

An embedder is any object with .name (the model and version, as text) and
.embed(texts), which returns one vector per text.

Check your work:
    python -m pytest checks/test_week48.py
"""

import json
import sqlite3

try:
    from week48_vector_store.exercises import nearest
except ModuleNotFoundError:  # when this file is run directly
    from exercises import nearest


class VectorStore:
    """Stores chunks with their vectors. Each chunk is {"id", "source", "text"}."""

    def __init__(self, path, embedder):
        """Open or create the store at path.

        Save embedder.name in a new store. If an existing store was built with a
        different name, raise ValueError that includes both names: vectors from
        different models cannot be compared.

        Suggested tables:
            settings(key TEXT PRIMARY KEY, value TEXT)
            chunks(id TEXT PRIMARY KEY, source TEXT, text TEXT, vector TEXT)
        """
        raise NotImplementedError

    def close(self):
        self._db.close()

    def count(self):
        """Return the number of stored chunks."""
        raise NotImplementedError

    def replace_source(self, source, chunks):
        """Make these chunks the only ones stored for this source, in one transaction.

        Old chunks must not remain when a document becomes shorter. If embedding
        fails, the old chunks must still be there. An empty list removes the source.
        """
        raise NotImplementedError

    def delete_source(self, source):
        """Remove every chunk of a source. Return how many were removed."""
        raise NotImplementedError

    def search(self, query, top_k=3):
        """Return up to top_k of {"id", "source", "text", "score"}, best first."""
        raise NotImplementedError
