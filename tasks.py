"""Developer task runner for common project commands.

Usage:
    python tasks.py run-app
    python tasks.py train-fraud
    python tasks.py test
    python tasks.py lint
    python tasks.py docker-build
    python tasks.py docker-run
"""

from __future__ import annotations

import argparse
import subprocess
import sys


def _run(command: list[str]) -> int:
    return subprocess.run(command, check=False).returncode


def run_app() -> int:
    return _run([sys.executable, "-m", "streamlit", "run", "app/Home.py"])


def train_fraud() -> int:
    return _run([sys.executable, "-m", "src.financial_fraud.train_baseline"])


def report_fraud() -> int:
    return _run([sys.executable, "-m", "src.financial_fraud.train_baseline"])


def run_tests() -> int:
    return _run([sys.executable, "-m", "pytest", "-q"])


def run_lint() -> int:
    return _run([sys.executable, "-m", "ruff", "check", "."])


def docker_build() -> int:
    return _run(["docker", "build", "-t", "trustshield:latest", "."])


def docker_run() -> int:
    return _run(["docker", "run", "--rm", "-p", "8501:8501", "trustshield:latest"])


def main() -> None:
    parser = argparse.ArgumentParser(description="Run common TrustShield developer tasks")
    parser.add_argument(
        "command",
        choices=[
            "run-app",
            "train-fraud",
            "report-fraud",
            "test",
            "lint",
            "docker-build",
            "docker-run",
        ],
        help="Task command to execute",
    )
    args = parser.parse_args()

    dispatch = {
        "run-app": run_app,
        "train-fraud": train_fraud,
        "report-fraud": report_fraud,
        "test": run_tests,
        "lint": run_lint,
        "docker-build": docker_build,
        "docker-run": docker_run,
    }
    exit_code = dispatch[args.command]()
    raise SystemExit(exit_code)


if __name__ == "__main__":
    main()
