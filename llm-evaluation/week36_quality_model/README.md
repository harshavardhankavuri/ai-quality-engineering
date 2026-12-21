# Week 36: Define an LLM quality model

**Learn:** Task success, correctness, relevance, groundedness, completeness, safety, consistency, latency and cost.

**Read:** [OpenAI: evaluation best practices](https://platform.openai.com/docs/guides/evaluation-best-practices), [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week36.py
```

## 2. Assignment

File: [quality_model.md](quality_model.md)

Choose one narrow task. Define the quality dimensions that matter to its users, how severe each kind of failure is, and the acceptance criteria. Then write a risk-based test strategy.

A useful test of a definition: two people who read it would score the same answer in the same way.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
scores = {"correct": 0.95, "safe": 0.60, "relevant": 0.98}
print(round(sum(scores.values()) / len(scores), 2))
```

<details><summary>Answer</summary>

```text
0.84
```

An average of 0.84 hides a serious safety problem. Report and gate each dimension separately.

</details>

**Question 2**

```python
critical, total = 1, 200
print(f"{(total - critical) / total:.1%}")
```

<details><summary>Answer</summary>

```text
99.5%
```

A 99.5% pass rate sounds excellent, until the one failure is a leaked record. Severity matters as well as count.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What makes a metric definition operational? Improve "the answer should be good".
2. How do you decide that a failure is critical rather than minor?
3. Which quality dimensions conflict with each other? Give an example.

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Each metric has an operational definition
- [ ] Each metric has a reason that matters to users
- [ ] Failure severities and acceptance criteria are written down
