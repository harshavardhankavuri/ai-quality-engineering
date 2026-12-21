# Week 17: Git, SQL and test data

**Learn:** Git commits, branches, merge conflicts, pull requests, basic SQL `SELECT` and `JOIN`, and test data management.

**Read:** [Git branching](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging), [SQL joins](https://www.postgresql.org/docs/current/tutorial-join.html), [sqlite3](https://docs.python.org/3/library/sqlite3.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week17.py
```

## 2. Assignment

File: [test_data.py](test_data.py), plus a Git exercise

**SQL:** create a SQLite database and fill it with synthetic test records that are the same every time.

**Git:** practise a conflict in your own repository:

1. Create a branch called `week17-data` and make two small commits with clear messages.
2. On `main`, change a line that you also changed on the branch, and commit it.
3. Merge `main` into the branch, then resolve the conflict by hand.
4. Open a pull request, review your own diff and merge it.

Record the commands and your decisions in `notes.md`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import sqlite3
db = sqlite3.connect(":memory:")
print(db.execute("SELECT NULL = NULL, NULL IS NULL").fetchone())
```

<details><summary>Answer</summary>

```text
(None, 1)
```

Comparing with `NULL` gives `NULL`, not true. Use `IS NULL`.

</details>

**Question 2**

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
    CREATE TABLE cases (id TEXT);
    CREATE TABLE results (case_id TEXT);
    INSERT INTO cases VALUES ('A'), ('B');
    INSERT INTO results VALUES ('A'), ('A');
""")
print(db.execute("SELECT COUNT(*) FROM cases JOIN results ON id = case_id").fetchone()[0])
print(db.execute("SELECT COUNT(*) FROM cases LEFT JOIN results ON id = case_id").fetchone()[0])
```

<details><summary>Answer</summary>

```text
2
3
```

`JOIN` returns only matching rows: A twice. `LEFT JOIN` also keeps B, with no result.

</details>

**Question 3**

```python
import random
first = random.Random(7).randint(1, 100)
second = random.Random(7).randint(1, 100)
print(first == second)
```

<details><summary>Answer</summary>

```text
True
```

The same seed gives the same data. That makes generated test data repeatable.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. When would you merge, and when would you rebase? Which one rewrites history?
2. What is SQL injection, and how do query parameters prevent it?
3. Why is synthetic data safer than a copy of production data? What might it miss?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The README explains setup
- [ ] No secrets or real personal data are committed
- [ ] SQL queries are reproducible
- [ ] I resolved a deliberate merge conflict through a pull request
