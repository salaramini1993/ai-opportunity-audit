"""Tests for the --count option that prints how many opportunities the filters leave."""

import csv
import io
from pathlib import Path

from aiaudit.cli import main

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "bakery.json"


def csv_row_count(capsys, extra: list[str]) -> int:
    """Return how many opportunities the CSV report lists for the same filters."""
    assert main(["--answers", str(EXAMPLE), "--format", "csv", *extra]) == 0
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    return len(rows)


def printed_count(capsys, extra: list[str]) -> str:
    assert main(["--answers", str(EXAMPLE), "--count", *extra]) == 0
    return capsys.readouterr().out


def test_count_prints_the_number_of_opportunities(capsys):
    expected = csv_row_count(capsys, [])
    assert printed_count(capsys, []) == f"{expected}\n"


def test_count_prints_only_a_number_and_no_report(capsys):
    out = printed_count(capsys, [])
    assert out.strip().isdigit()
    assert "#" not in out
    assert "," not in out


def test_count_respects_top(capsys):
    assert printed_count(capsys, ["--top", "3"]) == "3\n"


def test_count_respects_quadrant(capsys):
    expected = csv_row_count(capsys, ["--quadrant", "quick win"])
    assert printed_count(capsys, ["--quadrant", "quick win"]) == f"{expected}\n"


def test_count_respects_include(capsys):
    assert printed_count(
        capsys, ["--include", "support_faq_assistant", "--include", "support_faq_assistant"]
    ) == "1\n"


def test_count_is_zero_when_filters_hide_everything(capsys):
    assert printed_count(capsys, ["--min-priority", "100"]) == "0\n"


def test_count_does_not_write_the_out_file(tmp_path, capsys):
    target = tmp_path / "report.md"
    assert main(["--answers", str(EXAMPLE), "--count", "--out", str(target)]) == 0
    assert not target.exists()
    assert capsys.readouterr().out.strip().isdigit()
