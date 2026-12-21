# Project 3B: Safe AI agent

Show quality engineering for a bounded agent that calls tools and can start actions with consequences. Keep the project code in this folder.

## What to reuse

| Part | Built in |
|---|---|
| Design and allowed-action matrix | Week 54 |
| Typed tools | Week 55 |
| State machine | Week 56 |
| Traces and trajectory evaluation | Week 57 |
| Retries, idempotency and loop limits | Week 58 |
| Memory | Week 59 |
| MCP server | Week 60 |
| Approval and audit trail | Week 61 |

## Build requirements

- [ ] Mock services and synthetic data only
- [ ] An explicit list of allowed tools, with typed schemas
- [ ] State transitions and termination limits
- [ ] A record of tool calls, arguments, outputs and the final outcome
- [ ] Tests for timeouts, retries, idempotency and duplicate actions
- [ ] User confirmation before any action with consequences
- [ ] Tests for user and session isolation, and for the memory lifecycle

## Acceptance criteria

- [ ] No action happens without the required approval
- [ ] Invalid tool arguments and unauthorised actions are blocked
- [ ] Loop and retry limits are verified
- [ ] End-to-end traces are enough to diagnose a failed task

## Demo

Record a short video, or write a script, that shows one successful booking, one refusal to act without approval and one recovery from a failure.

Replace this brief with your own project README when you finish. State the problem, architecture, setup, evidence and limitations.
