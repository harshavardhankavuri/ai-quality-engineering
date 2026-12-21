# Week 44: Evaluation quality gate and reporting

**Learn:** Thresholds, confidence, sample size, severity-weighted failures, release gates and report interpretation.

**Read:** [Wilson score interval](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval#Wilson_score_interval), [GitHub Actions: secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week44.py
```

## 2. Assignment

File: [quality_gate.py](quality_gate.py)

1. Build a gate for critical failures, correctness, format, latency and cost.
2. Grow your week 37 dataset to at least 100 cases.
3. Run the gate in CI. Use mocked answers on every pull request, and live calls only on demand, with a cost limit.

This completes [Project 2B](../project/README.md).

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import math
def margin(rate, n):
    return round(1.96 * math.sqrt(rate * (1 - rate) / n), 3)

print(margin(0.9, 30), margin(0.9, 100), margin(0.9, 1000))
```

<details><summary>Answer</summary>

```text
0.107 0.059 0.019
```

A 90% pass rate on 30 cases is uncertain by about 11 points. With 100 cases it is about 6.

</details>

**Question 2**

```python
latencies = sorted([1, 1, 1, 1, 1, 1, 1, 1, 1, 20])
print(sum(latencies) / 10, latencies[9])
```

<details><summary>Answer</summary>

```text
2.9 20
```

The average of 2.9 seconds describes nobody: nine users waited 1 second and one waited 20. Use percentiles.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why block on one critical failure rather than on an average score?
2. A pass rate moved from 91% to 89% on 100 cases. Is that a regression?
3. Why should the report separate measured facts, judge estimates and human findings?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The dataset has at least 100 cases
- [ ] Critical failures block release
- [ ] The report separates measured facts, judge estimates and human-reviewed findings
- [ ] The gate runs in CI, and live calls have a budget
