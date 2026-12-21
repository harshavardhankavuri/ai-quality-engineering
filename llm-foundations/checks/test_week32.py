import json

import pytest

from week32_prompt_structure.exercises import build_messages, find_variables, render
from week32_prompt_structure.prompt_library import changed_fields, get_prompt, load_prompts

VALID = {"name": "demo", "version": 1, "objective": "Test", "expected_behaviour": "Works",
         "system": "Be brief.", "user": "Say {word}"}


def test_find_variables():
    assert find_variables("{b} and {a}, {b} again") == ["a", "b"]
    assert find_variables('Return JSON like {{"ok": true}}') == []


def test_render():
    assert render('{{"id": "{id}"}}', id="TC-1") == '{"id": "TC-1"}'


@pytest.mark.parametrize("values, name", [({}, "word"), ({"word": "a", "wrod": "b"}, "wrod")])
def test_render_names_the_problem(values, name):
    with pytest.raises(ValueError, match=name):
        render("Say {word}", **values)


def test_build_messages():
    messages = build_messages("Be brief.", [("2+2?", "4")], "3+3?")
    assert [m["role"] for m in messages] == ["system", "user", "assistant", "user"]
    assert [m["content"] for m in messages] == ["Be brief.", "2+2?", "4", "3+3?"]


def save(folder, filename, **changes):
    (folder / filename).write_text(json.dumps({**VALID, **changes}), encoding="utf-8")


def test_load_and_get(tmp_path):
    for version in (1, 2, 10):
        save(tmp_path, f"demo_v{version}.json", version=version)
    prompts = load_prompts(tmp_path)
    assert get_prompt(prompts, "demo").version == 10
    assert get_prompt(prompts, "demo", 2).version == 2
    for name, version in (("demo", 3), ("other", None)):
        with pytest.raises(KeyError, match=name):
            get_prompt(prompts, name, version)


@pytest.mark.parametrize("changes", [{"version": 0}, {"objective": ""}, {"typo": 1}, {"name": "other"}])
def test_load_names_the_bad_file(changes, tmp_path):
    save(tmp_path, "demo_v1.json", **changes)
    with pytest.raises(ValueError, match="demo_v1.json"):
        load_prompts(tmp_path)


def test_changed_fields(tmp_path):
    save(tmp_path, "demo_v1.json")
    save(tmp_path, "demo_v2.json", version=2, system="Be kind.")
    prompts = load_prompts(tmp_path)
    assert changed_fields(prompts["demo", 1], prompts["demo", 2]) == ["system"]


def test_your_prompt_set():
    prompts = load_prompts()
    names = [name for name, _ in prompts]
    assert len(set(names)) >= 3, "Add extraction, summarisation and question answering"
    assert len(names) > len(set(names)), "Give at least one prompt a second version"
    assert all(find_variables(prompt.user) for prompt in prompts.values())
