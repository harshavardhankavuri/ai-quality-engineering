# Week 14: pytest parametrisation and fixtures

**Learn:** `@pytest.mark.parametrize`, test IDs, fixture scopes, fixture dependencies, markers and temporary paths.

**Read:** [Parametrizing tests](https://docs.pytest.org/en/stable/how-to/parametrize.html), [Fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html), [tmp_path](https://docs.pytest.org/en/stable/how-to/tmp_path.html), [Markers](https://docs.pytest.org/en/stable/how-to/mark.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week14.py
```

## 2. Assignment

Files: [status_rules.py](status_rules.py) (given, do not edit), [conftest.py](conftest.py) and [test_status_rules.py](test_status_rules.py) (yours)

Write data-driven tests for status classification and JSON parsing:

- Put shared fixtures in `conftest.py`: at least one sample payload, and one that writes a temporary file with `tmp_path`.
- Use `parametrize` with a readable ID for every case.
- Write each piece of test logic once.

```powershell
python -m pytest week14_pytest_parametrise/test_status_rules.py -v
```

As in week 13, the checks plant bugs and expect your suite to find them.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import itertools
print(len(list(itertools.product([200, 404], ["GET", "POST", "PUT"]))))
```

<details><summary>Answer</summary>

```text
6
```

Stacked `parametrize` decorators multiply in the same way: 2 values and 3 values give 6 tests.

</details>

**Question 2**

```python
from pathlib import Path
import tempfile
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "run.json"
    path.write_text("[]")
    print(path.exists())
print(path.exists())
```

<details><summary>Answer</summary>

```text
True
False
```

The folder is deleted when the block ends. A `yield` fixture cleans up in the same way, after the test.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. When would you use function, module and session scope? What is the risk of a wider scope?
2. What makes a good test ID? Why does it matter in a CI log?
3. When does parametrisation make tests harder to read?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Duplicated test logic is reduced
- [ ] Every case has a meaningful ID and failure message
- [ ] Fixtures are reusable and stay independent between tests
