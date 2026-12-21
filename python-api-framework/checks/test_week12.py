import io
import json
import logging

import pytest

from week12_logging_debugging.app_logging import ConfigError, configure_logging, load_config
from week12_logging_debugging.broken_scenarios import first_failure, merge_settings, total_duration
from week12_logging_debugging.exercises import MissingSettingError, log_result, redact, require_setting


def test_require_setting():
    assert require_setting({"API_TOKEN": "x"}, "API_TOKEN") == "x"


@pytest.mark.parametrize("settings", [{"OTHER": "s3cret"}, {"OTHER": "s3cret", "API_TOKEN": ""}])
def test_require_setting_names_the_missing_setting_only(settings):
    with pytest.raises(MissingSettingError, match="API_TOKEN") as caught:
        require_setting(settings, "API_TOKEN")
    assert "s3cret" not in str(caught.value)


def test_redact_nested_copy():
    original = {"url": "/users", "headers": {"Authorization": "Bearer x"}, "api_token": "y"}
    assert redact(original) == {"url": "/users", "headers": {"Authorization": "***"}, "api_token": "***"}
    assert original["headers"]["Authorization"] == "Bearer x"


@pytest.mark.parametrize("status, duration, level", [
    ("PASS", 1000, "INFO"), ("PASS", 1001, "WARNING"), ("FAIL", 5000, "ERROR"), ("SKIP", 0, "INFO"),
])
def test_log_result_levels(status, duration, level, caplog):
    caplog.set_level(logging.DEBUG)
    log_result(logging.getLogger("demo"), "TC-9", status, duration)
    assert [record.levelname for record in caplog.records] == [level]
    assert "TC-9" in caplog.text


def test_json_logging_without_duplicates():
    stream = io.StringIO()
    configure_logging(stream)
    logger = configure_logging(stream)
    logger.info("sent %s", "GET", extra={"context": {"path": "/users"}})
    lines = stream.getvalue().strip().splitlines()
    assert len(lines) == 1
    entry = json.loads(lines[0])
    assert (entry["level"], entry["message"], entry["context"]) == ("INFO", "sent GET", {"path": "/users"})


def test_json_logging_includes_exceptions():
    stream = io.StringIO()
    logger = configure_logging(stream)
    try:
        int("x")
    except ValueError:
        logger.exception("parse failed")
    entry = json.loads(stream.getvalue())
    assert "ValueError" in entry["error"]


def write(tmp_path, text):
    path = tmp_path / "settings.json"
    path.write_text(text, encoding="utf-8")
    return path


def test_load_config(tmp_path):
    path = write(tmp_path, '{"base_url": "http://example.test"}')
    assert load_config(path) == {"base_url": "http://example.test", "timeout_s": 5}


@pytest.mark.parametrize("text", ['{"base', "{}", "[]", '{"base_url": "x", "timeout_s": 0}',
                                  '{"base_url": "x", "timeout_s": "5"}'])
def test_load_config_names_the_bad_file(text, tmp_path):
    with pytest.raises(ConfigError, match="settings.json"):
        load_config(write(tmp_path, text))


def test_load_config_chains_the_original_error(tmp_path):
    with pytest.raises(ConfigError, match="missing.json") as caught:
        load_config(tmp_path / "missing.json")
    assert isinstance(caught.value.__cause__, FileNotFoundError)


def test_merge_settings():
    defaults = {"timeout": 5}
    assert merge_settings(defaults, {"timeout": 9}) == {"timeout": 9}
    assert defaults == {"timeout": 5}


def test_first_failure():
    assert first_failure([{"id": "A", "status": "PASS"}, {"id": "B", "status": "FAIL"}]) == "B"
    assert first_failure([]) is None


def test_total_duration():
    assert total_duration([{"duration_ms": 5}, {}, {"duration_ms": "7"}]) == 12
    with pytest.raises(ValueError):
        total_duration([{"duration_ms": "fast"}])
