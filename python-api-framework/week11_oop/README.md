# Week 11: Object-oriented Python

**Learn:** Classes, instances, attributes, methods, constructors, inheritance, composition and dataclasses.

**Read:** [Classes](https://docs.python.org/3/tutorial/classes.html), [dataclasses](https://docs.python.org/3/library/dataclasses.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week11.py
```

## 2. Assignment

File: [domain_model.py](domain_model.py)

Model an API test case, a result and a test run. A run is *composed of* results; it does not inherit from a list.

Then write a short note in `notes.md` comparing composition with inheritance, using your own model as the example.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
class Run:
    results = []

first, second = Run(), Run()
first.results.append("PASS")
print(second.results)
```

<details><summary>Answer</summary>

```text
['PASS']
```

`results` is a class attribute, so every instance shares one list. Create it in `__init__`, or use `field(default_factory=list)`.

</details>

**Question 2**

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Case:
    id: str

print(Case("A") == Case("A"))
Case("A").id = "B"
```

<details><summary>Answer</summary>

```text
True
dataclasses.FrozenInstanceError: cannot assign to field 'id'
```

Dataclasses compare by value. A frozen one rejects changes.

</details>

**Question 3**

```python
class Check:
    def run(self):
        return "base"

class SlowCheck(Check):
    def run(self):
        return "slow " + super().run()

print(SlowCheck().run())
```

<details><summary>Answer</summary>

```text
slow base
```

The subclass method replaces the parent's, and `super()` still reaches it.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. When is a class better than a dictionary and a few functions? When is it worse?
2. What is the difference between "is a" and "has a"? Give a testing example of each.
3. What does `frozen=True` protect you from?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The domain model has example usage
- [ ] I can explain when a class is useful
- [ ] I did not build an unnecessary class hierarchy
- [ ] My composition and inheritance note is in `notes.md`
