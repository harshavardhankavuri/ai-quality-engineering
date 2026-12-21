# Week 12: Exceptions, logging and debugging

**Learn:** Exception design, custom exceptions, exception chaining, logging levels, stack traces, breakpoints and assertions.

**Read:** [User-defined exceptions](https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions), [Logging HOWTO](https://docs.python.org/3/howto/logging.html), [pdb](https://docs.python.org/3/library/pdb.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week12.py
```

## 2. Assignment

Files: [app_logging.py](app_logging.py), [broken_scenarios.py](broken_scenarios.py)

1. In `app_logging.py`, add structured (JSON) logging, a custom `ConfigError` and a config loader.
2. In `broken_scenarios.py`, debug three broken functions. Use a breakpoint at least once, rather than adding prints, and record each root cause in `notes.md`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import logging, sys
logging.basicConfig(stream=sys.stdout, format="%(levelname)s %(message)s")
logging.info("starting")
logging.warning("slow")
```

<details><summary>Answer</summary>

```text
WARNING slow
```

The default level is WARNING, so INFO messages are dropped.

</details>

**Question 2**

```python
try:
    try:
        int("x")
    except ValueError as error:
        raise RuntimeError("bad config") from error
except RuntimeError as error:
    print(type(error.__cause__).__name__)
```

<details><summary>Answer</summary>

```text
ValueError
```

`raise ... from ...` keeps the original exception, so the root cause stays visible.

</details>

**Question 3**

```python
class ConfigError(ValueError):
    pass

try:
    raise ConfigError("no token")
except ValueError as error:
    print(type(error).__name__)
```

<details><summary>Answer</summary>

```text
ConfigError
```

Catching a parent class also catches its subclasses.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What makes an error message actionable? Rewrite a bad one you have seen.
2. When would you log at WARNING rather than ERROR?
3. Why should you not use `assert` to validate user input in production code?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Error messages say what is wrong and how to fix it
- [ ] Secrets are never logged
- [ ] My debugging notes explain root causes, not just symptoms
