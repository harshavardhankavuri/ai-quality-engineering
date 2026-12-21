"""Week 7 assignment: test-run comparison utility.

Run it from the python-foundations folder:
    python week07_dicts_sets/run_comparison.py
"""

PREVIOUS_RUN = [
    {"id": "API-001", "method": "GET", "path": "/users", "status": "PASS"},
    {"id": "API-002", "method": "POST", "path": "/users", "status": "PASS"},
    {"id": "API-003", "method": "GET", "path": "/orders", "status": "FAIL"},
    {"id": "API-004", "method": "DELETE", "path": "/orders/1", "status": "PASS"},
]

# This run deliberately contains a duplicate ID and a missing status.
CURRENT_RUN = [
    {"id": "API-001", "method": "GET", "path": "/users", "status": "PASS"},
    {"id": "API-002", "method": "POST", "path": "/users", "status": "FAIL"},
    {"id": "API-002", "method": "POST", "path": "/users", "status": "FAIL"},
    {"id": "API-003", "method": "GET", "path": "/orders", "status": "PASS"},
    {"id": "API-005", "method": "GET", "path": "/health"},
]

# TODO 1: remove duplicate test IDs.
# TODO 2: group the tests in each run by status, handling a missing status.
# TODO 3: find tests present in one run but missing from the other.
# TODO 4: print a readable comparison.
