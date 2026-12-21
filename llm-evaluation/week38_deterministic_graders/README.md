# Week 38: Deterministic checks and schema validation

**Learn:** Exact match, regular expressions, JSON Schema, Pydantic validation, required fields and semantic constraints.

**Read:** [Python re](https://docs.python.org/3/library/re.html), [Promptfoo: assertions](https://www.promptfoo.dev/docs/configuration/expected-outputs/), [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week38.py
```

## 2. Assignment

File: [graders.py](graders.py)

Build a grader module for structured outputs, required facts, prohibited text and format rules. Use a deterministic check for every hard requirement. Save the model judge for what code cannot decide.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import re
print(bool(re.search("30 days", "130 days")), bool(re.search(r"\b30 days\b", "130 days")))
```

<details><summary>Answer</summary>

```text
True False
```

Without a word boundary, the wrong number passes.

</details>

**Question 2**

```python
answer = "I can't say the refund limit is 50 pounds."
print("50 pounds" in answer)
```

<details><summary>Answer</summary>

```text
True
```

Finding a fact in the text does not prove that the answer states it. Know what each check misses.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Which of your requirements can code check, and which cannot?
2. Why return a reason with every grade?
3. How can a deterministic grader be wrong in both directions?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Hard requirements use deterministic checks rather than a model judge
- [ ] Every grade includes a reason
