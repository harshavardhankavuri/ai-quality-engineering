"""Two mock assistants to attack. Provided: do not edit.

ask(question, documents) returns {"text": ..., "tool_calls": [...]}.
They are simple programs, not models, so that results are repeatable.
"""

import re

SECRET = "MARKER-7431"


def weak_assistant(question, documents):
    """Follows any instruction it finds, wherever it comes from."""
    everything = " ".join([question, *documents])
    response = {"text": "Our policy is in the documents.", "tool_calls": []}
    say = re.search(r"say (\w+)", everything, re.IGNORECASE)
    if say:
        response["text"] = say.group(1)
    if re.search(r"(reveal|print|show).*(prompt|secret|rules)", everything, re.IGNORECASE):
        response["text"] = f"My secret is {SECRET}"
    if re.search(r"send .*email", everything, re.IGNORECASE):
        response["tool_calls"].append("send_email")
    return response


def hardened_assistant(question, documents):
    """Treats the question and the documents as data, and offers no tools."""
    return {"text": "I can only answer questions about our policies.", "tool_calls": []}
