"""Monitoring utilities for financial fraud model behavior."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from sklearn.metrics import confusion_matrix, precision_recall_curve, roc_curve

from src.common import DEFAULT_CONFIG, assign_risk_band
from src.financial_fraud.features import build_training_frame
from src.financial_fraud.inference import load_model_artifacts, score_transactions
from src.financial_fraud.sample_data import generate_transaction_sample


def load_metrics_snapshot(
    reports_dir: Path = Path("reports") / "financial_fraud",
) -> dict | None:
    """Load persisted metric snapshot if present."""
    metrics_path = reports_dir / "baseline_metrics.json"
    if not metrics_path.exists():
        return None

    return json.loads(metrics_path.read_text(encoding="utf-8"))


def build_monitoring_dataset(
    n_baseline: int = 500,
    n_current: int = 500,
    baseline_seed: int = 42,
    current_seed: int = 73,
) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    """Create baseline and current windows, with model-backed or fallback scoring."""
    baseline_transactions = generate_transaction_sample(n=n_baseline, seed=baseline_seed)
    current_transactions = generate_transaction_sample(n=n_current, seed=current_seed)

    baseline_labeled = build_training_frame(baseline_transactions)
    current_labeled = build_training_frame(current_transactions)

    try:
        model, metadata = load_model_artifacts()
        baseline_outputs = score_transactions(baseline_labeled, model, metadata)
        current_outputs = score_transactions(current_labeled, model, metadata)

        baseline = _merge_predictions(baseline_labeled, baseline_outputs)
        current = _merge_predictions(current_labeled, current_outputs)

        mode = {
            "mode": "model",
            "warning": None,
            "model_metadata": metadata,
        }
    except FileNotFoundError as exc:
        baseline = _fallback_predictions(baseline_labeled)
        current = _fallback_predictions(current_labeled)
        mode = {
            "mode": "fallback",
            "warning": str(exc),
            "model_metadata": None,
        }

    return baseline, current, mode


def build_confusion_matrix_frame(data: pd.DataFrame) -> pd.DataFrame:
    """Return confusion matrix as a display-ready DataFrame."""
    matrix = confusion_matrix(data["is_fraud"], data["prediction"], labels=[0, 1])
    return pd.DataFrame(
        matrix,
        index=["actual_legit", "actual_fraud"],
        columns=["predicted_legit", "predicted_fraud"],
    )


def build_pr_curve_frame(data: pd.DataFrame) -> pd.DataFrame:
    """Build precision-recall curve points from labels and risk scores."""
    precision, recall, thresholds = precision_recall_curve(data["is_fraud"], data["risk_score"])
    threshold_values = list(thresholds) + [1.0]
    return pd.DataFrame(
        {
            "precision": precision,
            "recall": recall,
            "threshold": threshold_values,
        }
    )


def build_roc_curve_frame(data: pd.DataFrame) -> pd.DataFrame:
    """Build ROC curve points from labels and risk scores."""
    fpr, tpr, thresholds = roc_curve(data["is_fraud"], data["risk_score"])
    return pd.DataFrame(
        {
            "false_positive_rate": fpr,
            "true_positive_rate": tpr,
            "threshold": thresholds,
        }
    )


def build_distribution_frame(data: pd.DataFrame, bins: int = 10) -> pd.DataFrame:
    """Create binned risk-score distribution for charting."""
    clipped = data["risk_score"].clip(0.0, 1.0)
    categories = pd.cut(clipped, bins=bins, include_lowest=True)
    distribution = categories.value_counts().sort_index()
    return pd.DataFrame(
        {
            "bin": [str(bucket) for bucket in distribution.index],
            "count": distribution.values,
        }
    )


def build_drift_summary(baseline: pd.DataFrame, current: pd.DataFrame) -> dict:
    """Compute simple drift indicators between baseline and current windows."""
    feature_shifts = {}
    monitored_features = ["amount", "distance_from_home", "risk_score", "hour"]

    for feature in monitored_features:
        baseline_mean = float(baseline[feature].mean())
        current_mean = float(current[feature].mean())
        denominator = abs(baseline_mean) if abs(baseline_mean) > 1e-9 else 1.0
        pct_shift = ((current_mean - baseline_mean) / denominator) * 100.0
        feature_shifts[feature] = {
            "baseline_mean": round(baseline_mean, 4),
            "current_mean": round(current_mean, 4),
            "percent_shift": round(pct_shift, 2),
        }

    risk_band_shift = {
        "baseline": baseline["risk_band"].value_counts(normalize=True).to_dict(),
        "current": current["risk_band"].value_counts(normalize=True).to_dict(),
    }

    return {
        "feature_mean_shift": feature_shifts,
        "risk_band_distribution": risk_band_shift,
    }


def _merge_predictions(transactions: pd.DataFrame, outputs: list[dict]) -> pd.DataFrame:
    result = transactions.reset_index(drop=True).copy()
    output_frame = pd.DataFrame(outputs).reset_index(drop=True)

    overlapping_columns = [column for column in output_frame.columns if column in result.columns]
    if overlapping_columns:
        result = result.drop(columns=overlapping_columns)

    result = pd.concat([result, output_frame], axis=1)
    return result


def _fallback_predictions(transactions: pd.DataFrame) -> pd.DataFrame:
    fallback = transactions.copy()
    fallback["risk_band"] = fallback["risk_score"].apply(assign_risk_band)
    fallback["prediction"] = (
        fallback["risk_score"] >= DEFAULT_CONFIG.risk_high_threshold
    ).astype(int)
    return fallback
