# Week 42: Robustness, consistency and metamorphic testing

**Learn:** Paraphrase tests, repeated-run variance, perturbations, metamorphic relations and boundary prompts.

**Read:** [CheckList: behavioural testing of NLP models (paper)](https://arxiv.org/abs/2005.04118), [Metamorphic testing](https://en.wikipedia.org/wiki/Metamorphic_testing)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week42.py
```

## 2. Assignment

File: [robustness.py](robustness.py)

Create typo and formatting variants automatically, and write paraphrases by hand. Repeat selected cases, then compare the semantic outcome, required facts and failure rate. Compare **properties** of the answers, never the exact wording.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
answers = ["It is 30 days.", "You have 30 days.", "30 days"]
print(len(set(answers)), all("30 days" in a for a in answers))
```

<details><summary>Answer</summary>

```text
3 True
```

Three different texts share one correct property. An exact-match consistency test would wrongly fail.

</details>

**Question 2**

```python
p = 0.9
print(round(p ** 10, 2))
```

<details><summary>Answer</summary>

```text
0.35
```

If each run passes 90% of the time, ten runs in a row all pass only about a third of the time. Decide in advance what failure rate is acceptable.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is a metamorphic relation? Give two for your task.
2. Which changes to the input should leave the answer the same, and which should change it?
3. How many repeats does a case need?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The suite has paraphrase, typo and repeated-run tests
- [ ] Tests compare task-level properties, not identical wording
- [ ] The variance report is in my notes
