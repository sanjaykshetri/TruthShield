import pytest

from src.common.risk_contract import validate_risk_output


def test_validate_risk_output_accepts_valid_payload(valid_risk_payload: dict) -> None:
    validate_risk_output(valid_risk_payload)


def test_validate_risk_output_rejects_missing_field(valid_risk_payload: dict) -> None:
    payload = valid_risk_payload
    del payload["engine_name"]

    with pytest.raises(ValueError, match="Missing required fields"):
        validate_risk_output(payload)


def test_validate_risk_output_rejects_out_of_range_probability(valid_risk_payload: dict) -> None:
    payload = valid_risk_payload
    payload["risk_score"] = 1.5

    with pytest.raises(ValueError, match="risk_score"):
        validate_risk_output(payload)


def test_validate_risk_output_rejects_bad_risk_band(valid_risk_payload: dict) -> None:
    payload = valid_risk_payload
    payload["risk_band"] = "Critical"

    with pytest.raises(ValueError, match="risk_band"):
        validate_risk_output(payload)


def test_validate_risk_output_rejects_invalid_timestamp(valid_risk_payload: dict) -> None:
    payload = valid_risk_payload
    payload["timestamp_utc"] = "07/06/2026"

    with pytest.raises(ValueError, match="timestamp_utc"):
        validate_risk_output(payload)
