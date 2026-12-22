"""The index goes into every compile prompt, so its summaries stay short."""

import compile as compiler
from utils import compact_index, shorten_summary


def test_short_summary_is_untouched():
    assert shorten_summary("Short; with clauses", 200) == "Short; with clauses"


def test_cuts_at_a_clause_boundary():
    assert shorten_summary("First clause is here; second clause is long", 30) == "First clause is here"


def test_never_cuts_inside_code_or_brackets():
    text = "Main point of the article; `a; b; c` (x; y; z) and more"
    assert shorten_summary(text, 34) == "Main point of the article"


def test_falls_back_to_a_word_boundary():
    out = shorten_summary("word " * 20, 32)
    assert out == "word word word word word word…"


def test_compact_index_shortens_rows_and_keeps_the_rest():
    index = (
        "# Knowledge Base Index\n\n"
        "| Article      | Summary | Compiled From | Updated |\n"
        "| ------------ | ------- | ------------- | ------- |\n"
        "| [[concepts/a]]   | " + "Clause one is here; " * 20 + "| daily/x.md, daily/y.md | 2026-01-01 |\n"
        "| [[concepts/b]] | uses `a \\| b` | daily/x.md | 2026-01-02 |\n"
    )
    out = compact_index(index, 50)
    assert "| [[concepts/a]] | Clause one is here; Clause one is here | daily/x.md, daily/y.md | 2026-01-01 |" in out
    assert "| [[concepts/b]] | uses `a \\| b` | daily/x.md | 2026-01-02 |" in out
    assert "| --- | --- | --- | --- |" in out
    assert compact_index(out, 50) == out


def test_prompt_lists_only_articles_missing_from_the_index():
    prompt = compiler.build_prompt(
        log_name="x.md", log_content="", schema="", domain_wiki_index="",
        wiki_index="| [[concepts/a]] | sum | daily/x.md | 2026-01-01 |",
        existing_articles={"concepts/a.md": "", "concepts/lost.md": ""},
        timestamp="2026-10-19T12:00:00+03:00",
    )
    assert "- concepts/lost.md" in prompt
    assert "- concepts/a.md" not in prompt
