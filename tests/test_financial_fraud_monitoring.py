import json
from pathlib import Path

from src.financial_fraud.monitoring import (
    build_confusion_matrix_frame,
    build_distribution_frame,
    build_drift_summary,
    build_monitoring_dataset,
    build_pr_curve_frame,
    build_roc_curve_frame,
    load_metrics_snapshot,
)


def test_load_metrics_snapshot_returns_none_when_missing(tmp_path: Path) -> None:
    assert load_metrics_snapshot(reports_dir=tmp_path) is None


def test_load_metrics_snapshot_reads_json(tmp_path: Path) -> None:
    reports_dir = tmp_path / "financial_fraud"
    reports_dir.mkdir(parents=True, exist_ok=True)
    payload = {"precision_recall_auc": 0.5, "roc_auc": 0.8}
    (reports_dir / "baseline_metrics.json").write_text(json.dumps(payload), encoding="utf-8")

    loaded = load_metrics_snapshot(reports_dir=reports_dir)
    assert loaded == payload


def test_build_monitoring_dataset_returns_expected_modes() -> None:
    baseline, current, meta = build_monitoring_dataset(n_baseline=50, n_current=50)
    assert len(baseline) == 50
    assert len(current) == 50
    assert meta["mode"] in {"model", "fallback"}
    assert "prediction" in current.columns


def test_monitoring_chart_frames_are_non_empty() -> None:
    _, current, _ = build_monitoring_dataset(n_baseline=60, n_current=60)

    confusion = build_confusion_matrix_frame(current)
    pr_curve = build_pr_curve_frame(current)
    roc_curve = build_roc_curve_frame(current)
    distribution = build_distribution_frame(current)

    assert not confusion.empty
    assert not pr_curve.empty
    assert not roc_curve.empty
    assert not distribution.empty


def test_build_drift_summary_contains_expected_keys() -> None:
    baseline, current, _ = build_monitoring_dataset(n_baseline=80, n_current=80)
    summary = build_drift_summary(baseline, current)

    assert "feature_mean_shift" in summary
    assert "risk_band_distribution" in summary
    assert "risk_score" in summary["feature_mean_shift"]
