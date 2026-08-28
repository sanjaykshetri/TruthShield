"""Feature preparation for the financial fraud baseline model."""

from math import ceil

import pandas as pd

from src.common.config import DEFAULT_CONFIG

BASELINE_FEATURES = [
    "amount",
    "hour",
    "distance_from_home",
    "prior_declines",
    "foreign_transaction",
]


def build_training_frame(df: pd.DataFrame) -> pd.DataFrame:
    """Create a labeled dataframe for baseline training.

    Current label strategy is synthetic and based on configured high-risk threshold.
    """
    output = df.copy()
    output["is_fraud"] = (output["risk_score"] >= DEFAULT_CONFIG.risk_high_threshold).astype(int)

    # Keep the synthetic baseline evaluable; real datasets should provide labels.
    positive_count = int(output["is_fraud"].sum())
    negative_count = int((output["is_fraud"] == 0).sum())
    n_rows = len(output)
    minimum_positive_count = max(10, ceil(n_rows * 0.1))
    if positive_count < minimum_positive_count or negative_count < 2:
        if n_rows < 4:
            raise ValueError("At least 4 rows are required to build a trainable labeled frame")

        n_positive = max(10, ceil(n_rows * 0.1))
        n_positive = min(n_positive, n_rows - 2)

        output["is_fraud"] = 0
        top_indices = output["risk_score"].nlargest(n_positive).index
        output.loc[top_indices, "is_fraud"] = 1

    return output


def get_feature_matrix(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Extract model features and target from a prepared dataframe."""
    missing_features = [column for column in BASELINE_FEATURES if column not in df.columns]
    if missing_features:
        raise ValueError(f"Missing expected feature columns: {missing_features}")

    if "is_fraud" not in df.columns:
        raise ValueError("Missing expected target column: ['is_fraud']")

    return df[BASELINE_FEATURES], df["is_fraud"]
