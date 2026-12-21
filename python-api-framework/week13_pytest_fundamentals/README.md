# Week 13: pytest fundamentals

**Learn:** Test discovery, `assert`, fixtures, `conftest.py`, setup and teardown, and test naming.

**Read:** [Get started](https://docs.pytest.org/en/stable/getting-started.html), [Good practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html), [Fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week13.py
```

## 2. Assignment

Files: [validators.py](validators.py) (given, do not edit) and [test_validators.py](test_validators.py) (yours)

This week the roles swap: the code is finished and you write the tests. Write at least 20 covering positive, negative and boundary cases. Run them from the terminal:

```powershell
python -m pytest week13_pytest_fundamentals/test_validators.py
```

The weekly checks grade your tests. They confirm that your suite passes on the correct code, then plant bugs in `validators.py` one at a time and expect your suite to fail.

Also write tests for your week 10 analyser package in its own `tests` folder.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import pytest
print(0.1 + 0.2 == pytest.approx(0.3))
```

<details><summary>Answer</summary>

```text
True
```

Use `approx` when you compare floats.

</details>

**Question 2**

```python
import pytest
try:
    with pytest.raises(ValueError):
        int("5")
except BaseException as error:
    print(error)
```

<details><summary>Answer</summary>

```text
DID NOT RAISE ValueError
```

`pytest.raises` fails the test when nothing is raised.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What makes a test independent and repeatable? Name three things that break this.
2. What is the difference between a test that runs a line and a test that checks it?
3. When should setup move from a test into a fixture?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] My suite has at least 20 tests
- [ ] Tests are repeatable, deterministic and pass in any order
- [ ] pytest discovers the tests without special options
