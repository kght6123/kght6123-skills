#!/usr/bin/env python3
"""lookup.py と catalog.tsv の整合性テスト。"""
import io
import random
import unittest
from contextlib import redirect_stdout
from pathlib import Path
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import lookup


class TestCatalogAndLookup(unittest.TestCase):
    def setUp(self) -> None:
        self.rows = lookup.load_rows()

    def test_catalog_counts_and_uniqueness(self) -> None:
        expected = {
            "angle": 12,
            "pose": 35,
            "hem-lift": 12,
            "expression": 24,
            "skirt": 18,
            "charm-pose": 16,
        }
        actual: dict[str, int] = {}
        seen_pairs: set[tuple[str, str]] = set()
        for r in self.rows:
            cat = r["category"]
            actual[cat] = actual.get(cat, 0) + 1
            pair = (cat, r["ja_name"])
            self.assertNotIn(pair, seen_pairs, f"Duplicate entry: {pair}")
            seen_pairs.add(pair)
            self.assertTrue(r["ja_name"].strip(), f"Empty ja_name in {r}")
            self.assertTrue(r["category_ja"].strip(), f"Empty category_ja in {r}")
            # 英語名か解説文のどちらかは必須
            self.assertTrue(
                r["en_prompt"].strip() or r["description"].strip(),
                f"Both en_prompt and description empty in {r}",
            )

        self.assertEqual(actual, expected)
        self.assertEqual(len(self.rows), 117)

    def test_search_japanese_and_english(self) -> None:
        res_ja = lookup.filter_search(self.rows, "マーメイド")
        self.assertEqual(len(res_ja), 1)
        self.assertEqual(res_ja[0]["en_prompt"], "mermaid skirt")

        res_en = lookup.filter_search(self.rows, "dutch angle")
        self.assertEqual(len(res_en), 1)
        self.assertEqual(res_en[0]["ja_name"], "ダッチアングル")

        res_cat_ja = lookup.filter_search(self.rows, "裾", category="たくし上げポーズ")
        self.assertGreaterEqual(len(res_cat_ja), 10)
        self.assertTrue(all(r["category"] == "hem-lift" for r in res_cat_ja))

    def test_pick_with_exclude_and_seed(self) -> None:
        picked = lookup.pick_rows(
            self.rows,
            category="angle",
            n=4,
            exclude="正面,POV",
            rng=random.Random(42),
        )
        self.assertEqual(len(picked), 4)
        for r in picked:
            self.assertEqual(r["category"], "angle")
            self.assertNotEqual(r["ja_name"], "正面")
            self.assertNotEqual(r["en_prompt"], "POV")

    def test_cli_categories_output(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = lookup.main(["categories"])
        self.assertEqual(code, 0)
        lines = buf.getvalue().strip().splitlines()
        self.assertEqual(len(lines), 6)
        self.assertEqual(lines[0], "angle\tアングル\t12")
        self.assertEqual(lines[-1], "charm-pose\t魅力アップポーズ\t16")


if __name__ == "__main__":
    unittest.main()
