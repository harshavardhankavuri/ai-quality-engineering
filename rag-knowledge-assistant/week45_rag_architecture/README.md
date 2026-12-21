# Week 45: RAG architecture and use cases

**Learn:** The RAG pipeline, when retrieval helps, when it does not, and the difference between model knowledge and retrieved evidence.

**Read:** [LangChain: retrieval](https://docs.langchain.com/oss/python/langchain/retrieval), [RAG (original paper)](https://arxiv.org/abs/2005.11401)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week45.py
```

## 2. Assignment

File: [architecture.md](architecture.md)

Draw an end-to-end architecture for the Northwind policy assistant. Mark the trust boundaries and the failure points, then complete the risk register.

The exercises build a very small RAG pipeline, so that the diagram describes something real.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
question = "How long do refunds take?"
documents = {"returns": "Refunds are paid within 5 days.", "support": "How long is the phone queue?"}
words = set(question.lower().strip("?").split())
print({k: len(words & set(v.lower().strip(".?").split())) for k, v in documents.items()})
```

<details><summary>Answer</summary>

```text
{'returns': 1, 'support': 2}
```

Keyword overlap prefers the wrong document, because "how" and "long" match. Good answers need good retrieval first.

</details>

**Question 2**

```python
retrieval, generation = 0.8, 0.9
print(round(retrieval * generation, 2))
```

<details><summary>Answer</summary>

```text
0.72
```

If the stages fail independently, the whole pipeline is right about 72% of the time. Measure each stage, not only the final answer.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. When does retrieval help, and when would a plain database query be better?
2. How would you tell whether an answer came from the model's own knowledge or from the evidence?
3. Where are the trust boundaries in your diagram?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The diagram includes ingestion, index, retrieval, prompt and context, generation and response
- [ ] Trust boundaries and failure points are marked
- [ ] Each risk in the register has a test that would detect it
