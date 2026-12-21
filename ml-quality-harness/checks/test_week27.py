import json

import numpy as np
import pytest
from sklearn.datasets import load_breast_cancer

from week27_ml_quality import harness
from week27_ml_quality.exercises import failed_thresholds, fingerprint, population_stability_index


def test_fingerprint():
    assert fingerprint({"a": 1, "b": [2]}) == fingerprint({"b": [2], "a": 1})
    assert fingerprint({"a": 1}) != fingerprint({"a": 2})
    assert len(fingerprint([])) == 64


def test_failed_thresholds():
    assert failed_thresholds({"f1": 0.7}, {"recall": 0.5, "f1": 0.8}) == ["f1", "recall"]
    assert failed_thresholds({"f1": 0.8}, {"f1": 0.8}) == []


def test_population_stability_index():
    assert population_stability_index([0.5, 0.5], [0.5, 0.5]) == 0
    assert population_stability_index([0.5, 0.5], [0.9, 0.1]) == pytest.approx(0.8789, abs=1e-4)
    assert population_stability_index([1.0, 0.0], [0.5, 0.5]) > 0.2


@pytest.mark.parametrize("features, problems", [
    (np.array([[1.0, 2.0]]), 0), (np.array([1.0, 2.0]), 1), (np.empty((0, 3)), 1),
    (np.array([[np.nan, 1.0]]), 1), (np.array([[np.nan, np.inf]]), 2),
])
def test_validate_features(features, problems):
    assert len(harness.validate_features(features)) == problems


@pytest.fixture(scope="module")
def data():
    return load_breast_cancer(return_X_y=True)


def test_run_reports_held_out_results(data):
    report = harness.run(*data)
    assert report["train_rows"] + report["test_rows"] == 569 and report["test_rows"] > 100
    assert report["seed"] == 42 and report["sklearn_version"]
    assert 0.9 < report["model"]["f1"] < 1.0
    assert report["model"]["f1"] > report["baseline"]["f1"]


def test_run_is_reproducible(data):
    assert harness.run(*data, seed=7) == harness.run(*data, seed=7)


def test_run_rejects_invalid_data(data):
    features = data[0].copy()
    features[0, 0] = np.nan
    with pytest.raises(ValueError):
        harness.run(features, data[1])


def test_quality_gate():
    report = {"model": {"f1": 0.8, "recall": 0.95}, "baseline": {"f1": 0.6, "recall": 1.0}}
    assert harness.quality_gate(report, {"f1": 0.8, "recall": 0.9}) == []
    reasons = harness.quality_gate(report, {"f1": 0.9})
    assert len(reasons) == 1 and "f1" in reasons[0]
    report["baseline"]["f1"] = 0.8
    assert len(harness.quality_gate(report, {"f1": 0.8})) == 1


def test_main_writes_report_and_exit_code(tmp_path, monkeypatch):
    monkeypatch.setattr(harness, "MINIMUMS", {"f1": 0.5})
    assert harness.main(["--output-dir", str(tmp_path / "ok")]) == 0
    assert json.loads((tmp_path / "ok" / "report.json").read_text(encoding="utf-8"))["blocked_by"] == []
    monkeypatch.setattr(harness, "MINIMUMS", {"f1": 1.01})
    assert harness.main(["--output-dir", str(tmp_path / "bad")]) == 1
    assert json.loads((tmp_path / "bad" / "report.json").read_text(encoding="utf-8"))["blocked_by"]
