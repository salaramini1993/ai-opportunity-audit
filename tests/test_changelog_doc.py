"""Tests that CHANGELOG.md lists every option of the aiaudit command."""

from pathlib import Path

from aiaudit.cli import main

ROOT = Path(__file__).resolve().parent.parent
CHANGELOG = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")


def help_option_names(capsys) -> list[str]:
    """Return the long option names that the help text shows, except --help."""
    try:
        main(["--help"])
    except SystemExit:
        pass
    text = capsys.readouterr().out
    names = []
    for word in text.replace(",", " ").replace("[", " ").replace("]", " ").split():
        word = word.split("=")[0].strip("()|")
        if word.startswith("--") and word not in ("--", "--help"):
            names.append(word)
    return sorted(set(names))


def test_changelog_mentions_every_help_option(capsys):
    names = help_option_names(capsys)
    assert "--answers" in names
    for name in names:
        assert f"`{name}" in CHANGELOG, f"{name} is not in CHANGELOG.md"


def test_changelog_has_an_unreleased_section():
    assert "## Unreleased" in CHANGELOG
