# Week 03: Operators and expressions

**Learn:** Arithmetic, comparison, logical, assignment and membership operators; precedence; f-strings.

**Read:** [Numbers and text](https://docs.python.org/3/tutorial/introduction.html), [Formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week03.py
```

## 2. Assignment

File: [duration_calculator.py](duration_calculator.py)

Build the test-duration calculator. Cover boundary, zero and invalid values in `notes.md`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
print(7 / 2, 7 // 2, -7 // 2, 7 % 3)
```

<details><summary>Answer</summary>

```text
3.5 3 -4 1
```

`/` always gives a float. `//` rounds down, so negative results move away from zero.

</details>

**Question 2**

```python
print(2 + 3 * 2 ** 2)
```

<details><summary>Answer</summary>

```text
14
```

The order is `**`, then `*`, then `+`.

</details>

**Question 3**

```python
print(not True or True, not (True or True))
```

<details><summary>Answer</summary>

```text
True False
```

`not` binds more tightly than `or`.

</details>

**Question 4**

```python
status = 500
print(status == 200 or 201)
```

<details><summary>Answer</summary>

```text
201
```

This means `(status == 200) or 201`, which is always truthy. Use `status in (200, 201)`.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between `==` and `is`?
2. What does short-circuit evaluation mean, and when is it useful?
3. What is a magic number, and why remove it?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Calculations are correct
- [ ] Normal, boundary and invalid examples are recorded in `notes.md`
- [ ] There are no unexplained magic numbers
