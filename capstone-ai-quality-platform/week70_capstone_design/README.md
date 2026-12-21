# Week 70: Capstone scope and architecture

**Learn:** Choosing a narrow business scenario, and defining its users, data, workflows, non-goals and risk boundaries.

**Read:** [C4 model](https://c4model.com/), [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/)

## 1. Assignment

File: [design_pack.md](design_pack.md)

Write a product brief, system architecture, threat model and acceptance criteria for one assistant with RAG and one bounded agent workflow.

Choose the smallest scope that still needs retrieval, permissions and one approved action. You have about 40 hours left. A small product with strong evidence is worth more than a large unfinished one.

```powershell
python -m pytest checks/test_week70.py
```

## 2. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Describe your capstone in two sentences, for someone who is not technical.
2. What did you decide not to build, and why?
3. Which risk worries you most, and how will you test it?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The scope can be delivered in the weeks that remain
- [ ] The architecture identifies the model, retrieval, tools, storage and trust boundaries
