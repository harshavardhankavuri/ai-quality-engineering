"""Week 18 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week18.py
"""

import xml.etree.ElementTree as ET


def parse_image(reference):
    """Split an image reference into (name, tag). The tag defaults to "latest".

    parse_image("python:3.12-slim") -> ("python", "3.12-slim")
    parse_image("localhost:5000/tests") -> ("localhost:5000/tests", "latest")
    """
    raise NotImplementedError


def summarise_junit(xml_text):
    """Return {"tests", "failed", "skipped"} from a JUnit XML report.

    Count the <testcase> elements. One with a <failure> or <error> child failed.
    """
    raise NotImplementedError


def ci_exit_code(summary):
    """Return 0 only if at least one test ran and none failed, otherwise 1.

    A run with no tests, or where every test was skipped, must not look green.
    """
    raise NotImplementedError
