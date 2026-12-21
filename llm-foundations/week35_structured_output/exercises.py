"""Week 35 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week35.py
"""


def extract_json(text):
    """Return the JSON object in a model's reply as a dictionary.

    Accept a bare object, or one inside extra words or a ``` code fence. Raise
    ValueError if there is no valid JSON object.
    Hint: json.JSONDecoder().raw_decode(text, index) reads one value from an index.
    """
    raise NotImplementedError


def estimate_cost(input_tokens, output_tokens, input_price, output_price):
    """Return the cost of a call. Prices are per million tokens. Round to 6 decimals."""
    raise NotImplementedError


def check_tool_call(call, tools):
    """Return a list of problems with a tool call. An empty list means it is valid.

    call is {"name": ..., "arguments": {...}}. tools maps each tool name to a
    dictionary of {argument: Python type}; every argument is required. Report an
    unknown tool, and each missing, unexpected or wrongly typed argument by name.
    """
    raise NotImplementedError
