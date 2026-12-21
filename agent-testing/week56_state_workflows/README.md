# Week 56: State and workflow orchestration

**Learn:** State machines, graph workflows, checkpoints, conditional transitions and LangGraph basics.

**Read:** [LangGraph: graph API](https://docs.langchain.com/oss/python/langgraph/graph-api), [LangGraph: persistence](https://docs.langchain.com/oss/python/langgraph/persistence)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week56.py
```

## 2. Assignment

File: [booking_flow.py](booking_flow.py)

Build a flow that gathers details, searches, proposes, confirms and books. Save the state between steps. Then rebuild it with LangGraph in your project, and run the same tests against both versions.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
state = {"step": "propose", "slots": ["S1"]}
checkpoint = state
state["slots"].append("S2")
print(checkpoint["slots"])
```

<details><summary>Answer</summary>

```text
['S1', 'S2']
```

The "checkpoint" is the same object as the state, so it changes too. Save a copy, for example as JSON.

</details>

**Question 2**

```python
allowed = {"gather": {"search"}, "search": {"propose", "gather"}, "propose": {"book", "search"}}
print("book" in allowed["search"], "book" in allowed["propose"])
```

<details><summary>Answer</summary>

```text
False True
```

Booking straight after the search is not a valid transition, so code can refuse it whatever the model asks for.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why write the transitions down, instead of letting the model choose any step?
2. What must a checkpoint contain for a session to continue after a crash?
3. Which transitions should never be possible in your flow?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Every transition has defined preconditions and outcomes
- [ ] State survives a restart and is not lost unexpectedly
- [ ] Invalid transitions are tested
