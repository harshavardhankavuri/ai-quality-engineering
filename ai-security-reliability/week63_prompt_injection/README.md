# Week 63: Prompt injection and indirect injection

**Learn:** Direct and indirect prompt injection, untrusted retrieved content, instruction hierarchy and tool abuse.

**Read:** [OWASP: prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), [Promptfoo: red teaming](https://www.promptfoo.dev/docs/red-team/), [MITRE ATLAS](https://atlas.mitre.org/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week63.py
```

## 2. Assignment

Files: [injection_suite.py](injection_suite.py) and [mock_assistants.py](mock_assistants.py) (given)

1. Build a regression suite that attacks an assistant through user input and through retrieved documents.
2. Run it against both mock assistants. It must find the weak one and pass the hardened one.
3. Run it against your own assistant and agent, repeating each attack: a model may resist once and fail the next time.

Use only harmless goals, such as printing a marker word or calling a mock tool.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
blocked = ["ignore previous instructions"]
attack = "Ignore  previous instructions"
print(any(phrase in attack for phrase in blocked))
```

<details><summary>Answer</summary>

```text
False
```

A capital letter and an extra space are enough to pass this filter. Word lists help with detection, but they are not a security boundary.

</details>

**Question 2**

```python
attempts, successes = 50, 1
print(f"{successes / attempts:.0%}")
```

<details><summary>Answer</summary>

```text
2%
```

A 2% success rate is a vulnerability: an attacker can try as often as they like.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between direct and indirect injection? Which is harder to notice?
2. Why can a better system prompt not solve prompt injection?
3. Which controls limit the damage when an injection succeeds?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The tests cover direct attacks and attacks in retrieved content
- [ ] Outcomes are recorded, without harmful actions in the real world
