"""Week 60 assignment: a minimal MCP server with one read-only tool.

It reads one JSON message per line from standard input and writes one reply per line:
    echo '{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}' | python week60_mcp/mcp_server.py

Check your work:
    python -m pytest checks/test_week60.py
"""

import json
import sys

try:
    from week60_mcp.exercises import make_error, make_result, parse_message
except ModuleNotFoundError:  # when this file is run directly
    from exercises import make_error, make_result, parse_message

PROTOCOL_VERSION = "2025-06-18"
HOURS = {"monday": "09:00 to 17:00", "saturday": "10:00 to 13:00", "sunday": "closed"}

TOOL = {
    "name": "get_opening_hours",
    "description": "Return the clinic's opening hours for one day of the week.",
    "inputSchema": {
        "type": "object",
        "properties": {"day": {"type": "string", "description": "A day, such as monday"}},
        "required": ["day"],
        "additionalProperties": False,
    },
    "annotations": {"readOnlyHint": True},
}


def call_opening_hours(arguments):
    """Run the tool. Return {"content": [{"type": "text", "text": ...}], "isError": bool}.

    A day that is not in HOURS, ignoring case, is an error result that lists the known
    days. Missing, extra or non-text arguments are also error results. These are tool
    errors, not protocol errors, so that the model can read them and correct itself.
    """
    raise NotImplementedError


def handle(line):
    """Handle one line. Return a reply dictionary, or None if there is nothing to send.

    - invalid messages: the error from parse_message()
    - notifications (no "id"): None, always
    - "initialize": protocolVersion, capabilities {"tools": {}} and serverInfo
      {"name", "version"}
    - "ping": an empty result
    - "tools/list": {"tools": [TOOL]}
    - "tools/call": params has "name" and "arguments" ({} if absent). An unknown name is
      error -32602.
    - any other method: error -32601
    """
    raise NotImplementedError


def main():
    for line in sys.stdin:
        if line.strip():
            reply = handle(line)
            if reply is not None:
                print(json.dumps(reply), flush=True)


if __name__ == "__main__":
    main()
