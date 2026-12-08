"""Tests for the --list-answer-scale option."""

from aiaudit.cli import list_answer_scale, main
from aiaudit.questions import keys
from aiaudit.scoring import MAX_SCALE, validate_answers


def test_list_answer_scale_prints_min_and_max(capsys):
    assert main(["--list-answer-scale"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines == ["min: 0", f"max: {MAX_SCALE}"]
    assert list_answer_scale().splitlines() == lines


def test_listed_limits_are_accepted_as_answers():
    question = sorted(keys())[0]
    validate_answers({question: 0})
    validate_answers({question: MAX_SCALE})
