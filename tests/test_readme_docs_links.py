"""Tests that the README links to every page in docs/."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")


def test_readme_links_every_docs_page():
    pages = sorted((ROOT / "docs").glob("*.md"))
    assert pages, "docs/ has no pages"
    for page in pages:
        link = f"](docs/{page.name})"
        assert link in README, f"README does not link to docs/{page.name}"
