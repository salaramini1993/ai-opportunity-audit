"""Tests for the --area option that shows only the opportunities in one area."""

import csv
import io
from pathlib import Path

from aiaudit.catalog import AREAS, CATALOG
from aiaudit.cli import main

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "bakery.json"
AREA_OF = {item.key: item.area for item in CATALOG}


def shown_rows(capsys, extra: list[str]) -> list[dict]:
    assert main(["--answers", str(EXAMPLE), "--format", "csv", *extra]) == 0
    return list(csv.DictReader(io.StringIO(capsys.readouterr().out)))


def test_area_option_shows_only_that_area(capsys):
    area = "customer_support"
    rows = shown_rows(capsys, ["--area", area])
    assert rows, "the bakery example must have an opportunity in this area"
    assert all(AREA_OF[row["key"]] == area for row in rows)


def test_area_option_keeps_every_matching_opportunity(capsys):
    full = shown_rows(capsys, [])
    area = "customer_support"
    expected = [row["key"] for row in full if AREA_OF[row["key"]] == area]
    assert [row["key"] for row in shown_rows(capsys, ["--area", area])] == expected


def test_area_option_rejects_an_unknown_name(capsys):
    try:
        main(["--answers", str(EXAMPLE), "--area", "no_such_area"])
    except SystemExit as err:
        assert err.code == 2
    assert "invalid choice" in capsys.readouterr().err


def test_area_option_accepts_every_listed_area(capsys):
    for area in AREAS:
        assert main(["--answers", str(EXAMPLE), "--format", "csv", "--area", area]) == 0
        capsys.readouterr()


def test_area_option_runs_before_top(capsys):
    area = "customer_support"
    rows = shown_rows(capsys, ["--area", area, "--top", "1"])
    assert len(rows) <= 1
    assert all(AREA_OF[row["key"]] == area for row in rows)


def test_empty_area_hint_names_the_area_option(capsys):
    full = shown_rows(capsys, [])
    used = {AREA_OF[row["key"]] for row in full}
    absent = [area for area in AREAS if area not in used]
    assert absent, "the bakery example must leave at least one area empty"
    assert main(["--answers", str(EXAMPLE), "--format", "csv", "--area", absent[0]]) == 0
    err = capsys.readouterr().err
    assert "no opportunity is left after the filters" in err
    assert "Try another --area." in err
    assert "--quadrant" not in err
