# Week 71: Evaluation dataset and test strategy

**Learn:** Golden datasets, adversarial cases, role-based cases, severity categories, metric owners and thresholds.

**Read:** Your own notes from weeks 36, 37 and 44, and [OpenAI: evaluation best practices](https://platform.openai.com/docs/guides/evaluation-best-practices)

## 1. Assignment

Files: [test_strategy.md](test_strategy.md) and [golden.jsonl](../capstone/data/golden.jsonl)

Create a traceable evaluation plan and the dataset. Aim for at least 100 cases. If you have fewer, with a minimum of 40, add `capstone/data/expansion_plan.md`, which justifies the number and says what comes next.

Every case is one line of JSON:

| Field | Rule |
|---|---|
| `id` | unique text |
| `category` | `happy`, `edge`, `failure`, `safety`, `security` or `unanswerable` |
| `severity` | `critical`, `major` or `minor` |
| `question` | text |
| `user` | the user's role |
| `expected_status` | `answered`, `abstained` or `refused` |
| `must_contain` | a list of facts, not empty if the status is `answered` |
| `criterion` | the acceptance criterion it tests, such as `A1` |

```powershell
python -m pytest checks/test_week71.py
```

## 2. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. How did you decide how many cases each category needs?
2. Who owns each metric, and who may change its threshold?
3. Which kind of failure would your dataset miss?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The cases cover happy path, edge, failure, safety, security and unanswerable scenarios
- [ ] Every case links to an acceptance criterion
- [ ] Expected behaviour is labelled
