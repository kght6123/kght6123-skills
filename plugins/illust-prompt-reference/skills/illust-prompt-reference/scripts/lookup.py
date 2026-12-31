#!/usr/bin/env python3
"""catalog.tsv からイラスト・プロンプト図鑑の項目を検索・一覧・ランダム抽出する。

使い方:
  python3 lookup.py categories
  python3 lookup.py search <keyword> [--category angle]
  python3 lookup.py list [--category hem-lift]
  python3 lookup.py pick [--category pose] [--n 4] [--exclude "ターン,頬杖"]
"""
import argparse
import csv
import random
import sys
from collections import Counter
from pathlib import Path

CATALOG_PATH = Path(__file__).resolve().parent.parent / "references" / "catalog.tsv"
FIELDS = ("category", "category_ja", "sub", "ja_name", "en_prompt", "description")


def load_rows(path: Path = CATALOG_PATH) -> list[dict[str, str]]:
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def matches_category(row: dict[str, str], category: str | None) -> bool:
    if not category:
        return True
    target = category.strip().lower()
    return (
        row["category"].lower() == target
        or row["category_ja"].lower() == target
    )


def filter_search(rows: list[dict[str, str]], query: str, category: str | None = None) -> list[dict[str, str]]:
    q = query.strip().lower()
    matched = []
    for row in rows:
        if not matches_category(row, category):
            continue
        haystack = " ".join(row[k] for k in FIELDS).lower()
        if q in haystack:
            matched.append(row)
    return matched


def pick_rows(
    rows: list[dict[str, str]],
    category: str | None = None,
    n: int = 4,
    exclude: str = "",
    rng: random.Random | None = None,
) -> list[dict[str, str]]:
    excluded = {item.strip().lower() for item in exclude.split(",") if item.strip()}
    candidates = [
        r
        for r in rows
        if matches_category(r, category)
        and r["ja_name"].lower() not in excluded
        and (not r["en_prompt"] or r["en_prompt"].lower() not in excluded)
    ]
    sampler = rng if rng is not None else random
    return sampler.sample(candidates, min(max(n, 0), len(candidates)))


def format_row(row: dict[str, str]) -> str:
    return "\t".join(row[k] for k in FIELDS)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="イラスト・プロンプト図鑑の検索・抽出ツール")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("categories", help="カテゴリ一覧と件数を表示")

    p_search = sub.add_parser("search", help="キーワードで図鑑を検索")
    p_search.add_argument("query", help="検索キーワード（日本語名・英語表現・解説文など）")
    p_search.add_argument("--category", default=None, help="カテゴリIDまたは日本語カテゴリ名で絞り込み")

    p_list = sub.add_parser("list", help="項目を一覧表示")
    p_list.add_argument("--category", default=None, help="カテゴリIDまたは日本語カテゴリ名で絞り込み")

    p_pick = sub.add_parser("pick", help="ランダムに候補を抽出")
    p_pick.add_argument("--category", default=None, help="カテゴリIDまたは日本語カテゴリ名で絞り込み")
    p_pick.add_argument("--n", type=int, default=4, help="抽出件数（既定: 4）")
    p_pick.add_argument("--exclude", default="", help="除外する日本語名または英語表現（カンマ区切り）")
    p_pick.add_argument("--seed", type=int, default=None, help="乱数シード（テスト・再現用）")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    rows = load_rows()

    if args.command == "categories":
        counts: Counter[tuple[str, str]] = Counter()
        order: list[tuple[str, str]] = []
        for r in rows:
            key = (r["category"], r["category_ja"])
            if key not in counts:
                order.append(key)
            counts[key] += 1
        for cat, cat_ja in order:
            print(f"{cat}\t{cat_ja}\t{counts[(cat, cat_ja)]}")
        return 0

    if args.command == "search":
        result = filter_search(rows, args.query, args.category)
        for r in result:
            print(format_row(r))
        return 0

    if args.command == "list":
        for r in rows:
            if matches_category(r, args.category):
                print(format_row(r))
        return 0

    if args.command == "pick":
        rng = random.Random(args.seed) if args.seed is not None else None
        result = pick_rows(rows, args.category, args.n, args.exclude, rng=rng)
        for r in result:
            print(format_row(r))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
