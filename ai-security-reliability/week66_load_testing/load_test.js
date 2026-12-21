// Week 66 assignment. Start mock_rag_api.py first, then run: k6 run load_test.js
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  // A smoke test: one user for ten seconds.
  vus: 1,
  duration: '10s',
  summaryTrendStats: ['avg', 'med', 'p(95)', 'p(99)', 'max'],
  // TODO 1: add thresholds for http_req_failed and for http_req_duration (p95).
  // TODO 2: replace vus and duration with scenarios: a smoke test, then a load
  //         test that ramps up, stays level and ramps down.
};

export default function () {
  const response = http.post(
    'http://127.0.0.1:8066/ask',
    JSON.stringify({ question: 'How long do refunds take?' }),
    { headers: { 'Content-Type': 'application/json' } },
  );
  // TODO 3: check the status, and that the answer has a citation.
  check(response, { 'status is 200': (r) => r.status === 200 });
  sleep(1);
}
