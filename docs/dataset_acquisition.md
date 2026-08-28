# Dataset Acquisition

Raw and processed datasets are stored under `data/raw/` and `data/processed/`; both directories are ignored by Git. Do not commit downloaded data or credentials.

## Financial Fraud

The European Credit Card Fraud Detection dataset is distributed through Kaggle and requires an authenticated Kaggle CLI. Configure the CLI using Kaggle's documented credential flow, then run:

```bash
python scripts/obtain_datasets.py fraud
```

The resulting files are written to `data/raw/european_credit_card_fraud/`. The current baseline still uses the built-in synthetic transaction generator; adapting `src/financial_fraud/data_loader.py` to this schema is a separate modeling step.

## Fake Reviews

The acquisition utility fetches a small English training sample from the Hugging Face dataset server:

```bash
python scripts/obtain_datasets.py reviews --review-rows 1000
```

It writes `data/raw/amazon_reviews_multi_en_train.json`. The corpus is intended for academic research and must not be redistributed or used commercially without satisfying Amazon's terms.

## Misinformation

FakeNewsNet is acquired as a shallow Git clone:

```bash
python scripts/obtain_datasets.py misinformation
```

It writes the repository to `data/raw/FakeNewsNet/`. FakeNewsNet contains labels, source metadata, and article URLs; article content may require separate retrieval and is subject to the source sites' terms. The repository's own license and dataset documentation govern downstream use.

## All Three

```bash
python scripts/obtain_datasets.py fraud reviews misinformation
```