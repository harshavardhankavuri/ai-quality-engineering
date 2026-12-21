"""Week 16 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week16.py
"""


def missing_required(schema, payload):
    """Return the required keys missing from payload, sorted.

    schema is a JSON Schema dictionary. Its "required" list is optional.
    """
    raise NotImplementedError


def wrong_types(schema, payload):
    """Return the keys in payload whose type does not match the schema, sorted.

    Support "string", "integer", "number" and "boolean". Remember that in
    Python, True is also an int. Ignore keys the schema does not describe.
    """
    raise NotImplementedError


def error_fields(error):
    """Return the dotted field names in a Pydantic ValidationError, in order.

    A problem in the nested field user.address.city gives "user.address.city".
    Hint: error.errors() and each item's "loc".
    """
    raise NotImplementedError
