"""Week 14 exercises: choosing test data.

Check your work:
    python -m pytest checks/test_week14.py
"""


def boundary_values(minimum, maximum):
    """Return the six integer boundary values for an inclusive range, in order.

    boundary_values(1, 10) -> [0, 1, 2, 9, 10, 11]
    """
    raise NotImplementedError


def make_case_id(case):
    """Return a readable ID from a dictionary: "method-status".

    make_case_id({"method": "GET", "status": 404}) -> "get-404"
    """
    raise NotImplementedError


def combinations(**options):
    """Return one dictionary for every combination of the options.

    combinations(method=["GET", "PUT"], auth=[True]) ->
        [{"method": "GET", "auth": True}, {"method": "PUT", "auth": True}]
    """
    raise NotImplementedError
