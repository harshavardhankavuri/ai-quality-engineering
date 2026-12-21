"""Week 6 assignment: test-case collection.

Run it from the python-foundations folder:
    python week06_lists_tuples/case_collection.py
"""

# Each case is a tuple: (id, name, status, duration_ms)
CASES = [
    ("TC-001", "Login with valid user", "PASS", 420),
    ("TC-002", "Login with wrong password", "PASS", 310),
    ("TC-003", "Search returns results", "FAIL", 1850),
    ("TC-004", "Search with empty query", "PASS", 150),
    ("TC-005", "Add item to basket", "PASS", 640),
    ("TC-006", "Remove item from basket", "FAIL", 720),
    ("TC-007", "Checkout as guest", "SKIP", 0),
    ("TC-008", "Checkout with saved card", "PASS", 2310),
]

# TODO 1: filter the failed tests into a new list.
# TODO 2: sort the cases by duration without changing CASES.
# TODO 3: print the slowest five tests.
# TODO 4: demonstrate append, extend, remove, slicing and a nested list.
# TODO 5: note in notes.md why each case is a tuple but CASES is a list.
