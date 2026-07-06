import pytest


@pytest.fixture
def valid_risk_payload() -> dict:
    return {
        "engine_name": "financial_fraud",
        "model_version": "v1.0.0",
        "risk_score": 0.91,
        "risk_band": "High",
        "prediction": 1,
        "confidence": 0.97,
        "top_factors": [
            {"feature": "amount", "impact": 0.31},
            {"feature": "distance_from_home", "impact": 0.22},
        ],
        "explanation": "High amount and unusual location increased risk.",
        "timestamp_utc": "2026-07-06T10:30:00Z",
    }
