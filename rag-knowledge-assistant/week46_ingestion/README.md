# Week 46: Document ingestion and parsing

**Learn:** PDF, text and HTML extraction, metadata, source IDs, encoding, duplicate detection and parsing errors.

**Read:** [LlamaIndex: loading data](https://developers.llamaindex.ai/python/framework/understanding/rag/loading/), [pypdf: text extraction](https://pypdf.readthedocs.io/en/stable/user/extract-text.html), [html.parser](https://docs.python.org/3/library/html.parser.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week46.py
```

## 2. Assignment

File: [ingest.py](ingest.py)

Ingest the [corpus](../corpus/) and record source metadata. Handle text, Markdown and HTML files, and report each file that fails. Then extend the pipeline to PDF in your project, and try a scanned PDF: it may contain no text at all.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
text = "café".encode("cp1252")
print(text.decode("utf-8", errors="replace"))
text.decode("utf-8")
```

<details><summary>Answer</summary>

```text
caf�
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 3: unexpected end of data
```

With `errors="replace"` the damage goes unnoticed and enters the index. Strict decoding fails where you can see it.

</details>

**Question 2**

```python
import hashlib
a, b = "Refund  policy\n", "Refund policy"
def digest(text):
    return hashlib.sha256(" ".join(text.split()).encode()).hexdigest()
print(a == b, digest(a) == digest(b))
```

<details><summary>Answer</summary>

```text
False True
```

Normalise the spaces before you hash, or copies with different spacing look like new documents.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What metadata must every document keep so that an answer can be traced?
2. Why is a parsing failure worse when it is silent?
3. How would you detect that a PDF is scanned?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Every document can be traced to a source
- [ ] Parsing failures are reported and never silently ignored
- [ ] Empty, duplicate and malformed files are tested
