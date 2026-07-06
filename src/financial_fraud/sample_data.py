import numpy as np
import pandas as pd


def generate_transaction_sample(n: int = 500, seed: int = 42) -> pd.DataFrame:
    """Generate synthetic transaction data for dashboard prototyping.

    This is not the final model dataset. It allows the dashboard and risk workflow
    to be developed before external datasets are integrated.
    """
    rng = np.random.default_rng(seed)

    amount = rng.lognormal(mean=3.2, sigma=1.1, size=n).round(2)
    hour = rng.integers(0, 24, size=n)
    distance_from_home = rng.exponential(scale=25, size=n).round(2)
    prior_declines = rng.poisson(lam=0.3, size=n)
    foreign_transaction = rng.binomial(1, 0.08, size=n)

    risk_score = (
        0.30 * (amount > np.percentile(amount, 90))
        + 0.20 * ((hour <= 5) | (hour >= 23))
        + 0.20 * (distance_from_home > 80)
        + 0.20 * (prior_declines >= 2)
        + 0.10 * foreign_transaction
        + rng.normal(0, 0.05, size=n)
    )
    risk_score = np.clip(risk_score, 0, 1).round(3)

    return pd.DataFrame(
        {
            "transaction_id": [f"TXN-{i:06d}" for i in range(1, n + 1)],
            "amount": amount,
            "hour": hour,
            "distance_from_home": distance_from_home,
            "prior_declines": prior_declines,
            "foreign_transaction": foreign_transaction,
            "risk_score": risk_score,
        }
    )
