from __future__ import annotations

import csv
import re
import unittest
from pathlib import Path

from scripts.update_benchmark import ROOT, validate_dataset

FORBIDDEN_INTERNAL_TERMS = re.compile(
    r"Higgsfield|fal-ai|OpenRouter|七折|不加价|官方原价|上游|渠道|来源于|转售|通过 fal",
    re.IGNORECASE,
)


class BenchmarkDatasetTests(unittest.TestCase):
    def test_dataset_schema_and_counts(self) -> None:
        summary = validate_dataset()
        self.assertGreaterEqual(summary["total"], 50)
        self.assertGreaterEqual(summary["video"], 15)
        self.assertGreaterEqual(summary["image"], 10)
        self.assertGreaterEqual(summary["providers"], 8)

    def test_video_rates_sorted_ascending(self) -> None:
        csv_path = ROOT / "data" / "latest.csv"
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            video_prices = [
                float(r["starting_usd"])
                for r in csv.DictReader(f)
                if r["category"] == "video"
            ]
        self.assertEqual(video_prices, sorted(video_prices))
        self.assertLess(video_prices[0], 0.02)

    def test_no_private_or_unverified_reseller_terms(self) -> None:
        for rel in [
            "README.md",
            "datapackage.json",
            "CITATION.cff",
            "data/latest.csv",
            "data/latest.json",
            "data/providers.csv",
        ]:
            text = Path(ROOT / rel).read_text(encoding="utf-8")
            self.assertIsNone(
                FORBIDDEN_INTERNAL_TERMS.search(text),
                f"Forbidden term found in {rel}",
            )


if __name__ == "__main__":
    unittest.main()
