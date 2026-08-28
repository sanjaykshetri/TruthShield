# TrustShield: AI Platform for Trust & Risk Analytics

TrustShield is an end-to-end data science platform for detecting, explaining, and monitoring risk across three domains:

1. **Financial Fraud Detection** — flags suspicious transactions using structured ML.
2. **Fake Review Detection** — identifies deceptive product reviews using NLP and behavioral signals.
3. **Misinformation Detection** — classifies misleading news/content using text and source-level features.

The goal is not just to build models, but to create a practical analyst-facing system: risk scoring, explanations, dashboards, and model monitoring.

## Why this project matters
Modern organizations face different versions of the same problem: deciding what to trust. Fraudulent transactions, fake reviews, and misinformation all involve rare but high-impact events where models must detect weak signals, handle imbalance, and explain decisions clearly.

## MVP Features

- Unified Streamlit dashboard
- Three independent risk modules
- Shared risk scoring framework
- Model evaluation reports
- SHAP/LIME-style explanations
- Sample data generator for demos
- Modular project structure
- Reproducible training scripts
- Deployment-ready architecture

## Local Setup

1. Install dependencies.

```bash
pip install -r requirements.txt
```

2. Run the app.

```bash
python tasks.py run-app
```

3. Train baseline fraud model.

```bash
python tasks.py train-fraud
```

4. Generate fraud model reports and artifacts.

```bash
python tasks.py report-fraud
```

This produces model artifacts in `models/` and evaluation reports in `reports/financial_fraud/`.

5. Run lint and tests.

```bash
python tasks.py lint
python tasks.py test
```

6. Build and run the Docker image.

```bash
python tasks.py docker-build
python tasks.py docker-run
```

The supported runtime is Python 3.12. The baseline report is generated from a
synthetic, highly imbalanced sample, so PR-AUC and class-level recall should be
treated as development diagnostics rather than production performance claims.
Run the training command again whenever the model artifact or metrics need to
be regenerated.

The packaged release notes and final technical report are available in:

- [docs/release_notes_v1.0.0.md](docs/release_notes_v1.0.0.md)
- [docs/release_checklist.md](docs/release_checklist.md)
- [reports/final_technical_report.md](reports/final_technical_report.md)

## Project Structure

```text
trustshield/
├── app/                      # Streamlit app entrypoint
├── pages/                    # Dashboard pages
├── src/
│   ├── common/               # Shared utilities
│   ├── financial_fraud/      # Transaction fraud module
│   ├── fake_reviews/         # Review fraud module
│   └── misinformation/       # Misinfo detection module
├── data/
│   ├── raw/                  # External datasets, not committed
│   ├── processed/            # Cleaned data, not committed
│   └── sample/               # Small demo samples
├── models/                   # Saved models, not committed unless small
├── reports/                  # Metrics, figures, technical writeups
├── notebooks/                # Exploration notebooks
├── tests/                    # Unit tests
└── docs/                     # Design docs and project notes
```

## Initial Roadmap

### Phase 1: Foundation
- Build repo scaffold
- Create shared risk scoring interface
- Generate synthetic sample data
- Launch Streamlit dashboard shell

### Phase 2: Financial Fraud MVP
- Train baseline fraud classifier
- Handle class imbalance
- Add evaluation metrics: precision, recall, PR-AUC, ROC-AUC
- Add transaction-level explanations

### Phase 3: Fake Review Detection
- Train NLP classifier
- Add review text preprocessing
- Add metadata/behavioral features
- Build review investigation page

### Phase 4: Misinformation Detection
- Reuse/refactor Tentacles of Misinformation assets
- Add source/text risk features
- Integrate model predictions into dashboard

### Phase 5: Productization
- Add Docker
- Add technical report
- Add demo video
- Add portfolio case study

### Phase 6: Release Packaging
- Add Docker build and run support
- Write v1.0.0 release notes
- Publish final technical report
- Add About page for portfolio narrative

## Suggested Datasets

- Financial fraud: IEEE-CIS Fraud Detection, European Credit Card Fraud Detection, or synthetic transactions.
- Fake reviews: YelpChi, Amazon review spam datasets, or synthetic labeled review examples.
- Misinformation: FakeNewsNet or existing Tentacles of Misinformation dataset.

Acquisition instructions and a reproducible downloader are available in [docs/dataset_acquisition.md](docs/dataset_acquisition.md).

## Positioning Statement

> TrustShield is an explainable AI platform for detecting risk across financial transactions, online reviews, and digital information ecosystems.

