"""Tests for the --list-weight-range option."""

from aiaudit.cli import list_weight_range, main
from aiaudit.scoring import MAX_WEIGHT, MIN_WEIGHT, validate_weights


def test_list_weight_range_prints_min_and_max(capsys):
    assert main(["--list-weight-range"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines == [f"min: {MIN_WEIGHT:g}", f"max: {MAX_WEIGHT:g}"]
    assert list_weight_range().splitlines() == lines


def test_listed_limits_are_accepted_by_weight_option():
    area = "customer_support"
    assert validate_weights({area: MIN_WEIGHT})[area] == MIN_WEIGHT
    assert validate_weights({area: MAX_WEIGHT})[area] == MAX_WEIGHT
