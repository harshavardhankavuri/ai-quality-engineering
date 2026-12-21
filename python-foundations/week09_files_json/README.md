# Week 09: Exceptions, files and JSON

**Learn:** `try`/`except`/`else`/`finally`, raising exceptions, `pathlib`, reading and writing files, JSON and basic CSV.

**Read:** [Errors and exceptions](https://docs.python.org/3/tutorial/errors.html), [pathlib](https://docs.python.org/3/library/pathlib.html), [json](https://docs.python.org/3/library/json.html), [csv](https://docs.python.org/3/library/csv.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week09_exercises.py
```

## 2. Assignment

File: [analyser.py](analyser.py)

Build the Phase 1 mini-project. Start with the warm-up exercises, then follow the specification below.

```powershell
python -m pytest checks/test_week09_analyser.py
```

## Analyser specification

Input is a JSON list. Every record needs:

| Field | Rule |
|---|---|
| `id` | required |
| `name` | required |
| `status` | `PASS`, `FAIL` or `SKIP` |
| `duration_ms` | a number, zero or more |

- **Valid input:** print the text report, write `summary.json` and `summary.txt` to the output folder, and return exit code 0. Failed tests in the data are still valid input.
- **Bad input:** print a clear message to stderr with no traceback, write no reports, and return exit code 1.
- **Invalid records:** list every problem found, not only the first.

Sample files in `data/`:

| File | Expected exit code |
|---|---|
| `valid_run.json` | 0 |
| `empty_run.json` | 0 |
| `invalid_records.json` | 1 |
| `corrupt.json` | 1 |
| `not_a_list.json` | 1 |

VS Code will report an error in `corrupt.json`. That file is broken on purpose.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
try:
    number = int("5")
except ValueError:
    print("bad")
else:
    print("good")
finally:
    print("done")
```

<details><summary>Answer</summary>

```text
good
done
```

`else` runs when nothing was raised; `finally` always runs.

</details>

**Question 2**

```python
try:
    {}["id"]
except (ValueError, KeyError) as error:
    print(type(error).__name__, error)
```

<details><summary>Answer</summary>

```text
KeyError 'id'
```

One `except` can handle several types.

</details>

**Question 3**

```python
import json
print(json.loads('{"ok": true, "note": null}'))
```

<details><summary>Answer</summary>

```text
{'ok': True, 'note': None}
```

JSON `true` and `null` become `True` and `None`.

</details>

**Question 4**

```python
import json
print(json.JSONDecodeError.__mro__[1].__name__)
```

<details><summary>Answer</summary>

```text
ValueError
```

`JSONDecodeError` is a kind of `ValueError`, so `except ValueError` catches it.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why is `except Exception: pass` dangerous in test tooling?
2. When should a function raise, and when should it return a default?
3. Why specify `encoding="utf-8"` when you open a file?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The analyser works with valid data
- [ ] It fails clearly on every malformed sample file
- [ ] No exception is silently swallowed
- [ ] All five sample-file results are recorded in `notes.md`
