"""Tests for clear errors when the answers file is wrong or cannot be read."""

import json
from pathlib import Path

from aiaudit.cli import main

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "bakery.json"


def test_list_instead_of_object_gives_an_error(tmp_path, capsys):
    src = tmp_path / "list.json"
    src.write_text("[1, 2]", encoding="utf-8")
    assert main(["--answers", str(src)]) == 2
    err = capsys.readouterr().err
    assert "Error: the answers file must hold a JSON object" in err
    assert "Traceback" not in err


def test_missing_answers_object_gives_an_error(tmp_path, capsys):
    src = tmp_path / "no_answers.json"
    src.write_text(json.dumps({"business_name": "X"}), encoding="utf-8")
    assert main(["--answers", str(src)]) == 2
    err = capsys.readouterr().err
    assert "must have an 'answers' object" in err
    assert "Traceback" not in err


def test_answers_that_is_not_an_object_gives_an_error(tmp_path, capsys):
    src = tmp_path / "bad_answers.json"
    src.write_text(json.dumps({"answers": [True]}), encoding="utf-8")
    assert main(["--answers", str(src)]) == 2
    assert "must have an 'answers' object" in capsys.readouterr().err


def test_missing_file_gives_an_error(tmp_path, capsys):
    src = tmp_path / "missing.json"
    assert main(["--answers", str(src)]) == 2
    err = capsys.readouterr().err
    assert "Error: cannot read the answers file" in err
    assert "Traceback" not in err


def test_valid_example_still_works(capsys):
    assert main(["--answers", str(EXAMPLE), "--format", "csv"]) == 0
