"""A local mock RAG API for load tests. Provided: do not edit.

    POST /ask  {"question": "..."}  ->  {"answer", "timings_ms": {"retrieval", "generation"}}

Only 4 requests can use the fake "model" at the same time, so a queue builds up under
load. About 1 request in 100 returns 503. It listens on this computer only.
"""

import json
import random
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MODEL_SLOTS = threading.Semaphore(4)


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path != "/ask":
            return self.reply(404, {"error": "not found"})
        if random.random() < 0.01:
            return self.reply(503, {"error": "model unavailable"})
        start = time.perf_counter()
        time.sleep(random.uniform(0.01, 0.03))
        retrieved = time.perf_counter()
        with MODEL_SLOTS:
            time.sleep(random.uniform(0.1, 0.3))
        done = time.perf_counter()
        return self.reply(200, {"answer": "Refunds take 5 days [returns.md#1].", "timings_ms": {
            "retrieval": round((retrieved - start) * 1000), "generation": round((done - retrieved) * 1000)}})

    def reply(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("Mock RAG API on http://127.0.0.1:8066 (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", 8066), Handler).serve_forever()
