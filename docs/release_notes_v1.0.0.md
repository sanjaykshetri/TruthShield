# TrustShield v1.0.0 Release Notes

## Highlights

- Added a full Financial Fraud vertical slice with training, inference, monitoring, and dashboard UX.
- Standardized risk engine output to make modules interchangeable.
- Added dashboard fallback behavior for missing model artifacts.
- Added CI, linting, and test coverage for the shared infrastructure.
- Added Docker packaging for local deployment.

## Included Pages

- Home
- Financial Fraud Detection
- Fake Review Detection
- Misinformation Detection
- Model Monitoring
- About

## Known Scope Limits

- Fake review and misinformation modules remain scaffolded and ready for future implementation.
- Monitoring uses synthetic windows when no external production data is available.

## How to Run

```bash
python tasks.py train-fraud
python tasks.py report-fraud
python tasks.py run-app
```

## Docker Run

```bash
docker build -t trustshield:1.0.0 .
docker run --rm -p 8501:8501 trustshield:1.0.0
```
