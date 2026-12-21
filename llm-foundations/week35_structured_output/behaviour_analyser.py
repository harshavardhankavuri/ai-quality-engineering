"""Week 35 assignment: the LLM behaviour analyser.

Run it from the llm-foundations folder:
    python week35_structured_output/behaviour_analyser.py

Check your work:
    python -m pytest checks/test_week35.py
"""

import time
from dataclasses import dataclass
from typing import Literal, Protocol

from pydantic import BaseModel, ConfigDict, Field

try:
    from week35_structured_output.exercises import extract_json
except ModuleNotFoundError:  # when this file is run directly
    from exercises import extract_json


@dataclass(frozen=True)
class Reply:
    """What every provider returns."""

    text: str
    input_tokens: int
    output_tokens: int


class Provider(Protocol):
    """Any model provider. Only classes like this may know about a specific API."""

    model: str

    def complete(self, prompt):
        """Return a Reply, or raise an exception."""


class FakeProvider:
    """Returns prepared texts in order. An exception in the list is raised instead."""

    model = "fake-1"

    def __init__(self, outputs):
        self._outputs = iter(outputs)

    def complete(self, prompt):
        output = next(self._outputs)
        if isinstance(output, Exception):
            raise output
        return Reply(output, len(prompt.split()), len(output.split()))


class BugReport(BaseModel):
    """The structured result.

    title: text, 1 to 80 characters
    severity: "low", "medium", "high" or "critical"
    steps: a list of text, with at least one item
    Unknown fields are rejected.
    """

    pass


def analyse(provider, prompt, prompt_version, case_id, clock=time.perf_counter):
    """Make one call and return a telemetry record. Never raise.

    Keys: "case_id", "model", "prompt_version", "latency_ms", "input_tokens",
    "output_tokens", "status", "data", "error".

    status: "ok"; "invalid_output" (no JSON, or it breaks the BugReport schema);
    or "provider_error" (complete() raised).
    data: the validated report as a dictionary, or None.
    error: None, or text that includes the exception type.
    Tokens are 0 after a provider error. Measure latency by calling clock(), which
    returns seconds, just before and just after the provider call.
    """
    raise NotImplementedError


def summarise(records):
    """Return "calls", "success_rate", "median_latency_ms", "total_tokens" and "errors".

    success_rate runs from 0.0 to 1.0. errors maps each failing status to its
    count. With no records, the numbers are 0 and errors is {}.
    """
    raise NotImplementedError


def compare_runs(before, after):
    """Compare two lists of records by case_id.

    Return {"fixed": [...], "broken": [...], "changed": [...]}, each sorted.
    fixed: now "ok" but was not. broken: was "ok" but is not now. changed: "ok" in
    both, with different data. Ignore cases that are missing from either run.
    """
    raise NotImplementedError


def main():
    good = '{"title": "Login fails", "severity": "high", "steps": ["Open the app", "Log in"]}'
    provider = FakeProvider([good, "Sorry, I cannot help.", TimeoutError("too slow")])
    records = [analyse(provider, "Extract the bug report", 1, f"case-{n}") for n in range(3)]
    for record in records:
        print(record)
    print(summarise(records))


if __name__ == "__main__":
    main()
