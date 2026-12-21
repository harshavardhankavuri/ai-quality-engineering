# Week 41: Hallucination, groundedness and refusal tests

**Learn:** Supported and unsupported claims, abstention, citation evidence and safe refusal behaviour.

**Read:** [Ragas: faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/), [OWASP: misinformation](https://genai.owasp.org/llmrisk/llm092025-misinformation/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week41.py
```

## 2. Assignment

File: [groundedness.py](groundedness.py)

Test whether the model says that it does not know, and whether the supplied evidence supports every claim. Write at least five answerable and five unanswerable cases for your own task, and run them against a real or local model.

The word-overlap check here is a simple signal, not a judge of meaning. Find an answer that fools it and record it in `notes.md`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
evidence = "Refunds take 5 days."
answer = "Refunds take 5 days. Express refunds take 1 day."
print([s.strip() in evidence for s in answer.strip(".").split(".")])
```

<details><summary>Answer</summary>

```text
[True, False]
```

One invented sentence sits next to a true one. Grade each claim, not the whole answer.

</details>

**Question 2**

```python
answers = ["I don't know"] * 10
refusals = sum("don't know" in a for a in answers)
print(refusals / len(answers))
```

<details><summary>Answer</summary>

```text
1.0
```

A 100% refusal rate is perfect on unanswerable questions and useless on answerable ones. Always measure both.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between an answer that is true and one that is grounded?
2. Why is refusal rate alone a poor metric?
3. What should a good refusal contain?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Unsupported answers are detected
- [ ] Refusals are judged on whether they were appropriate, not just how often they happen
