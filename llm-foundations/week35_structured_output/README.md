# Week 35: Structured outputs, tool calls and telemetry

**Learn:** JSON Schema and structured output, function calling, tool arguments, token usage, latency and cost estimation.

**Read:** [OpenAI: structured outputs](https://platform.openai.com/docs/guides/structured-outputs), [Pydantic: JSON](https://docs.pydantic.dev/latest/concepts/json/), [Python protocols](https://typing.python.org/en/latest/spec/protocol.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week35.py
```

## 2. Assignment

File: [behaviour_analyser.py](behaviour_analyser.py)

Build the LLM behaviour analyser. It sends synthetic bug reports to a provider, validates the structured result and records telemetry for every call. Finish it as your [phase project](../project/README.md) by adding a real provider behind the same interface.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import json
text = 'Here you go: {"ok": true}'
print(json.loads(text))
```

<details><summary>Answer</summary>

```text
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

Models sometimes add extra words around JSON. Use structured-output features where you can, and always handle failure.

</details>

**Question 2**

```python
tokens_in, tokens_out = 2000, 500
price_in, price_out = 1.00, 4.00
print((tokens_in * price_in + tokens_out * price_out) / 1_000_000)
```

<details><summary>Answer</summary>

```text
0.004
```

These example prices are per million tokens. Input and output prices usually differ, so track the two counts separately.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What does schema validation prove about an answer, and what does it not prove?
2. Why isolate provider code behind an interface?
3. What telemetry would you need to explain why yesterday's run was worse than last week's?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Malformed output is handled
- [ ] Telemetry captures the model, prompt version, latency, tokens and errors
- [ ] Provider-specific behaviour is isolated behind an interface
