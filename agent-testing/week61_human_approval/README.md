# Week 61: Agent end-to-end acceptance and human approval

**Learn:** Human-in-the-loop design, confirmation, audit logs, action reversibility and final task evaluation.

**Read:** [LangGraph: human in the loop](https://docs.langchain.com/oss/python/langgraph/interrupts), [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week61.py
```

## 2. Assignment

File: [appointment_agent.py](appointment_agent.py)

Complete the synthetic appointment agent. It must have explicit confirmation before it books or cancels. Test cancellation, unavailable slots, the wrong user and interrupted sessions.

This completes [Project 3B](../project/README.md), including the demo.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
reply = "yes, but make it Tuesday instead"
print(reply.lower().startswith("yes"))
```

<details><summary>Answer</summary>

```text
True
```

This is not approval of the proposed slot. Accept only a clear yes to exactly what was shown, and otherwise ask again.

</details>

**Question 2**

```python
approved = {"slot": "S1"}
request = {"slot": "S2"}
print(bool(approved), approved == request)
```

<details><summary>Answer</summary>

```text
True False
```

"The user approved something" is not enough. Approval must match the exact action that is about to run.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What must a confirmation message show before the user can really consent?
2. Why should an approval expire and work only once?
3. What belongs in an audit trail, and who reads it?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] No booking happens without approval
- [ ] The audit trail records each action and its outcome
- [ ] All critical scenarios pass
- [ ] The demo video or script is ready
