import json

import pytest

from week09_files_json.exercises import (
    csv_to_records,
    read_test_ids,
    require_field,
    save_json,
    to_int,
)


@pytest.mark.parametrize("text, expected", [("42", 42), (" 7 ", 7), ("abc", 0), ("", 0)])
def test_to_int(text, expected):
    assert to_int(text) == expected


def test_to_int_uses_given_default():
    assert to_int("abc", default=-1) == -1


def test_to_int_does_not_hide_unexpected_errors():
    with pytest.raises(TypeError):
        to_int(["not", "text"])


def test_require_field_returns_value():
    assert require_field({"id": "TC-1", "note": None}, "id") == "TC-1"
    assert require_field({"id": "TC-1", "note": None}, "note") is None


def test_require_field_names_missing_field():
    with pytest.raises(ValueError, match="status"):
        require_field({"id": "TC-1"}, "status")


def test_read_test_ids(tmp_path):
    path = tmp_path / "ids.txt"
    path.write_text("# smoke tests\nTC-1\n\n  TC-2  \n", encoding="utf-8")
    assert read_test_ids(path) == ["TC-1", "TC-2"]


def test_save_json_creates_folders(tmp_path):
    path = tmp_path / "new" / "folder" / "data.json"
    save_json({"total": 2}, path)
    text = path.read_text(encoding="utf-8")
    assert json.loads(text) == {"total": 2}
    assert '\n  "total"' in text, "The JSON should be indented by 2 spaces"


def test_csv_to_records(tmp_path):
    path = tmp_path / "run.csv"
    path.write_text('id,name,duration_ms\nTC-1,"Search, then filter",120\n', encoding="utf-8")
    assert csv_to_records(path) == [
        {"id": "TC-1", "name": "Search, then filter", "duration_ms": 120}
    ]
