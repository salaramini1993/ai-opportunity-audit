"""Tests for the exit codes in docs/cli.md."""

from pathlib import Path

from aiaudit.cli import main

ROOT = Path(__file__).resolve().parent.parent
DOC = (ROOT / "docs" / "cli.md").read_text(encoding="utf-8")
BAKERY = ROOT / "examples" / "bakery.json"


def test_doc_has_exit_code_section():
    assert "## Exit codes" in DOC
    assert "`0`" in DOC
    assert "`2`" in DOC


def test_success_returns_zero(capsys):
    assert main(["--list-industries"]) == 0


def test_unreadable_answers_file_returns_two(tmp_path, capsys):
    assert main(["--answers", str(tmp_path / "missing.json")]) == 2
    assert "Error" in capsys.readouterr().err


def test_invalid_answers_file_returns_two(tmp_path, capsys):
    bad = tmp_path / "bad.json"
    bad.write_text("[1, 2]", encoding="utf-8")
    assert main(["--answers", str(bad)]) == 2


def test_unwritable_report_returns_two(tmp_path, capsys):
    # A folder cannot be written as a file, so the report step fails.
    assert main(["--answers", str(BAKERY), "--out", str(tmp_path)]) == 2
    assert "cannot write the report" in capsys.readouterr().err


def test_bad_option_value_stops_with_two(capsys):
    try:
        main(["--answers", str(BAKERY), "--top", "0"])
    except SystemExit as stop:
        assert stop.code == 2
    else:
        raise AssertionError("a bad --top value must stop the command")
