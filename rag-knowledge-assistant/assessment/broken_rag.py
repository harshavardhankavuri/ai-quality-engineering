"""Phase 6 assessment, part B: debugging.

Each function contains ONE defect. The docstrings are correct; the code is not.
Fix the code and record each root cause in answers.md.

Check your work:
    python -m pytest checks/test_assessment_b.py
"""

import re


def chunk(text, size, overlap):
    """Split text into chunks of `size` characters. Each one starts with the last
    `overlap` characters of the one before. Stop when the end of the text is reached."""
    chunks, start = [], 0
    while True:
        chunks.append(text[start:start + size])
        if start + size >= len(text):
            return chunks
        start += size + overlap


def search(chunks, role, top_k):
    """Return the top_k chunks with the highest score that this role may read."""
    ranked = sorted(chunks, key=lambda c: c["score"], reverse=True)
    return [c for c in ranked[:top_k] if role in c["roles"]]


def invalid_citations(answer, retrieved_ids):
    """Return the citations, such as [a.md#0], that were not retrieved."""
    cited = re.findall(r"\[([^\]]+#\d+)\]", answer)
    return [] if any(c in retrieved_ids for c in cited) else cited


def update_document(index, source, texts):
    """Replace all chunks of a source in the index, {"source#n": text}."""
    for n, text in enumerate(texts):
        index[f"{source}#{n}"] = text


def faithfulness(claims):
    """Return the share of claims that are supported, or None if there are no claims."""
    return sum(claims.values()) / len(claims) if claims else 1.0


def should_answer(scores, threshold):
    """Return True if at least one chunk reaches the threshold."""
    return all(score >= threshold for score in scores)
