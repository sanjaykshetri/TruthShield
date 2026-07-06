from src.common.config import DEFAULT_CONFIG


def assign_risk_band(score: float) -> str:
    """Convert a numeric risk score into a human-readable risk band."""
    if score >= DEFAULT_CONFIG.risk_high_threshold:
        return "High"
    if score >= DEFAULT_CONFIG.risk_medium_threshold:
        return "Medium"
    return "Low"
