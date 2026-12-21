# Week 62: AI risk management and threat modelling

**Learn:** NIST AI RMF concepts, intended use, stakeholders, harms, likelihood and impact, and risk treatment.

**Read:** [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework), [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/), [MITRE ATLAS](https://atlas.mitre.org/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week62.py
```

## 2. Assignment

Files: [threat_model.md](threat_model.md), [risk_register.json](risk_register.json) and [risk_register.py](risk_register.py)

1. Create a threat model for your RAG assistant and agent.
2. Complete the register validator.
3. Extend the register from 1 risk to at least 8. Rank them, and define a mitigation, an owner and a test for each.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
risks = {"leak": (2, 5), "slow answer": (5, 1), "wrong refund": (3, 4)}
print(sorted(risks, key=lambda name: -risks[name][0] * risks[name][1]))
```

<details><summary>Answer</summary>

```text
['wrong refund', 'leak', 'slow answer']
```

Scores are 12, 10 and 5. Multiplying can also hide a rare disaster among medium risks, so look at a high impact on its own as well.

</details>

**Question 2**

```python
register = [{"risk": "injection", "test": ""}, {"risk": "leak", "test": "test_leak"}]
print([r["risk"] for r in register if not r["test"]])
```

<details><summary>Answer</summary>

```text
['injection']
```

A risk without test evidence is an assumption. Make the gap visible.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What are the four functions of the NIST AI RMF? Give an example of each for your project.
2. What is the difference between mitigating, accepting, transferring and avoiding a risk?
3. Which risks come from the model, and which from the system around it?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Each risk is linked to a system component, an owner, a mitigation and test evidence
- [ ] Risks are ranked by likelihood and impact
