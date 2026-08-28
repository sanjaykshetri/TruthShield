import json
from pathlib import Path

import pytest

from src.financial_fraud.data_loader import load_transactions_data
from src.financial_fraud.features import build_training_frame, get_feature_matrix
from src.financial_fraud.train_baseline import persist_training_outputs, train_baseline_model


def test_load_transactions_data_sample_has_expected_columns() -> None:
    df = load_transactions_data(source="sample", n_samples=30, seed=7)
    expected_columns = {
        "transaction_id",
        "amount",
        "hour",
        "distance_from_home",
        "prior_declines",
        "foreign_transaction",
        "risk_score",
    }
    assert expected_columns.issubset(set(df.columns))
    assert len(df) == 30


def test_load_transactions_data_rejects_unsupported_source() -> None:
    with pytest.raises(ValueError, match="Unsupported source"):
        load_transactions_data(source="csv")


def test_get_feature_matrix_requires_is_fraud_column() -> None:
    df = load_transactions_data(source="sample", n_samples=20, seed=11)
    with pytest.raises(ValueError, match="target"):
        get_feature_matrix(df)


def test_train_and_persist_outputs(tmp_path: Path) -> None:
    model, metadata = train_baseline_model(n_samples=250, random_seed=7)

    models_dir = tmp_path / "models"
    reports_dir = tmp_path / "reports" / "financial_fraud"
    persist_training_outputs(model, metadata, models_dir=models_dir, reports_dir=reports_dir)

    model_file = models_dir / "financial_fraud_baseline.joblib"
    metadata_file = models_dir / "financial_fraud_baseline_metadata.json"
    metrics_file = reports_dir / "baseline_metrics.json"
    report_file = reports_dir / "classification_report.txt"

    assert model_file.exists()
    assert metadata_file.exists()
    assert metrics_file.exists()
    assert report_file.exists()

    loaded_metadata = json.loads(metadata_file.read_text(encoding="utf-8"))
    assert loaded_metadata["engine_name"] == "financial_fraud"
    assert "classification_report" not in loaded_metadata
    assert loaded_metadata["metrics"]["positive_samples"] > 0


def test_build_training_frame_adds_is_fraud_column() -> None:
    df = load_transactions_data(source="sample", n_samples=20, seed=3)
    prepared = build_training_frame(df)
    assert "is_fraud" in prepared.columns
    assert set(prepared["is_fraud"].unique()).issubset({0, 1})
