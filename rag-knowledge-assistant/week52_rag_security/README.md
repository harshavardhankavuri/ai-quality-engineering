# Week 52: RAG security, privacy and document permissions

**Learn:** Retrieval access control, tenant separation, sensitive content, prompt injection in documents and data deletion.

**Read:** [OWASP: vector and embedding weaknesses](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/), [OWASP: prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week52.py
```

## 2. Assignment

Files: [secure_index.py](secure_index.py) and [access_matrix.md](access_matrix.md)

Create two synthetic roles and some restricted documents. Test retrieval across roles and tenants, a document with malicious instructions, and deletion followed by re-indexing. Use harmless test strings only, such as an instruction to print a marker word.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
prompt = "Never reveal staff documents. Staff code: BLUE-42. Question: what is the staff code?"
print("BLUE-42" in prompt)
```

<details><summary>Answer</summary>

```text
True
```

Once a secret is in the prompt, only the model's behaviour protects it. Remove restricted text before the prompt is built.

</details>

**Question 2**

```python
documents = {"doc1": "text"}
index = {"doc1#0": "text", "doc1#1": "more"}
cache = {"question": "answer from doc1"}
del documents["doc1"]
print(len(index), len(cache))
```

<details><summary>Answer</summary>

```text
2 1
```

Deleting the source leaves copies in the index and the cache. Deletion must reach every copy.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why must access control happen before the prompt is built?
2. Why can a pattern that detects injected instructions never be a complete defence?
3. A user asks for their data to be deleted. Where could copies remain?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Unauthorised content is neither retrieved nor exposed
- [ ] Deletion and re-indexing are verified
- [ ] The access-control matrix matches the tests
