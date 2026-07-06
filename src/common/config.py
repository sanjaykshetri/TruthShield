"""Centralized configuration values for TrustShield."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    """Shared application configuration.

    Values can be overridden with environment variables where available.
    """

    project_name: str = os.getenv("TRUSTSHIELD_PROJECT_NAME", "TrustShield")
    model_version: str = os.getenv("TRUSTSHIELD_MODEL_VERSION", "v1.0.0")
    random_seed: int = int(os.getenv("TRUSTSHIELD_RANDOM_SEED", "42"))
    risk_medium_threshold: float = float(
        os.getenv("TRUSTSHIELD_RISK_MEDIUM_THRESHOLD", "0.40")
    )
    risk_high_threshold: float = float(os.getenv("TRUSTSHIELD_RISK_HIGH_THRESHOLD", "0.75"))


DEFAULT_CONFIG = AppConfig()
