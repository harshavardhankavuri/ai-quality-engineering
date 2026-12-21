# Week 51: RAG evaluation with Ragas

**Learn:** Context precision and recall, faithfulness, answer relevancy, reference-based evaluation and the assumptions behind each metric.

**Read:** [Ragas: available metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/), [Ragas: evaluate a RAG system](https://docs.ragas.io/en/stable/getstarted/rag_eval/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week51.py
```

## 2. Assignment

Files: [rag_eval.py](rag_eval.py) and [error_taxonomy.md](error_taxonomy.md)

1. Calculate the metrics by hand from labels, so that you know what they mean.
2. Create an evaluation dataset with questions, reference answers and reference contexts.
3. Run Ragas on it. Most of its metrics call a model, so set a cost limit and start with 10 cases.
4. Read the lowest-scoring examples yourself and classify each error.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
claims = {"Refunds take 5 days": True, "Refunds go to your card": True, "Refunds are always approved": False}
print(round(sum(claims.values()) / len(claims), 2))
```

<details><summary>Answer</summary>

```text
0.67
```

Faithfulness is the share of claims that the context supports. It says nothing about whether the question was answered.

</details>

**Question 2**

```python
context_supports_answer, context_is_correct = True, False
print("faithful:", context_supports_answer, "| correct:", context_supports_answer and context_is_correct)
```

<details><summary>Answer</summary>

```text
faithful: True | correct: False
```

An answer can be faithful to an outdated document and still be wrong.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Which metric points to retrieval, and which points to generation?
2. What does Ragas assume when a model extracts and checks the claims?
3. Faithfulness is 1.0 and the user is unhappy. What could have happened?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Metrics are treated as signals, not as truth
- [ ] A human-reviewed sample checks the automated scores
- [ ] The report includes an error taxonomy
