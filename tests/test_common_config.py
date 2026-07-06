from src.common.config import DEFAULT_CONFIG


def test_default_config_thresholds_are_ordered() -> None:
    assert 0.0 <= DEFAULT_CONFIG.risk_medium_threshold <= DEFAULT_CONFIG.risk_high_threshold <= 1.0


def test_default_config_model_version_not_empty() -> None:
    assert isinstance(DEFAULT_CONFIG.model_version, str)
    assert DEFAULT_CONFIG.model_version.strip() != ""
