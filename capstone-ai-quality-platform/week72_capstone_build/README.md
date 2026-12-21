# Week 72: Implement the RAG and agent workflow

**Learn:** Stabilising ingestion, retrieval, grounded answers and one bounded tool workflow.

**Read:** Your own code from phases 6 and 7

## 1. Assignment

Files: [assistant.py](../capstone/assistant.py) and [scenarios.json](../capstone/scenarios.json)

Build the critical user journey from your design pack, with synthetic documents and mock services. Behind the small interface in `assistant.py`, design it as you like.

Then describe your own examples in `scenarios.json`. The acceptance checks use them to test any assistant, whatever its subject.

```powershell
python -m pytest checks/test_week72.py
```

## 2. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Walk through one question, from the user to the cited answer.
2. Where in the code is an unapproved action made impossible?
3. What did you reuse from earlier phases, and what did you have to change?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The core workflow works from a clean setup
- [ ] Agent actions are bounded and need approval
- [ ] Every response has a trace ID
