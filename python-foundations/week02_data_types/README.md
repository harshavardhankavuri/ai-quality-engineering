# Week 02: Variables and core data types

**Learn:** Variables, naming, `int`, `float`, `str`, `bool`, `None`, `type()`, casting and basic string methods.

**Read:** [An informal introduction](https://docs.python.org/3/tutorial/introduction.html), [Built-in types](https://docs.python.org/3/library/stdtypes.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week02.py
```

## 2. Assignment

File: [order_calculator.py](order_calculator.py)

Build an order calculator from item, quantity, unit price, discount and tax. Record at least 8 test inputs in `notes.md`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
print(0.1 + 0.2 == 0.3)
```

<details><summary>Answer</summary>

```text
False
```

Floats are binary approximations. Compare them with a tolerance, or use `decimal` for money.

</details>

**Question 2**

```python
print(bool("False"), bool(""))
```

<details><summary>Answer</summary>

```text
True False
```

Any non-empty string is truthy, including `"False"`.

</details>

**Question 3**

```python
name = "tc-1"
name.upper()
print(name)
```

<details><summary>Answer</summary>

```text
tc-1
```

Strings are immutable. `upper()` returns a new string, which was thrown away.

</details>

**Question 4**

```python
print(int(3.9), round(2.5))
```

<details><summary>Answer</summary>

```text
3 2
```

`int()` cuts off the decimals. `round()` sends exact halves to the nearest even number.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why does `input()` return a string, and what can go wrong if you forget?
2. When would you choose `None` rather than `0` or `""`?
3. Why is `float` risky for money?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Each value uses a suitable type
- [ ] Input is converted safely
- [ ] At least 8 test inputs are recorded in `notes.md`
- [ ] I can explain why `input()` returns a string
