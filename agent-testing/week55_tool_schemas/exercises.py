"""Week 55 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week55.py
"""


def tool_definition(name, args_model):
    """Return {"name", "description", "parameters"} for a tool.

    The description is the model's docstring without outer spaces. parameters is its
    JSON Schema. Raise ValueError if there is no docstring: the LLM needs one.
    """
    raise NotImplementedError


def describe_errors(error):
    """Turn a Pydantic ValidationError into one line for the model.

    Format: "field: message; field: message". Do not include the input values.
    """
    raise NotImplementedError


def limit_output(items, max_items):
    """Return {"items": [...], "omitted": number} with at most max_items items.

    Telling the model what was left out stops it from claiming that it saw everything.
    """
    raise NotImplementedError
