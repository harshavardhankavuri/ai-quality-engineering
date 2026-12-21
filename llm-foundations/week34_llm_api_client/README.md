# Week 34: LLM API integration

**Learn:** API authentication, request and response shape, streaming, rate limits, retries, timeouts and provider errors.

**Read:** [OpenAI API docs](https://developers.openai.com/api/docs/overview), [HTTPX timeouts](https://www.python-httpx.org/advanced/timeouts/), [Retry-After header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week34.py
```

## 2. Assignment

File: [llm_client.py](llm_client.py)

Build a client wrapper with a secret from the environment, a timeout, bounded retries and structured errors. The wire format in the file is a simplified generic one. Adapting it to your provider is part of the [project](../project/README.md), and the tests keep working without a paid account.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
delays = [min(8, 1 * 2 ** attempt) for attempt in range(5)]
print(delays, sum(delays))
```

<details><summary>Answer</summary>

```text
[1, 2, 4, 8, 8] 23
```

Exponential backoff doubles each wait, up to a limit. Add up the waits: the user may be waiting too.

</details>

**Question 2**

```python
import os
os.environ.pop("DEMO_KEY", None)
print(os.environ.get("DEMO_KEY"))
print(os.environ["DEMO_KEY"])
```

<details><summary>Answer</summary>

```text
None
KeyError: 'DEMO_KEY'
```

`get` returns `None`, which would fail later with a confusing 401. Fail early with a clear message instead.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Which provider errors should you retry: 400, 401, 429, 500 or a timeout? Explain each.
2. Why add random jitter to a retry delay?
3. What new failures does streaming introduce that a single response does not have?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Secrets are not hard-coded and never appear in errors
- [ ] API failures are tested
- [ ] All tests run with mocked responses, without paid access
