# Week 08: Functions and decomposition

**Learn:** `def`, parameters, defaults, keyword arguments, return values, scope, docstrings and pure functions.

**Read:** [Defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions), [Type hints](https://docs.python.org/3/library/typing.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week08.py
```

The checks also cover `report_tool.py`. To run only the exercise checks, add `-k "add_tag or reviewed or build_url or average"`.

## 2. Assignment

File: [report_tool.py](report_tool.py)

Refactor your earlier work into small functions: parse, validate, summarise and render. The specification is in the file's comments, and this assignment has automated checks.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
def add(item, items=[]):
    items.append(item)
    return items

add(1)
print(add(2))
```

<details><summary>Answer</summary>

```text
[1, 2]
```

The default list is created once and shared by every call. Use `None` as the default.

</details>

**Question 2**

```python
def double(number):
    number * 2

print(double(4))
```

<details><summary>Answer</summary>

```text
None
```

Without `return`, a function returns `None`.

</details>

**Question 3**

```python
limit = 10

def change():
    limit = 99

change()
print(limit)
```

<details><summary>Answer</summary>

```text
10
```

Assigning inside a function creates a local variable.

</details>

**Question 4**

```python
def total(a, b=2, *, c=3):
    return a + b + c

print(total(1, c=10))
print(total(1, 2, 10))
```

<details><summary>Answer</summary>

```text
13
TypeError: total() takes from 1 to 2 positional arguments but 3 were given
```

Parameters after `*` must be passed by name.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What makes a function pure, and why is it easier to test?
2. What is the difference between returning and printing a value?
3. How do you decide that a function does too much?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Each function has one clear responsibility
- [ ] At least 5 functions have docstrings that I wrote
- [ ] I added type hints where practical
- [ ] Importing the module prints nothing
