"""Tests for reading the answers JSON from standard input with `--answers -`."""

import io
import json
from pathlib import Path

from aiaudit.cli import main

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "bakery.json"


def test_answers_dash_reads_json_from_stdin(monkeypatch, capsys):
    text = EXAMPLE.read_text(encoding="utf-8")
    monkeypatch.setattr("sys.stdin", io.StringIO(text))
    assert main(["--answers", "-", "--format", "json"]) == 0
    report = json.loads(capsys.readouterr().out)
    assert report


def test_stdin_report_matches_file_report(monkeypatch, capsys):
    assert main(["--answers", str(EXAMPLE), "--format", "json"]) == 0
    from_file = capsys.readouterr().out

    text = EXAMPLE.read_text(encoding="utf-8")
    monkeypatch.setattr("sys.stdin", io.StringIO(text))
    assert main(["--answers", "-", "--format", "json"]) == 0
    from_stdin = capsys.readouterr().out

    assert from_stdin == from_file


def test_bad_json_on_stdin_gives_an_error(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("{not json"))
    assert main(["--answers", "-"]) == 2
    assert "Error:" in capsys.readouterr().err


def test_stdin_list_instead_of_object_gives_an_error(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("[1, 2]"))
    assert main(["--answers", "-"]) == 2
    assert "Error: the answers file must hold a JSON object" in capsys.readouterr().err
