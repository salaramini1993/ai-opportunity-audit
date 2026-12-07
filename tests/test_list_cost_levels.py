"""Tests for the --list-cost-levels option."""

from aiaudit.catalog import COST_LEVELS
from aiaudit.cli import list_cost_levels, main


def test_list_cost_levels_prints_every_level(capsys):
    assert main(["--list-cost-levels"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines == [f"{level}: {cost}" for level, cost in COST_LEVELS.items()]


def test_list_cost_levels_keeps_low_medium_high_order():
    names = [line.split(":")[0] for line in list_cost_levels().splitlines()]
    assert names == ["low", "medium", "high"]

