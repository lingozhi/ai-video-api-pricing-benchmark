#!/usr/bin/env python3
"""Fetch, validate, and summarize the CC BY 4.0 AI Video & Multimodal API Pricing Benchmark."""

from __future__ import annotations

import argparse
import csv
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
JSON_URL = "https://open.scenepond.ai/en/benchmarks/ai-video-api-pricing.json"
CSV_URL = "https://open.scenepond.ai/en/benchmarks/ai-video-api-pricing.csv"

REQUIRED_CSV_COLUMNS = [
    "model_id",
    "display_name",
    "developer",
    "category",
    "task_type",
    "starting_usd",
    "billing_unit",
    "yield_per_1_usd",
    "native_audio",
    "off_peak_half_price",
    "updated_at",
]


def fetch_url_text(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "ai-video-api-pricing-benchmark/1.0 (+CC-BY-4.0)"},
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read().decode("utf-8")


def validate_dataset(data_dir: Path = DATA_DIR) -> dict[str, int]:
    csv_path = data_dir / "latest.csv"
    json_path = data_dir / "latest.json"
    providers_path = data_dir / "providers.csv"
    datapackage_path = ROOT / "datapackage.json"

    if not csv_path.is_file() or not json_path.is_file() or not providers_path.is_file():
        raise FileNotFoundError("Missing required dataset files under data/")

    pkg = json.loads(datapackage_path.read_text(encoding="utf-8"))
    if pkg.get("licenses", [{}])[0].get("name") != "CC-BY-4.0":
        raise ValueError("datapackage.json must declare CC-BY-4.0 license")

    payload = json.loads(json_path.read_text(encoding="utf-8"))
    tariffs = payload.get("liveModelTariffs")
    if not isinstance(tariffs, list) or len(tariffs) < 20:
        raise ValueError("latest.json must contain at least 20 liveModelTariffs entries")

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED_CSV_COLUMNS:
            raise ValueError(f"Unexpected CSV columns: {reader.fieldnames}")
        rows = list(reader)

    if len(rows) != len(tariffs):
        raise ValueError(f"CSV row count ({len(rows)}) != JSON tariff count ({len(tariffs)})")

    counts = {"video": 0, "image": 0, "text": 0}
    for row in rows:
        price = float(row["starting_usd"])
        if price <= 0:
            raise ValueError(f"Non-positive starting_usd for {row['model_id']}: {price}")
        cat = row["category"]
        if cat not in counts:
            raise ValueError(f"Unexpected category {cat} for {row['model_id']}")
        counts[cat] += 1

    with providers_path.open("r", encoding="utf-8", newline="") as f:
        prov_rows = list(csv.DictReader(f))
    if len(prov_rows) < 6:
        raise ValueError("providers.csv must include at least 6 platform comparisons")

    return {"total": len(rows), **counts, "providers": len(prov_rows)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Validate existing data/latest.csv and data/latest.json without network calls.",
    )
    args = parser.parse_args()

    if not args.validate_only:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        (DATA_DIR / "latest.json").write_text(fetch_url_text(JSON_URL), encoding="utf-8")
        (DATA_DIR / "latest.csv").write_text(fetch_url_text(CSV_URL), encoding="utf-8")

    summary = validate_dataset(DATA_DIR)
    print(json.dumps({"ok": True, "summary": summary}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
