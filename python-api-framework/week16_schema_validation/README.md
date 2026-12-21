# Week 16: Schema validation and typed data

**Learn:** JSON Schema basics, Pydantic models, optional fields, constraints, nested models and serialisation.

**Read:** [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/), [Pydantic fields](https://docs.pydantic.dev/latest/concepts/fields/), [Strict mode](https://docs.pydantic.dev/latest/concepts/strict_mode/), [JSON Schema basics](https://json-schema.org/learn/getting-started-step-by-step)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week16.py
```

## 2. Assignment

File: [models.py](models.py)

Write Pydantic request and response models for a user API from the rules in each docstring. Then write your own contract tests in your [project](../project/README.md) for missing fields, wrong types, unexpected values and nested structures.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
from pydantic import BaseModel

class User(BaseModel):
    id: int

print(User(id="5").id + 1)
```

<details><summary>Answer</summary>

```text
6
```

Pydantic converts compatible values by default. Use strict mode when a contract test must reject them.

</details>

**Question 2**

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str

print(User(name="Asha", role="admin"))
```

<details><summary>Answer</summary>

```text
name='Asha'
```

Unknown fields are ignored by default. Set `extra="forbid"` to catch them.

</details>

**Question 3**

```python
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: int
    name: str

try:
    User(id="x")
except ValidationError as error:
    print(error.error_count())
```

<details><summary>Answer</summary>

```text
2
```

Pydantic reports every problem at once: an invalid `id` and a missing `name`.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between an optional field and a field that may be null?
2. Should a client reject unknown response fields? Argue both sides.
3. What can a schema not tell you about whether a response is correct?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Invalid data is rejected with clear validation errors
- [ ] Valid payloads serialise predictably
- [ ] Nested structures are tested
