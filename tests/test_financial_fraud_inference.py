import json
from pathlib import Path

import joblib
import pytest

from src.common import validate_risk_output
from src.financial_fraud.data_loader import load_transactions_data
from src.financial_fraud.inference import (
    build_explanation,
    load_model_artifacts,
    score_transactions,
)
from src.financial_fraud.train_baseline import persist_training_outputs, train_baseline_model


def test_score_transactions_returns_contract_payloads(tmp_path: Path) -> None:
    model, metadata = train_baseline_model(n_samples=400, random_seed=7)

    models_dir = tmp_path / "models"
    reports_dir = tmp_path / "reports" / "financial_fraud"
    persist_training_outputs(model, metadata, models_dir=models_dir, reports_dir=reports_dir)

    loaded_model, loaded_metadata = load_model_artifacts(models_dir=models_dir)
    batch = load_transactions_data(source="sample", n_samples=5, seed=99)

    outputs = score_transactions(batch, loaded_model, loaded_metadata)
    assert len(outputs) == 5
    for payload in outputs:
        validate_risk_output(payload)


def test_score_transactions_rejects_missing_columns(tmp_path: Path) -> None:
    model, metadata = train_baseline_model(n_samples=300, random_seed=7)
    batch = load_transactions_data(source="sample", n_samples=4, seed=10).drop(columns=["hour"])

    with pytest.raises(ValueError, match="Missing required transaction columns"):
        score_transactions(batch, model, metadata)


def test_build_explanation_mentions_top_factor() -> None:
    explanation = build_explanation(
        top_factors=[
            {"feature": "amount", "impact": 0.5},
            {"feature": "distance_from_home", "impact": 0.3},
        ],
        risk_score=0.89,
    )
    assert "amount" in explanation
    assert "0.89" in explanation


def test_load_model_artifacts_reads_expected_files(tmp_path: Path) -> None:
    models_dir = tmp_path / "models"
    models_dir.mkdir(parents=True, exist_ok=True)

    model, metadata = train_baseline_model(n_samples=250, random_seed=7)
    joblib.dump(model, models_dir / "financial_fraud_baseline.joblib")
    (models_dir / "financial_fraud_baseline_metadata.json").write_text(
        json.dumps(metadata), encoding="utf-8"
    )

    loaded_model, loaded_metadata = load_model_artifacts(models_dir=models_dir)
    assert loaded_model is not None
    assert loaded_metadata["engine_name"] == "financial_fraud"
