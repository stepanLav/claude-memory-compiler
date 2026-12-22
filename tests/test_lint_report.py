"""Lint reports live inside an Obsidian vault: they must not flood its graph."""

import lint


def issue(detail):
    return {"severity": "warning", "check": "orphan_page", "file": "concepts/a.md", "detail": detail}


def test_report_has_no_live_wikilinks():
    report = lint.generate_report([issue("[[concepts/a]] links to [[concepts/b]] but not vice versa")])
    assert "[[" not in report
    assert "`concepts/a` links to `concepts/b` but not vice versa" in report


def test_save_report_keeps_only_the_latest(tmp_path):
    (tmp_path / "lint-2026-01-01.md").write_text("old")
    (tmp_path / "lint-2026-01-02.md").write_text("old")
    (tmp_path / "notes.md").write_text("mine")
    path = lint.save_report("new", tmp_path)
    assert path.read_text() == "new"
    assert sorted(p.name for p in tmp_path.iterdir()) == sorted([path.name, "notes.md"])
