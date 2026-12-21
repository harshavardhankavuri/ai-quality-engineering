# Week 50: RAG answer generation and citations

**Learn:** Context construction, source attribution, prompt grounding, citation formatting and context overflow.

**Read:** [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/), [LangChain: RAG tutorial](https://docs.langchain.com/oss/python/langchain/rag)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week50.py
```

## 2. Assignment

File: [rag_answer.py](rag_answer.py)

1. Complete the answerer. It requires citations, checks them against the retrieved chunks and abstains when the evidence is not good enough.
2. Put it behind an HTTP API in your project, for example a FastAPI `POST /ask` endpoint.
3. Connect a real or local model, and record what it does with a question that the corpus cannot answer.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import re
answer = "Refunds take 5 days [returns#1]. Express costs 6 pounds [made-up#9]."
print(re.findall(r"\[([^\]]+)\]", answer))
```

<details><summary>Answer</summary>

```text
['returns#1', 'made-up#9']
```

A model can invent a citation that looks real. Check every ID against what was retrieved.

</details>

**Question 2**

```python
chunks = ["a" * 60, "b" * 60, "c" * 60]
print(len("".join(chunks)[:100]))
```

<details><summary>Answer</summary>

```text
100
```

Cutting the joined text at 100 characters leaves a broken second chunk, whose meaning may have changed. Drop whole chunks instead.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why check citations in code when the prompt already demands them?
2. A citation is valid, but the cited chunk does not support the claim. How would you detect that?
3. What should the user see when the assistant abstains?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Answers cite chunks that were really retrieved
- [ ] Unsupported questions lead to a controlled abstention
- [ ] The API works from a clean setup
