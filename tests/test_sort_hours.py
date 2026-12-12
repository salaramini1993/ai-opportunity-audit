"""Tests for the hours sort key of the --sort option."""

import csv
import io
from pathlib import Path

from aiaudit.cli import SORT_KEYS, main

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "bakery.json"


def csv_rows(capsys, extra: list[str]) -> list[dict[str, str]]:
    assert main(["--answers", str(EXAMPLE), "--format", "csv", *extra]) == 0
    return list(csv.DictReader(io.StringIO(capsys.readouterr().out)))


def test_hours_sort_puts_most_hours_first(capsys):
    rows = csv_rows(capsys, ["--sort", "hours"])
    highs = [float(r["hours_saved_high"]) for r in rows if r["hours_saved_high"]]
    assert highs == sorted(highs, reverse=True)


def test_hours_sort_puts_opportunities_without_estimate_last():
    class Row:
        def __init__(self, key, hours, priority=1.0):
            self.opportunity = type("Opp", (), {"key": key})()
            self.hours_saved = hours
            self.priority = priority

    rows = [
        Row("none", None, priority=9.0),
        Row("small", (1.0, 2.0)),
        Row("big", (3.0, 4.0)),
    ]
    order = [r.opportunity.key for r in sorted(rows, key=SORT_KEYS["hours"])]
    assert order == ["big", "small", "none"]


def test_hours_sort_breaks_ties_by_low_hours_then_priority():
    class Row:
        def __init__(self, key, hours, priority):
            self.opportunity = type("Opp", (), {"key": key})()
            self.hours_saved = hours
            self.priority = priority

    rows = [
        Row("a", (1.0, 4.0), priority=1.0),
        Row("b", (2.0, 4.0), priority=1.0),
        Row("c", (2.0, 4.0), priority=3.0),
    ]
    order = [r.opportunity.key for r in sorted(rows, key=SORT_KEYS["hours"])]
    assert order == ["c", "b", "a"]


def test_hours_sort_is_listed_by_list_sort_keys(capsys):
    assert main(["--list-sort-keys"]) == 0
    assert "hours" in capsys.readouterr().out.split()


def test_hours_sort_runs_before_top(capsys):
    top = csv_rows(capsys, ["--sort", "hours", "--top", "2"])
    everything = csv_rows(capsys, ["--sort", "hours"])
    assert [r["key"] for r in top] == [r["key"] for r in everything[:2]]
