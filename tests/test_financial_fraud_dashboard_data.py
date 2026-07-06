from pathlib import Path

from src.financial_fraud.dashboard_data import build_investigation_frame, load_dashboard_dataset
from src.financial_fraud.sample_data import generate_transaction_sample
from src.financial_fraud.train_baseline import persist_training_outputs, train_baseline_model


def test_build_investigation_frame_combines_rows() -> None:
    transactions = generate_transaction_sample(n=3, seed=4)
    outputs = [
        {
            "engine_name": "financial_fraud",
            "model_version": "v1.0.0",
            "risk_score": 0.7,
            "risk_band": "Medium",
            "prediction": 0,
            "confidence": 0.7,
            "top_factors": [],
            "explanation": "test",
            "timestamp_utc": "2026-07-06T10:00:00Z",
        }
        for _ in range(3)
    ]

    merged = build_investigation_frame(transactions, outputs)
    assert len(merged) == 3
    assert "risk_band" in merged.columns


def test_load_dashboard_dataset_fallback_without_artifacts(tmp_path: Path) -> None:
    df, meta = load_dashboard_dataset(n_samples=10, seed=2, models_dir=tmp_path / "missing_models")

    assert len(df) == 10
    assert meta["mode"] == "fallback"
    assert "risk_band" in df.columns
    assert "explanation" in df.columns


def test_load_dashboard_dataset_with_artifacts(tmp_path: Path) -> None:
    model, metadata = train_baseline_model(n_samples=300, random_seed=7)
    models_dir = tmp_path / "models"
    reports_dir = tmp_path / "reports" / "financial_fraud"
    persist_training_outputs(model, metadata, models_dir=models_dir, reports_dir=reports_dir)

    df, meta = load_dashboard_dataset(n_samples=10, seed=2, models_dir=models_dir)
    assert len(df) == 10
    assert meta["mode"] == "model"
    assert meta["model_metadata"] is not None
    assert "confidence" in df.columns
