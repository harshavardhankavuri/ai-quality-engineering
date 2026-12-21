# Week 65: Unsafe outputs and output handling

**Learn:** Unsafe content, untrusted model output, HTML, SQL and command injection risks, and downstream validation.

**Read:** [OWASP: improper output handling](https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/), [OWASP: XSS prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week65.py
```

## 2. Assignment

File: [output_safety.py](output_safety.py)

Treat generated text as untrusted input. Pass generated strings to a mock page, a mock database and a mock command runner, and make sure that each one is escaped, validated or refused. Nothing that a model writes is ever executed.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import html
print(html.escape('<img src=x onerror="alert(1)">'))
```

<details><summary>Answer</summary>

```text
&lt;img src=x onerror=&quot;alert(1)&quot;&gt;
```

The browser shows the text instead of running it. Escape at the moment of output, for the place where the text is used.

</details>

**Question 2**

```python
from urllib.parse import urlparse
for link in ("https://example.com/a", "javascript:alert(1)", "//evil.test/a"):
    print(repr(urlparse(link).scheme), repr(urlparse(link).hostname))
```

<details><summary>Answer</summary>

```text
'https' 'example.com'
'javascript' None
'' 'evil.test'
```

Escaping does not make a `javascript:` link safe. Allow only the schemes and hosts that you expect.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Why is model output untrusted even when the prompt was safe?
2. Why is an allowlist safer than a blocklist?
3. Who should validate the output: the application that calls the model, or the system that receives the text?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Generated output is always treated as untrusted
- [ ] Downstream systems validate and encode it for their own context
