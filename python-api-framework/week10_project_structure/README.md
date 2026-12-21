# Week 10: Modules, imports and project structure

**Learn:** Modules, packages, `__init__.py`, imports, virtual environments, requirements files and `pyproject.toml`.

**Read:** [Modules](https://docs.python.org/3/tutorial/modules.html), [Packaging projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/), [src layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week10.py
```

## 2. Assignment

Folder: `results-analyser/` (create it inside this week's folder)

Convert your week 9 analyser into a package:

```text
results-analyser/
|-- README.md
|-- pyproject.toml
|-- src/results_analyser/
|   |-- __init__.py
|   |-- __main__.py      lets you run: python -m results_analyser
|   `-- core.py          split this further if it helps
`-- tests/
    `-- test_core.py
```

Keep the week 9 behaviour: an input path, an `--output-dir` option, exit code 0 for valid input and 1 for bad input. In `pyproject.toml`, declare a build system, the project name, a version and `requires-python`.

Then prove it in a new virtual environment: run `pip install -e .`, change to a different folder and run `python -m results_analyser`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import math as m
print("math" in dir(), "m" in dir())
```

<details><summary>Answer</summary>

```text
False True
```

`import math as m` binds only the name `m`.

</details>

**Question 2**

```python
print(__name__)
```

<details><summary>Answer</summary>

```text
__main__
```

Code that is run directly has the name `__main__`. An imported module has its own name.

</details>

**Question 3**

```python
import json
import json as again
print(json is again)
```

<details><summary>Answer</summary>

```text
True
```

Python loads a module once and reuses it, so top-level code runs only on the first import.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between a module, a package and a distribution?
2. Why can imports work in your editor but fail in CI? How does the `src` layout help?
3. Which dependencies belong in `pyproject.toml`, and when is a separate requirements file useful?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The package runs from a clean virtual environment
- [ ] Imports do not depend on the current working directory
- [ ] The README explains how to install, run and test the package
