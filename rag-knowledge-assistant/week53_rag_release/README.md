# Week 53: RAG regression, operations and release

**Learn:** Index versioning, corpus changes, retrieval drift, latency breakdown, cache effects and evaluation in CI.

**Read:** [GitHub Actions: workflow triggers](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [Ragas: experiments](https://docs.ragas.io/en/stable/concepts/experimentation/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week53.py
```

## 2. Assignment

File: [release_check.py](release_check.py)

Automate ingestion and evaluation. Add corpus version metadata, retrieval and answer regression tests, a latency budget and a release report. In your CI workflow, use a `paths` filter so that a change to the corpus starts an evaluation.

This completes [Project 3A](../project/README.md).

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
stages = {"retrieval": 120, "generation": 1900, "validation": 15}
total = sum(stages.values())
print({name: f"{value / total:.0%}" for name, value in stages.items()})
```

<details><summary>Answer</summary>

```text
{'retrieval': '6%', 'generation': '93%', 'validation': '1%'}
```

Making retrieval twice as fast would save only about 3% here. Break down the latency before you optimise.

</details>

**Question 2**

```python
import time
def timed(cached):
    return 5 if cached else 900
runs = [timed(i > 0) for i in range(10)]
print(sum(runs) / len(runs), runs[0])
```

<details><summary>Answer</summary>

```text
94.5 900
```

Nine cached answers hide the real cost of the first request. Report cached and uncached latency separately.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Which changes should trigger a full re-evaluation?
2. The corpus changed and 5 expected answers are now wrong. Is that a regression?
3. How do you find which stage caused a slower or worse answer?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] A corpus change triggers re-evaluation
- [ ] Failures identify the pipeline stage
- [ ] The demo is reproducible
- [ ] The evaluation suite has 100 cases, or a justified smaller set with a growth plan
