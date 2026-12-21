import re
from pathlib import Path

from checks.documents import find_gaps

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "capstone" / "README.md"


def test_readme_is_complete():
    assert find_gaps(README) == []
    text = README.read_text(encoding="utf-8")
    for heading in ("Problem", "Architecture", "Set up", "Run the tests", "Results", "Limitations"):
        assert f"## {heading}" in text
    assert "```" in text, "Show the commands"
    assert len(text.split()) >= 200


def test_readme_links_work():
    for target in re.findall(r"\]\((?!https?://|#|mailto:)([^)#]+)", README.read_text(encoding="utf-8")):
        assert (README.parent / target).exists(), f"Broken link: {target}"


def test_demo_takes_5_to_8_minutes():
    path = ROOT / "week76_portfolio" / "demo_script.md"
    assert find_gaps(path) == []
    parts = path.read_text(encoding="utf-8").split("## Plan B")[0]
    minutes = re.findall(r"^\|[^|]+\|\s*(\d+(?:\.\d+)?)\s*\|", parts, re.MULTILINE)
    assert 5 <= sum(map(float, minutes)) <= 8
