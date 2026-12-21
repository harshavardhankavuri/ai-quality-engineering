import pytest

from week48_vector_store.exercises import nearest, normalise, plan_update
from week48_vector_store.vector_store import VectorStore


def test_normalise():
    assert normalise([3, 4]) == pytest.approx([0.6, 0.8])
    with pytest.raises(ValueError):
        normalise([0, 0])


def test_nearest():
    vectors = {"b": [2, 0], "a": [1, 0], "c": [0, 9]}
    result = nearest([5, 0], vectors, 2)
    assert [name for name, _ in result] == ["a", "b"]
    assert result[0][1] == pytest.approx(1.0)


def test_plan_update():
    assert plan_update({"a": 1, "b": 1, "c": 1}, {"a": 1, "b": 2, "d": 1}) == {
        "add": ["d"], "update": ["b"], "delete": ["c"]}


class FakeEmbedder:
    """Counts a few words. The final 1 avoids zero vectors."""

    def __init__(self, name="fake-v1"):
        self.name = name
        self.broken = False

    def embed(self, texts):
        if self.broken:
            raise ConnectionError("embedding service is down")
        return [[text.lower().count(word) for word in ("refund", "delivery", "phone")] + [1] for text in texts]


def chunk(source, position, text):
    return {"id": f"{source}#{position}", "source": source, "text": text}


RETURNS = [chunk("returns", 0, "Refund in 5 days"), chunk("returns", 1, "Refund refund to your card")]


@pytest.fixture
def store(tmp_path):
    store = VectorStore(tmp_path / "index.db", FakeEmbedder())
    store.replace_source("returns", RETURNS)
    store.replace_source("delivery", [chunk("delivery", 0, "Delivery takes 3 days")])
    yield store
    store.close()


def test_search(store):
    results = store.search("When is delivery?", top_k=2)
    assert len(results) == 2
    assert results[0]["id"] == "delivery#0" and results[0]["source"] == "delivery"
    assert results[0]["score"] == pytest.approx(1.0) and results[0]["score"] > results[1]["score"]


def test_same_document_twice(store):
    store.replace_source("returns", RETURNS)
    assert store.count() == 3


def test_shorter_document_leaves_nothing_behind(store):
    store.replace_source("returns", [chunk("returns", 0, "Refund in 9 days")])
    assert store.count() == 2
    assert store.search("refund", 1)[0]["text"] == "Refund in 9 days"


def test_failed_embedding_keeps_old_chunks(store):
    store.embedder.broken = True
    with pytest.raises(ConnectionError):
        store.replace_source("returns", RETURNS[:1])
    assert store.count() == 3


def test_delete_source(store):
    assert store.delete_source("returns") == 2
    assert store.delete_source("returns") == 0
    assert {result["source"] for result in store.search("refund", 9)} == {"delivery"}


def test_reload_and_model_check(tmp_path):
    path = tmp_path / "index.db"
    store = VectorStore(path, FakeEmbedder())
    store.replace_source("returns", RETURNS)
    store.close()
    again = VectorStore(path, FakeEmbedder())
    assert again.count() == 2
    again.close()
    with pytest.raises(ValueError, match="fake-v1.*fake-v2|fake-v2.*fake-v1"):
        VectorStore(path, FakeEmbedder("fake-v2"))


def test_empty_store(tmp_path):
    store = VectorStore(tmp_path / "empty.db", FakeEmbedder())
    assert store.search("refund") == []
    store.close()
