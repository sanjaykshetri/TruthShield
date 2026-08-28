"""Baseline training script for the financial fraud module.

Replace the sample data with a real fraud dataset in Phase 2.
"""

from __future__ import annotations

import json
from pathlib import Path

import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, classification_report, roc_auc_score
from sklearn.model_selection import train_test_split

from src.common import DEFAULT_CONFIG, configure_logging, get_logger
from src.financial_fraud.data_loader import load_transactions_data
from src.financial_fraud.features import BASELINE_FEATURES, build_training_frame, get_feature_matrix

LOGGER = get_logger(__name__)


def train_baseline_model(
    data_source: str = "sample",
    n_samples: int = 5000,
    random_seed: int = DEFAULT_CONFIG.random_seed,
) -> tuple[RandomForestClassifier, dict]:
    """Train baseline model and return model plus metadata."""
    df = load_transactions_data(source=data_source, n_samples=n_samples, seed=random_seed)
    prepared = build_training_frame(df)
    X, y = get_feature_matrix(prepared)

    min_class_count = int(y.value_counts().min())
    stratify_target = y if min_class_count >= 2 else None

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        stratify=stratify_target,
        random_state=random_seed,
    )

    model = RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=random_seed,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    probs = model.predict_proba(X_test)[:, 1]

    metrics = {
        "precision_recall_auc": round(average_precision_score(y_test, probs), 4),
        "roc_auc": round(roc_auc_score(y_test, probs), 4),
        "positive_rate": round(float(y_test.mean()), 4),
        "positive_samples": int(y_test.sum()),
        "test_samples": int(len(y_test)),
    }
    report_text = classification_report(y_test, preds, zero_division=0)

    metadata = {
        "engine_name": "financial_fraud",
        "model_version": DEFAULT_CONFIG.model_version,
        "data_source": data_source,
        "random_seed": random_seed,
        "n_samples": n_samples,
        "features": BASELINE_FEATURES,
        "metrics": metrics,
        "classification_report": report_text,
    }
    return model, metadata


def persist_training_outputs(
    model: RandomForestClassifier,
    metadata: dict,
    models_dir: Path = Path("models"),
    reports_dir: Path = Path("reports") / "financial_fraud",
) -> None:
    """Persist model artifact, metadata, and metric reports to disk."""
    models_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)

    model_path = models_dir / "financial_fraud_baseline.joblib"
    metadata_path = models_dir / "financial_fraud_baseline_metadata.json"
    metrics_report_path = reports_dir / "baseline_metrics.json"
    classification_report_path = reports_dir / "classification_report.txt"

    joblib.dump(model, model_path)

    metadata_payload = {k: v for k, v in metadata.items() if k != "classification_report"}
    metadata_path.write_text(json.dumps(metadata_payload, indent=2), encoding="utf-8")
    metrics_report_path.write_text(json.dumps(metadata["metrics"], indent=2), encoding="utf-8")
    classification_report_path.write_text(metadata["classification_report"], encoding="utf-8")

    LOGGER.info("Saved model artifact: %s", model_path)
    LOGGER.info("Saved model metadata: %s", metadata_path)
    LOGGER.info("Saved metrics report: %s", metrics_report_path)
    LOGGER.info("Saved classification report: %s", classification_report_path)


def main() -> None:
    configure_logging()
    model, metadata = train_baseline_model(n_samples=5000)
    persist_training_outputs(model, metadata)
    print(metadata["classification_report"])
    print("PR-AUC:", metadata["metrics"]["precision_recall_auc"])
    print("ROC-AUC:", metadata["metrics"]["roc_auc"])


if __name__ == "__main__":
    main()
