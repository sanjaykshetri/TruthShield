# TrustShield v1.0.0 Release Checklist

## Repository and Validation

- Confirm the TrustShield folder is its own git repository.
- Run lint checks successfully.
- Run the full test suite successfully.
- Verify the Docker image builds locally.

## Model and App Assets

- Ensure the fraud baseline model and metadata exist in `models/`.
- Ensure the evaluation reports exist in `reports/financial_fraud/`.
- Verify the dashboard opens and shows fallback guidance when artifacts are missing.
- Verify the monitoring page renders metrics and drift views.

## Documentation

- Confirm the README includes setup, training, test, Docker, and release notes links.
- Confirm the release notes summarize scope, limitations, and run instructions.
- Confirm the final technical report is present in `reports/`.
- Confirm the About page summarizes the portfolio narrative.

## Tagging and Publishing

- Create a `v1.0.0` tag after the repository is clean.
- Publish a GitHub release with the release notes attached.
- Capture screenshots for the portfolio README or case study if desired.
