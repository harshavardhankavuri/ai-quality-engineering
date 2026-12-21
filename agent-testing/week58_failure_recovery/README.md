# Week 58: Failure recovery and loop detection

**Learn:** Retries, idempotency, duplicate actions, timeout recovery, rate limits and maximum-step guards.

**Read:** [AWS: timeouts, retries and backoff](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/), [Stripe: idempotent requests](https://docs.stripe.com/api/idempotent_requests)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week58.py
```

## 2. Assignment

Files: [resilient_booking.py](resilient_booking.py) and [unreliable_service.py](unreliable_service.py) (given)

Simulate a timeout, an empty result, a duplicate booking request and repeated tool calls. Add bounded retries and idempotency keys. The hardest case is a timeout **after** the booking was saved: the caller sees a failure, but the action happened.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
saved = []
def book(slot):
    saved.append(slot)
    raise TimeoutError

for _ in range(3):
    try:
        book("S1")
    except TimeoutError:
        pass
print(saved)
```

<details><summary>Answer</summary>

```text
['S1', 'S1', 'S1']
```

Each retry created another booking, because the timeout came after the work was done.

</details>

**Question 2**

```python
saved = {}
def book(slot, key):
    return saved.setdefault(key, f"booking {len(saved) + 1} for {slot}")

print(book("S1", "k1"), "|", book("S1", "k1"), "|", len(saved))
```

<details><summary>Answer</summary>

```text
booking 1 for S1 | booking 1 for S1 | 1
```

With an idempotency key, the repeated request returns the first booking instead of creating another.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What does idempotent mean? Which HTTP methods should be?
2. Where should the idempotency key be created: by the model, the tool or the workflow?
3. How does a repeated tool call differ from a legitimate retry?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] No action with consequences happens twice
- [ ] Loops terminate
- [ ] The retry policy has a limit
