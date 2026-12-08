"""Tests for the --reverse option."""

import csv
from pathlib import Path

from aiaudit.cli import main

EXAMPLE = Path(__file__).resolve().parent.parent / "examples" / "restaurant.json"


def csv_rows(tmp_path, sort_args):
    out = tmp_path / "out.csv"
    code = main(["--answers", str(EXAMPLE), "--format", "csv", "--out", str(out), *sort_args])
    assert code == 0
    with out.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_reverse_puts_highest_effort_first(tmp_path):
    rows = csv_rows(tmp_path, ["--sort", "effort", "--reverse"])
    efforts = [int(row["effort"]) for row in rows]
    assert efforts == sorted(efforts, reverse=True)


def test_reverse_keeps_the_same_opportunities(tmp_path):
    normal = csv_rows(tmp_path, ["--sort", "effort"])
    reversed_rows = csv_rows(tmp_path, ["--sort", "effort", "--reverse"])
    assert sorted(r["key"] for r in normal) == sorted(r["key"] for r in reversed_rows)


def test_reverse_is_off_by_default(tmp_path):
    assert csv_rows(tmp_path, []) == csv_rows(tmp_path, ["--sort", "priority"])
