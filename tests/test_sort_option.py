"""Tests for the --sort option."""

import csv
from pathlib import Path

import pytest

from aiaudit.cli import SORT_KEYS, main

EXAMPLE = Path(__file__).resolve().parent.parent / "examples" / "restaurant.json"


def csv_rows(tmp_path, sort_args):
    out = tmp_path / "out.csv"
    code = main(["--answers", str(EXAMPLE), "--format", "csv", "--out", str(out), *sort_args])
    assert code == 0
    with out.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_default_sort_is_priority(tmp_path):
    assert csv_rows(tmp_path, []) == csv_rows(tmp_path, ["--sort", "priority"])


def test_effort_sort_puts_lowest_effort_first(tmp_path):
    rows = csv_rows(tmp_path, ["--sort", "effort"])
    assert len(rows) > 1
    efforts = [int(row["effort"]) for row in rows]
    assert efforts == sorted(efforts)


def test_impact_sort_puts_highest_impact_first(tmp_path):
    rows = csv_rows(tmp_path, ["--sort", "impact"])
    impacts = [int(row["impact"]) for row in rows]
    assert len(impacts) > 1
    assert impacts == sorted(impacts, reverse=True)


def test_sort_runs_before_top(tmp_path):
    rows = csv_rows(tmp_path, ["--sort", "effort", "--top", "2"])
    assert len(rows) == 2
    everything = csv_rows(tmp_path, ["--sort", "effort"])
    assert [row["key"] for row in rows] == [row["key"] for row in everything[:2]]


def test_each_sort_key_uses_its_own_value():
    class Row:
        def __init__(self, key, fit, impact, effort, priority):
            self.opportunity = type("Opp", (), {"key": key})()
            self.fit, self.impact, self.effort, self.priority = fit, impact, effort, priority

    rows = [
        Row("a", fit=0.9, impact=1, effort=3, priority=2.0),
        Row("b", fit=0.2, impact=3, effort=1, priority=5.0),
    ]

    def order(name):
        return [r.opportunity.key for r in sorted(rows, key=SORT_KEYS[name])]

    assert order("priority") == ["b", "a"]
    assert order("impact") == ["b", "a"]
    assert order("effort") == ["b", "a"]
    assert order("fit") == ["a", "b"]


def test_unknown_sort_key_is_rejected(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--answers", str(EXAMPLE), "--sort", "name"])
    assert exc.value.code == 2
    assert "invalid choice" in capsys.readouterr().err


def test_list_sort_keys_prints_every_key(capsys):
    assert main(["--list-sort-keys"]) == 0
    assert capsys.readouterr().out.split() == list(SORT_KEYS)
