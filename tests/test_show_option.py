"""Tests for the --show option."""

import pytest

from aiaudit.catalog import CATALOG, by_key
from aiaudit.cli import main, show_opportunity


def test_show_prints_the_key_area_and_title(capsys):
    item = CATALOG[0]
    assert main(["--show", item.key]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == f"Key: {item.key}"
    assert f"Area: {item.area}" in lines
    assert f"Title: {item.title}" in lines


def test_show_lists_every_risk_and_gdpr_note():
    item = next(i for i in CATALOG if i.gdpr_notes)
    text = show_opportunity(item.key)
    for risk in item.risks:
        assert f"- {risk}" in text
    for note in item.gdpr_notes:
        assert f"- {note}" in text
    assert "GDPR notes:" in text


def test_show_leaves_out_empty_gdpr_notes():
    item = next(i for i in CATALOG if not i.gdpr_notes)
    assert "GDPR notes:" not in show_opportunity(item.key)


def test_show_rejects_an_unknown_key(capsys):
    with pytest.raises(SystemExit) as info:
        main(["--show", "no_such_opportunity"])
    assert info.value.code == 2
    assert "is not an opportunity key" in capsys.readouterr().err


def test_show_text_matches_the_catalog_entry():
    item = by_key(CATALOG[0].key)
    assert show_opportunity(item.key).splitlines()[3] == f"Description: {item.description}"


@pytest.mark.parametrize("lang", ["sv", "fa"])
def test_show_uses_the_language_for_the_title_and_risks(capsys, lang):
    item = CATALOG[0]
    assert main(["--show", item.key, "--lang", lang]) == 0
    out = capsys.readouterr().out
    assert f"Title: {item.text('title', lang)}" in out
    assert f"- {item.sentences('risks', lang)[0]}" in out


def test_show_keeps_english_labels_in_another_language():
    text = show_opportunity(CATALOG[0].key, "sv")
    assert text.splitlines()[0] == f"Key: {CATALOG[0].key}"
    assert "Risks and checks:" in text
