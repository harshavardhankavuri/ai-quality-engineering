# Week 55: Function calling and tool schemas

**Learn:** Tool definitions, JSON Schema, argument validation, tool response handling and tool errors.

**Read:** [OpenAI: function calling](https://platform.openai.com/docs/guides/function-calling), [Pydantic: JSON Schema](https://docs.pydantic.dev/latest/concepts/json_schema/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week55.py
```

## 2. Assignment

File: [tools.py](tools.py)

Build two mock tools, `search_slots` and `get_booking`, with typed arguments and results. Test valid, missing, malformed and out-of-range arguments. An invalid call must return an error that the model can act on, and must never raise.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
from pydantic import BaseModel, Field

class Args(BaseModel):
    """Find free slots."""
    limit: int = Field(ge=1, le=5, description="How many slots to return")

print(Args.model_json_schema()["properties"]["limit"])
```

<details><summary>Answer</summary>

```text
{'description': 'How many slots to return', 'maximum': 5, 'minimum': 1, 'title': 'Limit', 'type': 'integer'}
```

The same model validates the arguments and describes them to the LLM, so the two cannot drift apart.

</details>

**Question 2**

```python
import json
arguments = json.loads('{"user_id": "u1", "is_admin": true}')
def get_booking(user_id, **ignored):
    return f"booking of {user_id}"
print(get_booking(**arguments))
```

<details><summary>Answer</summary>

```text
booking of u1
```

The unexpected argument disappears without a trace. Reject unknown arguments, so that you notice them.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Who supplies tool arguments, and why are they untrusted?
2. Why must the user's identity come from the session and not from the arguments?
3. What makes a tool error useful to a model? What must it not reveal?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Invalid tool arguments are rejected safely
- [ ] Tool outputs are typed and validated
