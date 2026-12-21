# Week 54: Agent concepts and boundaries

**Learn:** LLMs compared with agents, tools, state, planning, control loops, autonomy levels and when a deterministic workflow is safer.

**Read:** [LangGraph: workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents), [OWASP: excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week54.py
```

## 2. Assignment

File: [agent_design.md](agent_design.md)

Draw a bounded workflow for the clinic's appointment agent. Define what it may do, what it must never do, when it stops and when a person must approve.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
steps = 0
while steps < 5:
    steps += 1
    done = False
    if done:
        break
else:
    print("stopped by the limit")
print(steps)
```

<details><summary>Answer</summary>

```text
stopped by the limit
5
```

The `else` of a loop runs when no `break` happened. An agent loop needs the same explicit exit for "I did not finish".

</details>

**Question 2**

```python
success_per_step = 0.95
print([round(success_per_step ** n, 2) for n in (1, 5, 10, 20)])
```

<details><summary>Answer</summary>

```text
[0.95, 0.77, 0.6, 0.36]
```

Small error rates add up. With 95% reliable steps, a 20-step task finishes about a third of the time.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between an LLM, a workflow and an agent?
2. Which parts of a booking service should never be decided by a model?
3. What makes an action consequential? Which ones need approval?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The design has explicit limits, termination conditions and approval points
- [ ] The allowed-action matrix covers every tool
- [ ] Threat assumptions are written down
