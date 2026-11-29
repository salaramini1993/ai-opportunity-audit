"""Tests for the warning when the filters hide every opportunity."""

import json
from pathlib import Path

from aiaudit.cli import main

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "bakery.json"
WARNING = "Warning: no opportunity is left after the filters"


def test_warning_when_min_priority_hides_everything(capsys):
    assert main(["--answers", str(EXAMPLE), "--min-priority", "99", "--out", "/dev/null"]) == 0
    assert WARNING in capsys.readouterr().err


def test_no_warning_when_some_opportunities_remain(capsys):
    assert main(["--answers", str(EXAMPLE), "--top", "1", "--out", "/dev/null"]) == 0
    assert WARNING not in capsys.readouterr().err


def test_quiet_hides_the_empty_filter_warning(capsys):
    args = ["--answers", str(EXAMPLE), "--min-priority", "99", "--out", "/dev/null", "--quiet"]
    assert main(args) == 0
    assert WARNING not in capsys.readouterr().err


def test_no_warning_when_the_answers_already_have_no_opportunities(tmp_path, capsys):
    data = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    data["answers"] = {key: False for key in data["answers"]}
    src = tmp_path / "none.json"
    src.write_text(json.dumps(data), encoding="utf-8")
    assert main(["--answers", str(src), "--min-priority", "99", "--out", "/dev/null"]) == 0
    assert WARNING not in capsys.readouterr().err



def test_quadrant_hint_names_only_the_filters_used(capsys):
    import json as _json

    from aiaudit.scoring import QUADRANTS, score

    data = _json.loads(EXAMPLE.read_text(encoding="utf-8"))
    results = score(data["answers"], {}, data.get("industry"))
    present = {r.quadrant for r in results}
    absent = [name for name in QUADRANTS if name not in present]
    assert absent, "the bakery example must leave at least one quadrant empty"
    args = ["--answers", str(EXAMPLE), "--format", "csv", "--out", "/dev/null"]
    assert main([*args, "--quadrant", absent[0]]) == 0
    err = capsys.readouterr().err
    assert WARNING in err
    assert "Try another --quadrant." in err
    assert "--min-priority" not in err
    assert "--top" not in err
