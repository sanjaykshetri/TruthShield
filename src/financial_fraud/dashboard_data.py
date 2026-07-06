"""Data assembly helpers for the financial fraud dashboard page."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.common import assign_risk_band
from src.financial_fraud.inference import load_model_artifacts, score_transactions
from src.financial_fraud.sample_data import generate_transaction_sample


def build_investigation_frame(transactions: pd.DataFrame, outputs: list[dict]) -> pd.DataFrame:
    """Combine transaction records with inference outputs for dashboard usage."""
    if len(transactions) != len(outputs):
        raise ValueError("Transactions and outputs must have the same number of rows")

    output_frame = pd.DataFrame(outputs).reset_index(drop=True)
    base_frame = transactions.reset_index(drop=True).copy()

    overlapping_columns = [
        column for column in output_frame.columns if column in base_frame.columns
    ]
    if overlapping_columns:
        base_frame = base_frame.drop(columns=overlapping_columns)

    merged = pd.concat([base_frame, output_frame], axis=1)
    return merged


def load_dashboard_dataset(
    n_samples: int = 500,
    seed: int = 42,
    models_dir: Path = Path("models"),
) -> tuple[pd.DataFrame, dict]:
    """Load dashboard dataset with model scoring when artifacts are present.

    Returns
    -------
    tuple[pd.DataFrame, dict]
        A tuple of (dashboard_dataframe, metadata).
    """
    transactions = generate_transaction_sample(n=n_samples, seed=seed)

    try:
        model, model_metadata = load_model_artifacts(models_dir=models_dir)
        outputs = score_transactions(transactions, model, model_metadata)
        return build_investigation_frame(transactions, outputs), {
            "mode": "model",
            "model_metadata": model_metadata,
            "warning": None,
        }
    except FileNotFoundError as exc:
        fallback = transactions.copy()
        fallback["risk_band"] = fallback["risk_score"].apply(assign_risk_band)
        fallback["prediction"] = (fallback["risk_band"] == "High").astype(int)
        fallback["confidence"] = fallback["risk_score"].apply(
            lambda value: round(max(value, 1 - value), 4)
        )
        fallback["top_factors"] = [[] for _ in range(len(fallback))]
        fallback["explanation"] = (
            "Model artifacts are not available. Displaying synthetic prototype scores only."
        )
        fallback["engine_name"] = "financial_fraud"
        fallback["model_version"] = "untrained"
        fallback["timestamp_utc"] = ""
        return fallback, {
            "mode": "fallback",
            "model_metadata": None,
            "warning": str(exc),
        }
