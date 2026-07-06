"""Inference service for the financial fraud engine."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

from src.common import DEFAULT_CONFIG, assign_risk_band, validate_risk_output
from src.financial_fraud.features import BASELINE_FEATURES


def load_model_artifacts(
    models_dir: Path = Path("models"),
) -> tuple[RandomForestClassifier, dict]:
    """Load trained model and metadata from disk."""
    model_path = models_dir / "financial_fraud_baseline.joblib"
    metadata_path = models_dir / "financial_fraud_baseline_metadata.json"

    if not model_path.exists():
        raise FileNotFoundError(
            f"Model artifact not found at {model_path}. Run training first."
        )

    if not metadata_path.exists():
        raise FileNotFoundError(
            f"Model metadata not found at {metadata_path}. Run training first."
        )

    model = joblib.load(model_path)
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    return model, metadata


def score_transactions(
    transactions: pd.DataFrame,
    model: RandomForestClassifier,
    metadata: dict,
) -> list[dict]:
    """Score transactions and return standardized risk outputs."""
    if transactions.empty:
        return []

    _validate_input_columns(transactions)
    features = metadata.get("features", BASELINE_FEATURES)
    feature_frame = transactions[features]

    probabilities = model.predict_proba(feature_frame)[:, 1]
    predictions = model.predict(feature_frame)

    outputs: list[dict] = []
    for idx, row in transactions.iterrows():
        probability = float(probabilities[transactions.index.get_loc(idx)])
        prediction = int(predictions[transactions.index.get_loc(idx)])
        confidence = probability if prediction == 1 else 1.0 - probability

        top_factors = build_top_factors(
            row=row,
            feature_names=features,
            model=model,
            max_factors=3,
        )

        payload = {
            "engine_name": metadata.get("engine_name", "financial_fraud"),
            "model_version": metadata.get("model_version", DEFAULT_CONFIG.model_version),
            "risk_score": round(probability, 4),
            "risk_band": assign_risk_band(probability),
            "prediction": prediction,
            "confidence": round(confidence, 4),
            "top_factors": top_factors,
            "explanation": build_explanation(top_factors, probability),
            "timestamp_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        }
        validate_risk_output(payload)
        outputs.append(payload)

    return outputs


def build_top_factors(
    row: pd.Series,
    feature_names: list[str],
    model: RandomForestClassifier,
    max_factors: int = 3,
) -> list[dict]:
    """Build ranked factor attributions from feature importance and row values."""
    importances = getattr(model, "feature_importances_", None)
    if importances is None:
        return []

    raw_scores: list[tuple[str, float]] = []
    for feature_name, importance in zip(feature_names, importances, strict=False):
        value = float(row[feature_name])
        raw_scores.append((feature_name, abs(value) * float(importance)))

    raw_scores.sort(key=lambda item: item[1], reverse=True)
    top_raw = raw_scores[:max_factors]

    total = sum(score for _, score in top_raw) or 1.0
    return [
        {
            "feature": name,
            "impact": round(score / total, 4),
        }
        for name, score in top_raw
    ]


def build_explanation(top_factors: list[dict], risk_score: float) -> str:
    """Generate analyst-friendly explanation text."""
    if not top_factors:
        return "Risk score generated without feature attribution."

    factor_list = ", ".join(factor["feature"] for factor in top_factors)
    return (
        f"Risk score {risk_score:.2f} is primarily influenced by: {factor_list}. "
        "Review this transaction for potential anomaly patterns."
    )


def _validate_input_columns(transactions: pd.DataFrame) -> None:
    missing = [column for column in BASELINE_FEATURES if column not in transactions.columns]
    if missing:
        raise ValueError(f"Missing required transaction columns: {missing}")
