"""Tests for the --total-hours option that prints the hours saved per week."""

import csv
import io
from pathlib import Path

from aiaudit.cli import main

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "bakery.json"


def csv_hours_total(capsys, extra: list[str]) -> tuple[float, float]:
    """Return the summed low and high hours from the CSV report for the same filters."""
    assert main(["--answers", str(EXAMPLE), "--format", "csv", *extra]) == 0
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    low = sum(float(r["hours_saved_low"]) for r in rows if r["hours_saved_low"])
    high = sum(float(r["hours_saved_high"]) for r in rows if r["hours_saved_high"])
    return low, high


def printed_hours(capsys, extra: list[str]) -> str:
    assert main(["--answers", str(EXAMPLE), "--total-hours", *extra]) == 0
    return capsys.readouterr().out


def expected_text(low: float, high: float) -> str:
    if low == high:
        return f"{low:g}\n"
    return f"{low:g}-{high:g}\n"


def test_total_hours_prints_the_sum_of_all_opportunities(capsys):
    low, high = csv_hours_total(capsys, [])
    assert printed_hours(capsys, []) == expected_text(low, high)


def test_total_hours_prints_only_a_range_and_no_report(capsys):
    out = printed_hours(capsys, [])
    assert "#" not in out
    assert "Opportunity" not in out
    assert out.strip()[0].isdigit()


def test_total_hours_respects_top(capsys):
    low, high = csv_hours_total(capsys, ["--top", "3"])
    assert printed_hours(capsys, ["--top", "3"]) == expected_text(low, high)


def test_total_hours_respects_quadrant(capsys):
    low, high = csv_hours_total(capsys, ["--quadrant", "quick win"])
    assert printed_hours(capsys, ["--quadrant", "quick win"]) == expected_text(low, high)


def test_total_hours_is_zero_when_filters_hide_everything(capsys):
    assert printed_hours(capsys, ["--min-priority", "100"]) == "0\n"


def test_total_hours_does_not_write_the_out_file(tmp_path, capsys):
    target = tmp_path / "report.md"
    assert main(["--answers", str(EXAMPLE), "--total-hours", "--out", str(target)]) == 0
    assert not target.exists()
    assert capsys.readouterr().out.strip()
