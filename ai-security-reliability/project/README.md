# Project 4: AI security and reliability suite

Show release-readiness testing for security, resilience and performance. Apply it to your own RAG assistant and agent. Keep the project code in this folder.

## What to reuse

| Part | Built in |
|---|---|
| Threat model and risk register | Week 62 |
| Prompt-injection suite | Week 63 |
| Leak and access-control tests | Week 64 |
| Output-safety tests | Week 65 |
| Load tests and baseline | Week 66 |
| Failure-injection suite | Week 67 |
| Telemetry, dashboard and runbook | Week 68 |
| Release gate and rollback plan | Week 69 |

## Build requirements

- [ ] Threat model and risk register, linked to test evidence
- [ ] Direct and indirect prompt-injection tests
- [ ] Synthetic secret leakage and access-control tests
- [ ] Output validation and tests for unsafe downstream handling
- [ ] k6 load tests with latency percentiles
- [ ] Failure injection for provider and vector-store outages
- [ ] Observability for traces, errors, tokens, cost and latency

## Acceptance criteria

- [ ] Every critical risk has a fix, or an explicit decision that blocks release
- [ ] The performance workload and environment are documented
- [ ] Each high-priority risk has traceable evidence
- [ ] The runbook and rollback approach are documented

Replace this brief with your own project README when you finish. State the problem, architecture, setup, evidence and limitations.
