# Phase 4 project: LLM behaviour analyser

Build a Python tool that runs a prompt suite, captures responses, token usage, latency, errors and model configuration, and compares repeated runs. Keep the project code in this folder.

## What to reuse

| Part | Built in |
|---|---|
| Token budgets | Week 29 |
| Versioned prompts | Week 32 |
| Repeated runs and variation | Week 33 |
| LLM client with retries | Week 34 |
| Structured output, telemetry and run comparison | Week 35 |

## Build requirements

- [ ] Prompts are versioned files, and each has an objective and an expected behaviour
- [ ] Provider code sits behind an interface, so the suite runs with a fake provider
- [ ] Secrets come from environment variables
- [ ] Every call records the model, prompt version, settings, latency, tokens, estimated cost and any error
- [ ] Malformed output is recorded as a failure and never crashes the run
- [ ] Two runs can be compared

## Acceptance criteria

- [ ] All tests run offline, without a paid account
- [ ] One command runs the suite and writes a report
- [ ] A live run has a limit on calls or cost
- [ ] The README states what the results can and cannot show

Replace this brief with your own project README when you finish. State the problem, architecture, setup, evidence and limitations.
