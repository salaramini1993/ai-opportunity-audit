"""Tests for the warning when --include and --exclude name the same key."""

import csv
import io
from pathlib import Path

from aiaudit.catalog import CATALOG
from aiaudit.cli import main

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "bakery.json"
KEY = "support_faq_assistant"
OTHER = next(item.key for item in CATALOG if item.key != KEY)


def test_warns_when_a_key_is_in_both_lists(capsys):
    assert main(["--answers", str(EXAMPLE), "--include", KEY, "--exclude", KEY]) == 0
    err = capsys.readouterr().err
    assert "Warning: these keys are in both --include and --exclude" in err
    assert KEY in err


def test_no_warning_when_the_lists_do_not_overlap(capsys):
    assert main(["--answers", str(EXAMPLE), "--include", KEY, "--exclude", OTHER]) == 0
    assert "both --include" not in capsys.readouterr().err


def test_quiet_hides_the_conflict_warning(capsys):
    assert main(["--answers", str(EXAMPLE), "--include", KEY, "--exclude", KEY, "--quiet"]) == 0
    assert "both --include" not in capsys.readouterr().err


def test_conflicting_keys_are_hidden_from_the_report(capsys):
    args = ["--answers", str(EXAMPLE), "--include", KEY, "--exclude", KEY, "--format", "csv"]
    assert main(args) == 0
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    assert KEY not in [row["key"] for row in rows]
