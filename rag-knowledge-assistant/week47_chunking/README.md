# Week 47: Chunking and metadata strategy

**Learn:** Fixed-size, overlapping, sentence and semantic chunking, chunk-size trade-offs and metadata filters.

**Read:** [LangChain: text splitters](https://docs.langchain.com/oss/python/integrations/splitters), [Chroma: chunking research](https://research.trychroma.com/evaluating-chunking)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week47.py
```

## 2. Assignment

File: [chunking.py](chunking.py)

Implement two chunking strategies and compare them on the corpus: the number of chunks, how many sentences are cut in half, and whether a small set of questions finds the right text. Choose one strategy and justify it with your numbers.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
text, size, overlap = "abcdefghij", 4, 1
print([text[i:i + size] for i in range(0, len(text), size - overlap)])
```

<details><summary>Answer</summary>

```text
['abcd', 'defg', 'ghij', 'j']
```

Each chunk repeats the last character of the one before. Note the leftover "j": it is already inside the previous chunk.

</details>

**Question 2**

```python
text = "Refunds take 5 days. Express costs 6 pounds."
print([text[i:i + 22] for i in range(0, len(text), 22)])
```

<details><summary>Answer</summary>

```text
['Refunds take 5 days. E', 'xpress costs 6 pounds.']
```

A fixed size cuts through sentences and can separate a fact from its subject.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What gets worse when chunks are too small? What gets worse when they are too large?
2. What problem does overlap solve, and what does it cost?
3. Which metadata should every chunk carry?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Two strategies are compared with evidence, and the choice is justified
- [ ] Metadata is preserved on every chunk
