# Week 40: LLM-as-a-judge design

**Learn:** Judge prompts, criteria, scoring scales, pairwise comparison, position bias and calibration.

**Read:** [OpenAI: graders](https://platform.openai.com/docs/guides/graders), [Judging LLM-as-a-judge (paper)](https://arxiv.org/abs/2306.05685), [Cohen's kappa](https://scikit-learn.org/stable/modules/model_evaluation.html#cohen-kappa)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week40.py
```

## 2. Assignment

Files: [judge.py](judge.py), [rubric.md](rubric.md)

1. Write a rubric for answer relevance and factual support, with an anchor for every score.
2. Complete the judge. It treats the answer as untrusted text and validates the model's reply.
3. Label at least 20 examples yourself **before** you run the judge, then compare.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
human = ["pass"] * 9 + ["fail"]
judge = ["pass"] * 10
print(sum(h == j for h, j in zip(human, judge)) / 10)
```

<details><summary>Answer</summary>

```text
0.9
```

90% agreement, yet the judge never finds a failure. Cohen's kappa corrects for agreement by chance, and here it is 0.

</details>

**Question 2**

```python
first_order, swapped_order = "A", "A"
print("consistent" if first_order != swapped_order else "position bias?")
```

<details><summary>Answer</summary>

```text
position bias?
```

After swapping the two answers, a fair judge should pick the other label. Choosing "A" both times suggests that it prefers the first position.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is a score anchor, and why does it matter?
2. Name three biases a model judge may have, and how you would test for each one.
3. When is a judge calibrated well enough to use?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The rubric defines score anchors
- [ ] Judge output is validated against a schema
- [ ] Disagreements with human labels are reviewed
