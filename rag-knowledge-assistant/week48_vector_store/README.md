# Week 48: Embeddings and vector storage

**Learn:** Choosing an embedding model, dimensions, vector stores, persistence, cosine and dot-product distance, and index updates.

**Read:** [Chroma: getting started](https://docs.trychroma.com/docs/overview/getting-started), [Sentence Transformers: quickstart](https://www.sbert.net/docs/quickstart.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week48.py
```

## 2. Assignment

File: [vector_store.py](vector_store.py)

Build a small persistent vector store in SQLite, with insert, update, delete, search and reload. Then build the same index in Chroma or another store with a real embedding model, and compare the search results.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
a, b = [3, 4], [6, 8]
print(sum(x * y for x, y in zip(a, b)), sum(x * y for x, y in zip(a, a)))
```

<details><summary>Answer</summary>

```text
50 25
```

The dot product favours longer vectors, even in the same direction. Scale vectors to length 1 and it equals cosine similarity.

</details>

**Question 2**

```python
index = {}
for chunk_id, text in [("r#0", "30 days"), ("r#0", "60 days")]:
    index[chunk_id] = text
print(index)
```

<details><summary>Answer</summary>

```text
{'r#0': '60 days'}
```

A stable ID turns a second ingestion into an update. With random IDs, the old "30 days" would stay searchable.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why store the embedding model name and version with the index?
2. What happens to old chunks when a document becomes shorter?
3. When would you choose a managed vector database over a local one?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The index can be recreated with one command
- [ ] The embedding model and version are stored with it
- [ ] Ingesting the same document twice does not create duplicates
