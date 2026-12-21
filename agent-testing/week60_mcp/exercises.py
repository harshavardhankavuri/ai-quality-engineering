"""Week 60 exercises: JSON-RPC 2.0 messages, which MCP uses, and a safe file path.

Check your work:
    python -m pytest checks/test_week60.py
"""

import json
from pathlib import Path


def make_result(request_id, result):
    """Return a JSON-RPC success reply as a dictionary: jsonrpc "2.0", id and result."""
    raise NotImplementedError


def make_error(request_id, code, message):
    """Return a JSON-RPC error reply: jsonrpc "2.0", id and error {"code", "message"}."""
    raise NotImplementedError


def parse_message(line):
    """Parse one line of text. Return (message, None) or (None, error reply).

    Not valid JSON: code -32700 and an id of None.
    Not a dictionary, jsonrpc is not "2.0" or method is not text: code -32600. Use the
    id from the message if there is one, otherwise None.
    """
    raise NotImplementedError


def safe_path(folder, name):
    """Return the full path of a file inside the folder.

    Raise PermissionError if the name leads outside it, for example "../secret.txt" or
    an absolute path. Hint: Path.resolve() and Path.is_relative_to().
    """
    raise NotImplementedError
