# Week 04: Conditions and branching

**Learn:** `if`/`elif`/`else`, nested conditions, truthiness and compound Boolean expressions.

**Read:** [if statements](https://docs.python.org/3/tutorial/controlflow.html), [Truth value testing](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week04.py
```

## 2. Assignment

File: [result_classifier.py](result_classifier.py)

Classify results as PASS, FAIL or INVESTIGATE. Write the decision table in `notes.md` first, then the code.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
rate = 95
if rate > 50:
    print("ok")
elif rate > 90:
    print("great")
```

<details><summary>Answer</summary>

```text
ok
```

Only the first matching branch runs, so the order of conditions matters.

</details>

**Question 2**

```python
results = []
if results:
    print("has results")
else:
    print("empty")
```

<details><summary>Answer</summary>

```text
empty
```

Empty collections are falsy.

</details>

**Question 3**

```python
retries = 0
print(retries or 3)
```

<details><summary>Answer</summary>

```text
3
```

`0` is falsy, so `or` replaces a valid zero. Check `is None` when zero is allowed.

</details>

**Question 4**

```python
print(10 < 15 < 20, 10 < 25 < 20)
```

<details><summary>Answer</summary>

```text
True False
```

Chained comparisons check both sides.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. How do you turn a decision table into test cases?
2. When do separate `if` statements behave differently from `if`/`elif`?
3. How can you simplify deeply nested conditions?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Every row of the decision table has an example that I ran
- [ ] At least one rule combines several conditions
- [ ] Conditions are readable and not duplicated
