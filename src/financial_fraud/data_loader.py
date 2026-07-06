"""Data loading abstraction for the financial fraud engine."""

import pandas as pd

from src.financial_fraud.sample_data import generate_transaction_sample


def load_transactions_data(
    source: str = "sample",
    n_samples: int = 5000,
    seed: int = 42,
) -> pd.DataFrame:
    """Load transactions dataset from a named source.

    Parameters
    ----------
    source:
        Dataset source selector. Currently supports "sample".
    n_samples:
        Number of rows to generate for synthetic sample data.
    seed:
        Random seed used by synthetic data generator.
    """
    if source == "sample":
        return generate_transaction_sample(n=n_samples, seed=seed)

    raise ValueError(
        f"Unsupported source '{source}'. Supported sources: ['sample']"
    )
