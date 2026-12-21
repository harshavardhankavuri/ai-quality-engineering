# Week 68: Observability, tracing and cost controls

**Learn:** Traces, spans, correlation IDs, logs, token usage, model and version tags, prompt versions and cost estimation.

**Read:** [OpenTelemetry: traces](https://opentelemetry.io/docs/concepts/signals/traces/), [OpenTelemetry: Python](https://opentelemetry.io/docs/languages/python/), [Langfuse docs](https://langfuse.com/docs)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week68.py
```

## 2. Assignment

Files: [telemetry.py](telemetry.py) and [runbook.md](runbook.md)

1. Build a small tracer, so that you know what a tracing library does.
2. Instrument your own application with OpenTelemetry or Langfuse.
3. Build a dashboard for latency, errors, token usage, cost and evaluation outcomes.
4. Write the runbook.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
spans = [{"name": "request", "ms": 900}, {"name": "retrieval", "ms": 100}, {"name": "generation", "ms": 650}]
print(spans[0]["ms"] - sum(s["ms"] for s in spans[1:]))
```

<details><summary>Answer</summary>

```text
150
```

150 ms belong to no span. Time that nobody measured is a good place to look next.

</details>

**Question 2**

```python
daily_requests, tokens_in, tokens_out = 10_000, 3000, 400
price_in, price_out = 1.0, 4.0
print(daily_requests * (tokens_in * price_in + tokens_out * price_out) / 1_000_000)
```

<details><summary>Answer</summary>

```text
46.0
```

With these example prices, that is 46 a day, and the input is about two thirds of it. Sending fewer chunks would save more than shorter answers.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between a log, a metric and a trace?
2. Why does every metric need a unit? Which dimensions would you add to latency?
3. What should you never put in a span attribute?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] One request can be traced from end to end
- [ ] Metrics have units and dimensions
- [ ] Sensitive content is controlled
- [ ] The dashboard and the runbook exist
