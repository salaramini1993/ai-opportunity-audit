"""Tests for the --include option that shows only the chosen opportunities by key."""

import argparse
import csv
import io
import json
from pathlib import Path

import pytest

from aiaudit.cli import main
from aiaudit.scoring import score

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "bakery.json"


def shown_keys(capsys, extra: list[str]) -> list[str]:
    assert main(["--answers", str(EXAMPLE), "--format", "csv", *extra]) == 0
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    return [row["key"] for row in rows]


def all_keys_for_example() -> list[str]:
    data = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    results = score(data["answers"], data["area_weights"], data["industry"])
    return [r.opportunity.key for r in results]


def test_include_shows_only_one_opportunity(capsys):
    before = all_keys_for_example()
    chosen = before[2]
    assert shown_keys(capsys, ["--include", chosen]) == [chosen]


def test_include_can_be_repeated_and_keeps_priority_order(capsys):
    before = all_keys_for_example()
    chosen = [before[-1], before[0]]
    # The rows keep the priority order, not the order of the options.
    assert shown_keys(capsys, ["--include", chosen[0], "--include", chosen[1]]) == [
        before[0],
        before[-1],
    ]


def test_include_with_an_unknown_key_is_a_usage_error(capsys):
    with pytest.raises(SystemExit) as info:
        main(["--answers", str(EXAMPLE), "--include", "no_such_opportunity"])
    assert info.value.code == 2
    assert "is not an opportunity key" in capsys.readouterr().err


def test_include_then_exclude_removes_the_excluded_key(capsys):
    before = all_keys_for_example()
    keep, drop = before[0], before[1]
    keys = shown_keys(capsys, ["--include", keep, "--include", drop, "--exclude", drop])
    assert keys == [keep]


def test_include_runs_before_top(capsys):
    before = all_keys_for_example()
    chosen = before[-1]
    keys = shown_keys(capsys, ["--include", chosen, "--top", "1"])
    assert keys == [chosen]


def test_no_include_shows_every_opportunity(capsys):
    assert shown_keys(capsys, []) == all_keys_for_example()


def test_include_keeps_the_empty_filter_warning(capsys):
    chosen = all_keys_for_example()[0]
    args = ["--answers", str(EXAMPLE), "--format", "csv", "--out", "/dev/null"]
    assert main([*args, "--include", chosen, "--min-priority", "99"]) == 0
    assert "Warning: no opportunity is left after the filters" in capsys.readouterr().err


def test_include_key_parser_returns_the_key(capsys):
    from aiaudit.cli import parse_exclude

    assert parse_exclude(all_keys_for_example()[0]) == all_keys_for_example()[0]
    with pytest.raises(argparse.ArgumentTypeError):
        parse_exclude("no_such_opportunity")


def test_include_hint_names_only_the_include_filter(capsys):
    chosen = all_keys_for_example()[0]
    args = ["--answers", str(EXAMPLE), "--format", "csv", "--out", "/dev/null"]
    # The key is shown, so the filter that hides it is --exclude.
    assert main([*args, "--include", chosen, "--exclude", chosen]) == 0
    err = capsys.readouterr().err
    assert "Try more --include options." in err
    assert "Try fewer --exclude options." in err
    assert "--top" not in err
