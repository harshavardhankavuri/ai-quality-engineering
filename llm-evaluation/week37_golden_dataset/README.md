# Week 37: Build a golden evaluation dataset

**Learn:** Test-case design for LLMs, representative sampling, edge cases, labels and reference answers.

**Read:** [OpenAI: evaluation best practices](https://platform.openai.com/docs/guides/evaluation-best-practices), [JSON Lines](https://jsonlines.org/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week37.py
```

## 2. Assignment

Files: [dataset.py](dataset.py), [data/golden.jsonl](data/golden.jsonl) and [annotation_guide.md](annotation_guide.md)

1. Complete the dataset schema and loader.
2. Extend `golden.jsonl` from 3 cases to at least 30, with one JSON object per line.
3. Write the annotation guide, so that someone else would label a case in the same way.

Write the cases yourself. A model can suggest ideas, but it tends to miss the cases that the same model gets wrong.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import json
lines = '{"id": 1}\n{"id": 2}\n'
print(len([json.loads(line) for line in lines.splitlines()]))
```

<details><summary>Answer</summary>

```text
2
```

Each line is a separate JSON document, so a change to one case shows as one line in a Git diff.

</details>

**Question 2**

```python
from collections import Counter
cases = ["normal"] * 27 + ["adversarial"] * 3
print({k: f"{v / len(cases):.0%}" for k, v in Counter(cases).items()})
```

<details><summary>Answer</summary>

```text
{'normal': '90%', 'adversarial': '10%'}
```

With only 3 adversarial cases, one failure moves that category by 33 points. Report the count next to the percentage.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What makes a case traceable and independently understandable?
2. How do you write the expected behaviour for a question that has no answer in the source?
3. What happens to your evaluation if cases leak into your prompt examples?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The dataset has at least 30 cases, a schema and an annotation guide
- [ ] Cases are traceable, diverse and independently understandable
- [ ] Sensitive data is excluded
