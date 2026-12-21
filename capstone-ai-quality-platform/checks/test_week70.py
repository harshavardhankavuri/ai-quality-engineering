from pathlib import Path

from checks.documents import find_gaps

PACK = Path(__file__).resolve().parent.parent / "week70_capstone_design" / "design_pack.md"


def test_design_pack_is_complete():
    assert find_gaps(PACK) == []


def test_architecture_names_the_main_parts():
    text = PACK.read_text(encoding="utf-8").lower()
    assert "```mermaid" in text
    for part in ("model", "retrieval", "tool", "storage"):
        assert part in text
