import flush
from agent_label import MARKER, find_agent_name


def test_finds_marker_in_parent(tmp_path):
    (tmp_path / MARKER).write_text("tessa\n")
    nested = tmp_path / "memory" / "deep"
    nested.mkdir(parents=True)
    assert find_agent_name(str(nested)) == "tessa"


def test_no_marker_means_no_agent(tmp_path):
    assert find_agent_name(str(tmp_path), None, "") is None


def test_project_dir_wins_over_cwd(tmp_path):
    home, repo = tmp_path / "home", tmp_path / "repo"
    home.mkdir()
    repo.mkdir()
    (home / MARKER).write_text("argus")
    (repo / MARKER).write_text("other")
    assert find_agent_name(str(home), str(repo)) == "argus"


def test_falls_back_to_cwd(tmp_path):
    home, repo = tmp_path / "home", tmp_path / "repo"
    home.mkdir()
    repo.mkdir()
    (home / MARKER).write_text("argus")
    assert find_agent_name(str(repo), str(home)) == "argus"


def test_rejects_unsafe_name(tmp_path):
    (tmp_path / MARKER).write_text("x\n## injected")
    assert find_agent_name(str(tmp_path)) is None


def test_daily_entry_names_the_agent(tmp_path, monkeypatch):
    monkeypatch.setattr(flush, "DAILY_DIR", tmp_path)
    flush.append_to_daily_log("body", agent="tessa")
    flush.append_to_daily_log("plain")
    text = next(tmp_path.glob("*.md")).read_text()
    assert ") · agent: tessa\n\nbody" in text
    assert text.count("agent:") == 1
