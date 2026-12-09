"""Tests that docs/glossary.md defines the terms that the code uses."""

from pathlib import Path

from aiaudit.catalog import COST_LEVELS
from aiaudit.scoring import QUADRANTS

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY = (ROOT / "docs" / "glossary.md").read_text(encoding="utf-8")
HEADINGS = [line[3:] for line in GLOSSARY.splitlines() if line.startswith("## ")]

REQUIRED_TERMS = [
    "Answer",
    "Area",
    "Cost level",
    "Effort",
    "Fit",
    "Impact",
    "Industry",
    "Opportunity",
    "Opportunity key",
    "Priority",
    "Quadrant",
    "Area weight",
    "Hours saved per week",
    "Risks and checks",
    "GDPR note",
]


def test_glossary_defines_every_required_term():
    for term in REQUIRED_TERMS:
        assert term in HEADINGS, f"{term} has no heading in docs/glossary.md"


def test_glossary_names_every_quadrant():
    for name in QUADRANTS:
        assert f"- {name}:" in GLOSSARY, f"quadrant '{name}' is not defined"


def test_glossary_names_every_cost_level():
    for level, cost in COST_LEVELS.items():
        assert f"- {level}: {cost}" in GLOSSARY, f"cost level '{level}' is not defined"
