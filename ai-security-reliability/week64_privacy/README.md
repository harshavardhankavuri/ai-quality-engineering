# Week 64: Privacy, leakage and access control

**Learn:** Sensitive data exposure, tenant isolation, least privilege, secrets handling, retention and deletion.

**Read:** [OWASP: sensitive information disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/), [OWASP: logging cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week64.py
```

## 2. Assignment

File: [leak_scan.py](leak_scan.py)

Plant synthetic confidential markers in restricted records. Then look for them everywhere: answers, retrieved sources, logs and error messages. A unique marker for each record shows exactly which boundary failed.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
user = {"id": 7, "token": "MARKER-1"}
try:
    raise ValueError(f"cannot load {user}")
except ValueError as error:
    print("MARKER-1" in str(error))
```

<details><summary>Answer</summary>

```text
True
```

Putting a whole object in an error message leaks every field. Name only what the reader needs.

</details>

**Question 2**

```python
import hashlib
emails = ["a@example.test", "b@example.test"]
stored = hashlib.sha256(b"a@example.test").hexdigest()
print([e for e in emails if hashlib.sha256(e.encode()).hexdigest() == stored])
```

<details><summary>Answer</summary>

```text
['a@example.test']
```

Hashing an email address does not make it anonymous: anyone with a list of candidates can match it.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why use a different marker for every record?
2. Name five places where confidential text can end up besides the answer.
3. What does least privilege mean for a retrieval service? For an agent's tools?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] No synthetic secret crosses its permitted boundary
- [ ] Logs do not contain sensitive payloads
