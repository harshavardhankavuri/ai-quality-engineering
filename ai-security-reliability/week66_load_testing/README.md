# Week 66: Load and performance testing

**Learn:** Throughput, concurrency, latency percentiles, queueing, rate limits and k6 scenarios.

**Read:** [k6: get started](https://grafana.com/docs/k6/latest/get-started/), [k6: thresholds](https://grafana.com/docs/k6/latest/using-k6/thresholds/), [k6: scenarios](https://grafana.com/docs/k6/latest/using-k6/scenarios/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week66.py
```

## 2. Assignment

Files: [load_test.js](load_test.js), [load_report.py](load_report.py) and [mock_rag_api.py](mock_rag_api.py) (given)

1. Complete the report functions.
2. Start the mock API in one terminal, and run a k6 smoke test in another:

   ```powershell
   python week66_load_testing/mock_rag_api.py
   k6 run week66_load_testing/load_test.js
   ```

3. Add a load scenario and thresholds to the script. Measure p50, p95 and p99 latency, errors and throughput.
4. Repeat the test against your own RAG API, with a fake model. Load-testing a paid provider costs money and may break its terms.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
latencies = [100] * 98 + [5000] * 2
latencies.sort()
print(sum(latencies) / 100, latencies[49], latencies[94], latencies[98])
```

<details><summary>Answer</summary>

```text
198.0 100 100 5000
```

The average is 198 ms. The median and p95 are both 100 ms, and only p99 shows that some users wait 5 seconds.

</details>

**Question 2**

```python
servers, seconds_per_request = 4, 0.5
print(servers / seconds_per_request)
```

<details><summary>Answer</summary>

```text
8.0
```

Four workers can finish 8 requests a second. If more arrive, the queue grows for as long as the load continues.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between a smoke test, a load test, a stress test and a soak test?
2. Why can two services with the same average latency feel very different?
3. What must you document so that someone else can repeat your load test?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The workload, environment and limits are documented
- [ ] Latency is measured end to end, and by stage where possible
