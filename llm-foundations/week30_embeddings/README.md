# Week 30: Embeddings and semantic similarity

**Learn:** Vector representations, cosine similarity, semantic search and the limits of similarity scores.

**Read:** [Sentence Transformers: semantic similarity](https://www.sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html), [Google: embeddings](https://developers.google.com/machine-learning/crash-course/embeddings)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week30.py
```

## 2. Assignment

File: [similarity.py](similarity.py)

Compare related, unrelated and misleadingly similar sentences. The file includes a simple word-count embedding that works offline. Then repeat the comparison with a real embedding model, such as a local `sentence-transformers` model, and record both scores.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
a, b = "the test passed".split(), "the test failed".split()
print(len(set(a) & set(b)) / len(set(a) | set(b)))
```

<details><summary>Answer</summary>

```text
0.5
```

Two opposite statements share half of their words. Similar does not mean the same, and it never means true.

</details>

**Question 2**

```python
import math
a, b = [1, 2], [10, 20]
cosine = sum(x * y for x, y in zip(a, b)) / (math.hypot(*a) * math.hypot(*b))
print(round(cosine, 4))
```

<details><summary>Answer</summary>

```text
1.0
```

Cosine similarity compares direction and ignores length.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What does an embedding represent?
2. Why is a high similarity score not proof that a statement is true?
3. Why must you not compare vectors that came from two different embedding models?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The experiment includes misleadingly similar sentences
- [ ] I can explain what an embedding represents and what it cannot prove
