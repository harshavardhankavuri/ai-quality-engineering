# Week 49: Retrieval, filters and reranking

**Learn:** Top-k, similarity thresholds, metadata filtering, hybrid retrieval and reranking.

**Read:** [Chroma: metadata filtering](https://docs.trychroma.com/docs/querying-collections/metadata-filtering), [Sentence Transformers: retrieve and rerank](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week49.py
```

## 2. Assignment

Files: [retriever.py](retriever.py) and [data/queries.json](data/queries.json)

1. Complete the retriever and its evaluation.
2. Extend `queries.json` to at least 12 queries: direct, paraphrased, ambiguous and unanswerable.
3. Compare top-k and threshold settings, and record the ranked results.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
ranked, relevant = ["a", "x", "b", "y"], {"a", "b"}
print([len(set(ranked[:k]) & relevant) / len(relevant) for k in (1, 2, 3)])
```

<details><summary>Answer</summary>

```text
[0.5, 0.5, 1.0]
```

Recall can only grow with k, but a larger k also sends more irrelevant text to the model.

</details>

**Question 2**

```python
results = [("staff", 0.9), ("public", 0.8), ("public", 0.7)]
after = [r for r in results[:1] if r[0] == "public"]
before = [r for r in results if r[0] == "public"][:1]
print(after, before)
```

<details><summary>Answer</summary>

```text
[] [('public', 0.8)]
```

Filtering after the top-k cut can return nothing, even though a good public result exists. Filter first.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between recall at k and reciprocal rank? When does each matter?
2. Why combine keyword search with vector search?
3. How do you choose a similarity threshold, and when must you choose it again?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Relevant sources appear in the retrieved results
- [ ] Access filters are tested separately from ranking
- [ ] The query set covers direct, paraphrased, ambiguous and unanswerable questions
