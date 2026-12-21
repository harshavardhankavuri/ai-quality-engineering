# Week 67: Resilience and dependency failure

**Learn:** Timeouts, retries, exponential backoff, circuit breakers, provider outages and graceful degradation.

**Read:** [Circuit breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker), [AWS: timeouts, retries and backoff](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week67.py
```

## 2. Assignment

File: [resilience.py](resilience.py)

Mock outages of the model, the vector store and an API, with slow responses and 429 and 5xx errors. Verify the fallback, the limited retry and a useful error for the user. Write a recovery report in `notes.md`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
layers, attempts = 3, 3
print(attempts ** layers)
```

<details><summary>Answer</summary>

```text
27
```

If three layers each try three times, one user request becomes 27 calls to a service that is already failing. Retry in one layer only.

</details>

**Question 2**

```python
users, attempts = 1000, [1, 2, 4]
print([users for _ in attempts], "requests at seconds", attempts)
```

<details><summary>Answer</summary>

```text
[1000, 1000, 1000] requests at seconds [1, 2, 4]
```

Without jitter, all clients retry at the same moments. Random delays spread the load.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. How does a circuit breaker help the failing service? How does it help the user?
2. What is a safe fallback for a RAG assistant, and what is an unsafe one?
3. Why must the user be able to tell a fallback from a normal answer?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The system degrades safely
- [ ] There is no retry storm
- [ ] Errors can be observed, and the user-facing behaviour is clear
