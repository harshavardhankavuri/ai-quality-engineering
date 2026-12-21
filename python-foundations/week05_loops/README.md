# Week 05: Loops and iteration

**Learn:** `for`, `while`, `range`, `enumerate`, `break`, `continue` and loop control.

**Read:** [for, range, break and continue](https://docs.python.org/3/tutorial/controlflow.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week05.py
```

## 2. Assignment

File: [run_summariser.py](run_summariser.py)

Process 20 simulated outcomes: count them, find consecutive failures and stop at a threshold.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
print(list(range(1, 5)))
```

<details><summary>Answer</summary>

```text
[1, 2, 3, 4]
```

`range` leaves out the end value.

</details>

**Question 2**

```python
for number in range(5):
    if number == 1:
        continue
    if number == 3:
        break
    print(number)
```

<details><summary>Answer</summary>

```text
0
2
```

`continue` skips one pass; `break` ends the loop.

</details>

**Question 3**

```python
for outcome in ["PASS", "PASS"]:
    if outcome == "FAIL":
        break
else:
    print("no failures")
```

<details><summary>Answer</summary>

```text
no failures
```

A loop's `else` runs only when the loop finishes without `break`.

</details>

**Question 4**

```python
numbers = [1, 2, 2, 3]
for number in numbers:
    if number == 2:
        numbers.remove(number)
print(numbers)
```

<details><summary>Answer</summary>

```text
[1, 2, 3]
```

Removing items while looping over a list skips elements. Build a new list instead.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. When is `while` a better choice than `for`?
2. What makes a loop infinite, and how do you guard against it?
3. Why use `enumerate` instead of `range(len(...))`?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] There are no infinite loops
- [ ] I checked the counters by hand
- [ ] The script works with an empty list
- [ ] Sample input and output are in `notes.md`
