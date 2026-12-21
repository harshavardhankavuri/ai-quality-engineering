"""Week 1 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week01.py
"""
import sys

def greeting(name):
    """Return a greeting, ignoring spaces around the name.

    greeting("  Asha ") -> "Hello, Asha! Welcome to Python."
    """
    return f"Hello, {name.strip()}! Welcome to Python."


def python_version():
    """Return the running Python version as "major.minor", for example "3.15".

    Read it from the sys module; do not hard-code it.
    """

    major = sys.version_info.major
    minor = sys.version_info.minor
    return f"{major}.{minor}"


def in_virtual_environment():
    """Return True when running inside a virtual environment, otherwise False.

    Hint: compare sys.prefix with sys.base_prefix.
    """
   
    return sys.prefix != sys.base_prefix
