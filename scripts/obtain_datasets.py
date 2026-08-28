"""Acquire external datasets into the local, git-ignored data directory."""

from __future__ import annotations

import argparse
import json
import subprocess
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
AMAZON_ROWS_URL = (
    "https://datasets-server.huggingface.co/rows?"
    "dataset=mteb/amazon_reviews_multi&config=en&split=train&offset={offset}&length={length}"
)
FAKENEWSNET_REPOSITORY = "https://github.com/KaiDMML/FakeNewsNet.git"


def download_amazon_reviews(length: int) -> Path:
    destination = RAW_DIR / "amazon_reviews_multi_en_train.json"
    rows: list[dict] = []
    for offset in range(0, length, 100):
        batch_length = min(100, length - offset)
        with urllib.request.urlopen(
            AMAZON_ROWS_URL.format(offset=offset, length=batch_length)
        ) as response:
            payload = json.loads(response.read())
        rows.extend(payload.get("rows", []))

    destination.write_text(json.dumps({"rows": rows}, indent=2), encoding="utf-8")
    return destination


def download_fakenewsnet() -> Path:
    destination = RAW_DIR / "FakeNewsNet"
    if destination.exists():
        subprocess.run(["git", "-C", str(destination), "pull", "--ff-only"], check=True)
    else:
        subprocess.run(
            ["git", "clone", "--depth", "1", FAKENEWSNET_REPOSITORY, str(destination)],
            check=True,
        )
    return destination


def download_european_fraud() -> Path:
    destination = RAW_DIR / "european_credit_card_fraud"
    destination.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "kaggle",
            "datasets",
            "download",
            "-d",
            "mlg-ulb/creditcardfraud",
            "-p",
            str(destination),
            "--unzip",
        ],
        check=True,
    )
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "datasets",
        nargs="+",
        choices=["fraud", "reviews", "misinformation"],
        help="Datasets to acquire locally.",
    )
    parser.add_argument(
        "--review-rows",
        type=int,
        default=1000,
        help="Number of English Amazon review rows to fetch (default: 1000).",
    )
    args = parser.parse_args()
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    acquired: dict[str, str] = {}
    for dataset in args.datasets:
        if dataset == "fraud":
            path = download_european_fraud()
        elif dataset == "reviews":
            path = download_amazon_reviews(args.review_rows)
        else:
            path = download_fakenewsnet()
        acquired[dataset] = str(path.relative_to(ROOT))

    print(json.dumps(acquired, indent=2))


if __name__ == "__main__":
    main()