# Week 07: Dictionaries and sets

**Learn:** Key and value access, `get()`, `update()`, iteration, nested dictionaries, set uniqueness and set operations.

**Read:** [Data structures](https://docs.python.org/3/tutorial/datastructures.html), [Dictionary type](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week07.py
```

## 2. Assignment

File: [run_comparison.py](run_comparison.py)

Compare two test runs: remove duplicate IDs, group by status and find tests missing from either run.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
case = {"id": "A"}
print(case.get("status"), case.get("status", "UNKNOWN"))
print(case["status"])
```

<details><summary>Answer</summary>

```text
None UNKNOWN
KeyError: 'status'
```

`get()` handles a missing key; square brackets raise `KeyError`.

</details>

**Question 2**

```python
previous = {"A", "B"}
current = {"B", "C"}
print(previous - current, current - previous, previous & current)
```

<details><summary>Answer</summary>

```text
{'A'} {'C'} {'B'}
```

Set difference depends on the order; intersection does not.

</details>

**Question 3**

```python
print(type({}), type(set()))
```

<details><summary>Answer</summary>

```text
<class 'dict'> <class 'set'>
```

`{}` is an empty dictionary. Use `set()` for an empty set.

</details>

**Question 4**

```python
print({"id": 1, "id": 2})
```

<details><summary>Answer</summary>

```text
{'id': 2}
```

Keys are unique, so the last value wins.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. When should a missing key raise an error rather than use a default?
2. Why is checking membership in a set usually faster than in a list?
3. Why can a list not be a dictionary key?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Missing keys are handled safely
- [ ] Duplicates are removed
- [ ] Added and removed tests are correct in both directions
