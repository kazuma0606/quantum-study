"""codex_note_audit.py の、Codex を呼ばない部分のテスト（Part の検出、指示の組み立て、差分の書き出し）。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codex_note_audit as cna  # noqa: E402

NOTE = """# 題 ―副題―

## 目次

# Part I：予想の文

## 1. 節

# Part II：離散立方体

# 付録A：補足

# まとめ
"""


def test_find_parts_returns_parts_and_appendices_in_order():
    assert cna.find_parts(NOTE) == ["Part I", "Part II", "付録A"]


def test_find_parts_ignores_sections_and_summary():
    assert cna.find_parts("# 題\n\n## 1. 節\n\n# まとめ\n") == []


def test_build_jobs_splits_granularity_by_part():
    jobs = cna.build_jobs(Path("note.md"), NOTE, {"math", "consistency", "granularity", "diff"}, None)
    assert list(jobs) == ["math", "consistency", "granularity-PartI", "granularity-PartII", "granularity-付録A"]
    assert "「Part II」だけ" in jobs["granularity-PartII"]
    assert "note.md" in jobs["math"]


def test_build_jobs_without_parts_audits_whole_note():
    jobs = cna.build_jobs(Path("note.md"), "# 題\n本文\n", {"granularity"}, None)
    assert list(jobs) == ["granularity"]
    assert "ノートの全体" in jobs["granularity"]


def test_build_jobs_adds_diff_only_with_patch():
    assert "diff" not in cna.build_jobs(Path("note.md"), NOTE, {"diff"}, None)
    jobs = cna.build_jobs(Path("note.md"), NOTE, {"diff"}, Path("changes.patch"))
    assert list(jobs) == ["diff"]
    assert "changes.patch" in jobs["diff"]


def test_every_job_asks_for_intent_and_classification():
    # 字面だけの読み方で誤りとしないよう、どの監査にも、書き手の意図と、誤り・曖昧・好みの分類を求める（2026-12-02）
    jobs = cna.build_jobs(Path("note.md"), NOTE, set(cna.ASPECTS), Path("changes.patch"), [(3, 8)])
    assert {"math", "consistency", "diff", "flow"} <= set(jobs)
    for prompt in jobs.values():
        assert "書き手の意図" in prompt
        assert "誤り：" in prompt and "曖昧：" in prompt and "好み：" in prompt
        assert "字面だけの読み方" in prompt


ITEMS_OLD = """# 付録A：補足

**項目1**：一行目
$$
a=b
$$
結び

**項目2**：別の項目
本文
"""


def test_changed_blocks_expands_to_whole_item():
    new = ITEMS_OLD.replace("結び", "直した結び")
    # 3〜7 行目が「**項目1**」の項目の全体（次の「**項目2**」の前まで）
    assert cna.changed_blocks(ITEMS_OLD, new) == [(3, 8)]


def test_changed_blocks_merges_and_handles_deletion():
    new = ITEMS_OLD.replace("結び\n", "").replace("本文", "直した本文")
    # 1行消したので、直した後のノートは9行。2つの項目が隣り合うので1つにまとまる
    assert cna.changed_blocks(ITEMS_OLD, new) == [(3, 9)]
    assert cna.changed_blocks(ITEMS_OLD, ITEMS_OLD) == []


def test_changed_blocks_deletion_at_item_end_keeps_that_item():
    # 項目の末尾の行を消して、消した位置が次の項目の見出しに接するとき、消した側の項目も範囲に入れる（Codex 指摘 #122）
    base = "# A\n**One**\nclaim\nremoved\n**Two**\nnext\n"
    new = "# A\n**One**\nclaim\n**Two**\nnext\n"
    # 「**One**」（2〜3行）と「**Two**」（4〜5行）の両方。隣り合うので1つにまとまる
    assert cna.changed_blocks(base, new) == [(2, 5)]


def test_changed_blocks_deletion_inside_item_stays_in_item():
    base = "# A\n**One**\na\nb\nc\n**Two**\nnext\n"
    new = "# A\n**One**\na\nc\n**Two**\nnext\n"
    assert cna.changed_blocks(base, new) == [(2, 4)]


def test_changed_blocks_deletion_at_start_and_end_of_file():
    assert cna.changed_blocks("x\n# A\nb\n", "# A\nb\n") == [(1, 2)]
    assert cna.changed_blocks("# A\nb\nx\n", "# A\nb\n") == [(1, 2)]


def test_run_uses_section_range_for_flow(tmp_path, monkeypatch):
    # 実際の起動でも、flow の「読む範囲」を節の全体にする（ドライランだけでなく。Codex 指摘 #121）
    note = tmp_path / "note.md"
    base = tmp_path / "old.md"
    base.write_text(ITEMS_OLD, encoding="utf-8")
    note.write_text(ITEMS_OLD.replace("結び", "直した結び"), encoding="utf-8")
    prompts: dict[str, str] = {}

    def fake_run(command, input, **kwargs):
        answer = Path(command[command.index("--output-last-message") + 1])
        prompts[answer.stem] = input
        answer.write_text("指摘なし", encoding="utf-8")
        return cna.subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(cna, "REPORTS", tmp_path / "reports")
    monkeypatch.setattr(cna.shutil, "which", lambda name: "codex")
    monkeypatch.setattr(cna.subprocess, "run", fake_run)
    assert cna.main([str(note), "--base", str(base), "--only", "diff", "flow"]) == 0
    assert set(prompts) == {"diff", "flow"}
    # 項目は 3〜8 行、節（「# 付録A」から最後まで）は 1〜10 行
    assert "3–8 行" in prompts["flow"]
    assert "読む範囲：1–10 行" in prompts["flow"]
    patch = next((tmp_path / "reports").glob("*/changes.patch"))
    assert str(patch) in prompts["diff"] and "+直した結び" in patch.read_text(encoding="utf-8")


def test_build_jobs_adds_flow_only_with_blocks():
    assert "flow" not in cna.build_jobs(Path("note.md"), NOTE, {"flow"}, None, None)
    jobs = cna.build_jobs(Path("note.md"), NOTE, {"flow"}, None, [(3, 8), (12, 20)])
    assert list(jobs) == ["flow"]
    assert "3–8、12–20 行" in jobs["flow"]


def test_make_patch_writes_unified_diff(tmp_path):
    base = tmp_path / "old.md"
    note = tmp_path / "new.md"
    base.write_text("一行目\n二行目\n", encoding="utf-8")
    note.write_text("一行目\n直した二行目\n", encoding="utf-8")
    patch = cna.make_patch(base, note, tmp_path)
    text = patch.read_text(encoding="utf-8")
    assert "-二行目" in text and "+直した二行目" in text


def test_codex_command_is_read_only():
    command = cna.codex_command("codex", Path("answer.md"))
    assert command[:5] == ["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only"]
    assert command[-1] == "-"


def test_dry_run_lists_jobs(tmp_path, capsys):
    note = tmp_path / "note.md"
    note.write_text(NOTE, encoding="utf-8")
    assert cna.main([str(note), "--dry-run", "--only", "math", "granularity"]) == 0
    out = capsys.readouterr().out
    assert "math" in out and "granularity-PartI" in out


def test_only_diff_without_base_is_an_error(tmp_path, capsys):
    note = tmp_path / "note.md"
    note.write_text(NOTE, encoding="utf-8")
    assert cna.main([str(note), "--dry-run", "--only", "diff"]) == 1
    assert "--base" in capsys.readouterr().err
    assert cna.main([str(note), "--only", "math", "diff"]) == 1
    assert cna.main([str(note), "--dry-run", "--only", "flow"]) == 1


def test_default_runs_diff_and_flow_only_with_base(tmp_path, capsys):
    note = tmp_path / "note.md"
    base = tmp_path / "old.md"
    note.write_text(NOTE.replace("本文", "") + "直した行\n", encoding="utf-8")
    base.write_text(NOTE, encoding="utf-8")
    assert cna.main([str(note), "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert "diff" not in out and "flow" not in out
    assert cna.main([str(note), "--dry-run", "--base", str(base)]) == 0
    out = capsys.readouterr().out
    assert "diff" in out and "flow" in out and "流れの監査の範囲" in out


def test_missing_note_returns_error(tmp_path):
    assert cna.main([str(tmp_path / "none.md"), "--dry-run"]) == 1
