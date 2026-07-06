"""Standardized risk-engine output contract and validators."""

from dataclasses import asdict, dataclass
from datetime import datetime

ALLOWED_RISK_BANDS = {"Low", "Medium", "High"}


@dataclass(frozen=True)
class TopFactor:
    feature: str
    impact: float


@dataclass(frozen=True)
class RiskEngineOutput:
    engine_name: str
    model_version: str
    risk_score: float
    risk_band: str
    prediction: int
    confidence: float
    top_factors: list[TopFactor]
    explanation: str
    timestamp_utc: str

    def to_dict(self) -> dict:
        return asdict(self)


def validate_risk_output(payload: dict) -> None:
    """Validate a risk output payload.

    Raises
    ------
    ValueError
        If required fields are missing or values are invalid.
    TypeError
        If payload has invalid types.
    """
    required_fields = {
        "engine_name",
        "model_version",
        "risk_score",
        "risk_band",
        "prediction",
        "confidence",
        "top_factors",
        "explanation",
        "timestamp_utc",
    }

    missing = required_fields - set(payload.keys())
    if missing:
        raise ValueError(f"Missing required fields: {sorted(missing)}")

    _ensure_non_empty_string(payload["engine_name"], "engine_name")
    _ensure_non_empty_string(payload["model_version"], "model_version")
    _ensure_probability(payload["risk_score"], "risk_score")
    _ensure_probability(payload["confidence"], "confidence")

    if payload["risk_band"] not in ALLOWED_RISK_BANDS:
        raise ValueError(
            f"risk_band must be one of {sorted(ALLOWED_RISK_BANDS)}, got {payload['risk_band']}"
        )

    if not isinstance(payload["prediction"], int):
        raise TypeError("prediction must be an int")

    _ensure_non_empty_string(payload["explanation"], "explanation")
    _validate_top_factors(payload["top_factors"])
    _validate_timestamp(payload["timestamp_utc"])


def _ensure_non_empty_string(value: object, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise TypeError(f"{name} must be a non-empty string")


def _ensure_probability(value: object, name: str) -> None:
    if not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be numeric")
    if not 0.0 <= float(value) <= 1.0:
        raise ValueError(f"{name} must be between 0.0 and 1.0")


def _validate_top_factors(top_factors: object) -> None:
    if not isinstance(top_factors, list):
        raise TypeError("top_factors must be a list")

    for idx, factor in enumerate(top_factors):
        if not isinstance(factor, dict):
            raise TypeError(f"top_factors[{idx}] must be a dict")

        if "feature" not in factor or "impact" not in factor:
            raise ValueError(
                f"top_factors[{idx}] must include 'feature' and 'impact' fields"
            )

        _ensure_non_empty_string(factor["feature"], f"top_factors[{idx}].feature")

        if not isinstance(factor["impact"], (int, float)):
            raise TypeError(f"top_factors[{idx}].impact must be numeric")


def _validate_timestamp(value: object) -> None:
    _ensure_non_empty_string(value, "timestamp_utc")
    try:
        normalized = str(value).replace("Z", "+00:00")
        datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise ValueError("timestamp_utc must be a valid ISO 8601 timestamp") from exc
