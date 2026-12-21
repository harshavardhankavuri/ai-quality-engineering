# Week 29: Tokens and tokenisation

**Learn:** Token IDs, token boundaries, token counts, multilingual text and context limits.

**Read:** [Hugging Face: tokenizers](https://huggingface.co/learn/llm-course/chapter2/4), [Byte-pair encoding](https://huggingface.co/learn/llm-course/chapter6/5)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week29.py
```

## 2. Assignment

File: [tokeniser.py](tokeniser.py)

Build a small byte-pair tokeniser. Then run a real tokeniser, such as `tiktoken` or your provider's token-count tool, on plain English, code, numbers and at least one other language. Record the counts in `notes.md`.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
for text in ("test", "tëst", "測試"):
    print(len(text), len(text.encode("utf-8")))
```

<details><summary>Answer</summary>

```text
4 4
4 5
2 6
```

Characters and bytes differ outside plain English. Many tokenisers start from bytes, so some languages need more tokens for the same meaning.

</details>

**Question 2**

```python
limit, instructions, context, reply = 8000, 500, 7000, 1000
print(limit - instructions - context - reply)
```

<details><summary>Answer</summary>

```text
-500
```

The total is 500 tokens too large. Most models count the reply towards the context limit, so reserve space for it.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why do character count and token count differ?
2. Why can the same sentence cost more in one language than in another?
3. What can go wrong when a prompt is longer than the context limit?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The experiment compares English, code, numbers and non-English text
- [ ] I can explain why token budgets matter
