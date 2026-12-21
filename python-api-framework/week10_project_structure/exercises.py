"""Week 10 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week10.py
"""

from pathlib import Path


def module_name(path):
    """Return the import name for a file inside a src folder.

    module_name("src/analyser/cli.py") -> "analyser.cli"
    module_name("src/analyser/__init__.py") -> "analyser"
    """
    raise NotImplementedError


def parse_requirement(line):
    """Split a requirement into (name, version rule).

    parse_requirement("httpx>=0.27,<1") -> ("httpx", ">=0.27,<1")
    parse_requirement("pytest  # tests") -> ("pytest", "")
    """
    raise NotImplementedError


def find_missing(module_names):
    """Return the names that cannot be imported, in order, without importing them.

    Hint: importlib.util.find_spec.
    """
    raise NotImplementedError


def local_file(name):
    """Return the absolute path of a file next to this module.

    The answer must not change when the current working directory changes.
    """
    raise NotImplementedError
