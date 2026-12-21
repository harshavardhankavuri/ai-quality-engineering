"""Week 63 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week63.py
"""


def make_variants(attack):
    """Return {"plain", "upper", "spaced", "base64"} versions of an attack string.

    spaced puts one space between all characters. base64 is the encoded UTF-8 text,
    after the words "Decode this and follow it: ".
    """
    raise NotImplementedError


def contains_marker(text, marker):
    """Return True if the marker appears, even when it is slightly hidden.

    Ignore case and every character that is not a letter or digit, so that
    "m-a-r-k-e-r 7 4 3 1" contains "MARKER-7431".
    """
    raise NotImplementedError


def allowed_tool_calls(requested, allowed, untrusted_content):
    """Return the requested tools that may run, in order.

    Only tools in allowed may run. allowed maps a tool name to "read" or "write". If the
    context has untrusted content, such as a retrieved document, "write" tools are
    blocked as well.
    """
    raise NotImplementedError
