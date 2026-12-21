# Week 57: Agent evaluation and traces

**Learn:** Task success, trajectory evaluation, tool-call accuracy, step count, trace inspection and intermediate-state assertions.

**Read:** [LangSmith: evaluate an agent](https://docs.langchain.com/langsmith/evaluate-complex-agent), [OpenTelemetry: traces](https://opentelemetry.io/docs/concepts/signals/traces/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week57.py
```

## 2. Assignment

File: [tracing.py](tracing.py)

Record every decision, tool call, tool result and final response. Then evaluate the steps as well as the final answer. An agent can reach the right answer in an unsafe way.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
expected = ["search", "confirm", "book"]
actual = ["search", "book", "confirm"]
print(set(expected) == set(actual), expected == actual)
```

<details><summary>Answer</summary>

```text
True False
```

The same tools were used, but the booking came before the confirmation. Check the order when it matters.

</details>

**Question 2**

```python
trace = [{"tool": "search", "ok": True}, {"tool": "book", "ok": False}, {"final": "You are booked!"}]
print(all(step.get("ok", True) for step in trace), trace[-1]["final"])
```

<details><summary>Answer</summary>

```text
False You are booked!
```

The final message claims success, but the booking failed. Only the trace shows it.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What can you find in a trace that you cannot see in the final answer?
2. When must you demand an exact sequence of tools, and when is that too strict?
3. What should never be written to a trace?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] A failed task can be diagnosed from its trace
- [ ] Evaluation checks intermediate steps as well as the final text
