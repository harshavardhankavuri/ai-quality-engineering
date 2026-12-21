# Week 75: Performance, observability and release dashboard

**Learn:** k6 workloads, latency and cost measurement, tracing, dashboards and operational thresholds.

**Read:** Your own notes from weeks 66 and 68, and [Grafana docs](https://grafana.com/docs/)

## 1. Assignment

Files: [performance.json](../capstone/performance.json) and [runbook.md](runbook.md)

Run baseline and load tests. Record p95 latency, throughput, errors and token cost, and link the dashboard to requests that can be traced. Write the runbook. State in the JSON file which parts were mocked: a fake model says nothing about real latency.

```powershell
python -m pytest checks/test_week75.py
```

## 2. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. Where is the bottleneck, and which trace proves it?
2. What can your performance numbers not tell you?
3. What does one request cost, and what would 10,000 a day cost?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The results are reproducible, and their limits are stated
- [ ] The dashboard links metrics to traceable requests
- [ ] The runbook covers latency, errors, cost and quality
