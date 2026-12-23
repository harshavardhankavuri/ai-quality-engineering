# Week 04 notes

Hours spent: 2

Confidence (1 to 5): 5

## Decision table



| # | Status code | Response time | Expected outcome | Reason | Actual outcome |
|---|---:|---:|---|---|---|
| 1 | 200 | 120 ms | PASS | Successful status and fast response | — |
| 2 | 200 | 1200 ms | INVESTIGATE | Successful status, but response is slow | — |
| 3 | 503 | 120 ms | INVESTIGATE | Server error status (`5xx`) | — |
| 4 | 404 | 120 ms | FAIL | Client error status (`4xx`) | — |
| 5 | 302 | 120 ms | FAIL | Redirect status (`3xx`), assumed unexpected | — |
| 6 | 200 | 500 ms | PASS | Successful status at the assumed response-time limit | — |

## Explain without notes

1. **How do you turn a decision table into test cases?**
Turn each distinct rule in the decision table into at least one test case. Set the inputs to match that rule, then check that the program returns the expected result. Include boundary cases and invalid inputs where the table covers them.
2. **When do separate `if` statements behave differently from `if`/`elif`?**
Separate `if` statements each check their condition, so more than one branch can run. With `if`/`elif`, Python stops after the first condition that is true, so only one branch runs. Use separate `if`s when conditions can apply together; use `if`/`elif` when the cases are mutually exclusive.
3. **How can you simplify deeply nested conditions?**
simplify deeply nested conditions by combining related checks with and or or, and using if/`elif`/`else` for mutually exclusive cases. Keep each condition focused so the branches are easy to follow.
## Predictions I got wrong, and why

## Gaps to revisit

## Next step
