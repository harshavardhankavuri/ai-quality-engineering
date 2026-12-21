from pathlib import Path

import pytest
import yaml

from week18_docker_ci.exercises import ci_exit_code, parse_image, summarise_junit

WEEK = Path(__file__).resolve().parent.parent / "week18_docker_ci"
REPORT = """<testsuites><testsuite>
  <testcase name="a"/><testcase name="b"><failure/></testcase>
  <testcase name="c"><error/></testcase><testcase name="d"><skipped/></testcase>
</testsuite></testsuites>"""


@pytest.mark.parametrize("reference, expected", [
    ("python:3.12-slim", ("python", "3.12-slim")), ("python", ("python", "latest")),
    ("localhost:5000/tests", ("localhost:5000/tests", "latest")),
    ("localhost:5000/tests:v1", ("localhost:5000/tests", "v1")),
])
def test_parse_image(reference, expected):
    assert parse_image(reference) == expected


def test_summarise_junit():
    assert summarise_junit(REPORT) == {"tests": 4, "failed": 2, "skipped": 1}


@pytest.mark.parametrize("tests, failed, skipped, expected", [
    (3, 0, 0, 0), (3, 1, 0, 1), (0, 0, 0, 1), (2, 0, 2, 1), (3, 0, 2, 0),
])
def test_ci_exit_code(tests, failed, skipped, expected):
    assert ci_exit_code({"tests": tests, "failed": failed, "skipped": skipped}) == expected


def instructions():
    lines = (WEEK / "Dockerfile").read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.strip().startswith("#")]


def test_dockerfile_pins_the_base_image():
    base = next(line for line in instructions() if line.upper().startswith("FROM "))
    image = base.split()[1]
    assert ":" in image and not image.endswith(":latest")


def test_dockerfile_installs_before_copying_code():
    text = "\n".join(instructions())
    assert "WORKDIR" in text
    assert text.index("requirements.txt") < text.index("pip install") < text.rindex("COPY")


def test_dockerfile_does_not_run_as_root():
    users = [line.split()[1] for line in instructions() if line.upper().startswith("USER ")]
    assert users and users[-1] not in ("root", "0")


def test_compose_service():
    service = yaml.safe_load((WEEK / "compose.yaml").read_text(encoding="utf-8"))["services"]["tests"]
    assert "build" in service
    assert any("reports" in str(volume) for volume in service["volumes"])
    settings = service["environment"]
    if isinstance(settings, list):
        settings = dict(item.partition("=")[::2] for item in settings)
    value = settings["API_TOKEN"]
    assert not value or str(value).startswith("${"), "Do not write the token in the file"


def workflow():
    return yaml.safe_load((WEEK / "ci.yml").read_text(encoding="utf-8"))


def test_workflow_triggers_and_permissions():
    config = workflow()
    triggers = config.get("on", config.get(True))
    assert "push" in triggers and "pull_request" in triggers
    assert config["permissions"] == {"contents": "read"}


def test_workflow_runs_tests_and_keeps_reports():
    job = next(iter(workflow()["jobs"].values()))
    steps = job["steps"]
    assert "timeout-minutes" in job
    run = next(step for step in steps if "pytest" in step.get("run", ""))
    assert "--junitxml" in run["run"]
    assert not run.get("continue-on-error") and "||" not in run["run"], "Test failures must fail the job"
    upload = next(step for step in steps if "upload-artifact" in step.get("uses", ""))
    assert "always()" in str(upload.get("if")) or "!cancelled()" in str(upload.get("if"))
