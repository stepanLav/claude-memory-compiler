"""extract_wikilinks must return only real link targets."""

from utils import extract_wikilinks


def test_plain_link():
    assert extract_wikilinks("see [[concepts/a]] and [[daily/2026-01-01.md]]") == [
        "concepts/a",
        "daily/2026-01-01.md",
    ]


def test_ignores_code():
    text = "links (not `[[...]]`)\n```\n[[concepts/example]]\n```\n[[concepts/real]]"
    assert extract_wikilinks(text) == ["concepts/real"]


def test_drops_alias_and_heading():
    text = "[[concepts/a|A]] [[concepts/b#Part]] [[concepts/c\\|C]]"
    assert extract_wikilinks(text) == ["concepts/a", "concepts/b", "concepts/c"]
