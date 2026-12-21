# Week 01: Environment, editor and first program

**Learn:** Virtual environments, the REPL, scripts, `print()`, `input()` and running files.

**Read:** [Virtual environments](https://docs.python.org/3/tutorial/venv.html), [Using the interpreter](https://docs.python.org/3/tutorial/interpreter.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week01.py
```

The checks also run `hello.py`, so one will fail until you finish the assignment.

## 2. Assignment

File: [hello.py](hello.py)

Print a welcome message, read a name, print a formatted greeting and show the Python version. Record your Python and package versions in `notes.md`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
print("1" + "2")
print(1 + 2)
```

<details><summary>Answer</summary>

```text
12
3
```

`+` joins strings but adds numbers.

</details>

**Question 2**

```python
result = print("hi")
print(result)
```

<details><summary>Answer</summary>

```text
hi
None
```

`print()` displays text and returns `None`.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between a script and the REPL? When would you use each?
2. What problem does a virtual environment solve? What would go wrong without one?
3. How can you tell which Python interpreter is running your script?

## Definition of done

- [x] All automated checks for this week pass
- [x] I created and activated `.venv` without following step-by-step instructions
- [x] I ran `hello.py` from the terminal
- [x] I recorded the Python and package versions in `notes.md`
- [x] I can explain the difference between a script and the REPL
