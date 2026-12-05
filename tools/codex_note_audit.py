"""研究ノート（コミット前の下書きでもよい）を、Codex に読み取り専用で監査させる。報告を保存するだけで、何も止めない。

push 前の監査（codex_pre_push.py）は、コミット済みの差分を対象にする。このスクリプトは、案を人に見せる前に、
作業中のファイルを対象にする。次の監査を、同時に起動する。

- math：数式と論理の正しさ（式の再計算、端点、量化、式番号の参照）。全文を1回。
- consistency：説明の文と、直後の式の一致。全文を1回。
- granularity：説明の粒度。Part（「# Part …」「# 付録…」の見出し）ごとに1回ずつ。
  全文を1回で読ませると、粒度の指摘が大幅に減るので、Part ごとに分け、点検項目を箇条書きで渡す。
- diff：--base で直す前のファイルを渡したときだけ。差分のまとまりごとに、直しが正しいかを確かめる。
- flow：--base を渡したときだけ。直した箇所を含む項目の全体（見出しか太字の項目名から、次のそれの前まで）で、
  隣り合う式のつながり（間の文に書いた1つの操作で移れるか）、記号の宣言、天下り、方針・結論の順序、重複を確かめる。
  diff は変えた行しか見ないので、直した文の前後に残る飛ばしを拾うために加えた（2026-11-22）。

使い方（リポジトリのルートから）:
    uv run --no-sync python tools/codex_note_audit.py 研究ノート/…/note.md
    uv run --no-sync python tools/codex_note_audit.py draft.md --base 研究ノート/…/note.md --only math consistency diff
    uv run --no-sync python tools/codex_note_audit.py draft.md --base 研究ノート/…/note.md --only diff flow   # 数行の直し
    uv run --no-sync python tools/codex_note_audit.py 研究ノート/…/note.md --dry-run   # 起動する監査の一覧だけを表示する

報告は .codex/audit-reports/notes/<ノート名>-<日時>/ に、監査ごとの Markdown と、進捗の log.txt で保存する（Git には入れない）。
終了コードは、引数が正しくないとき（--only diff・flow に --base がない、など）、起動する監査がないとき、
監査を1つでも完了できなかったとき 1、それ以外は 0（指摘の有無では変えない）。
"""

from __future__ import annotations

import argparse
import datetime
import difflib
import os
import re
import shutil
import subprocess
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / ".codex" / "audit-reports" / "notes"
PART_RE = re.compile(r"^# (Part [0IVX]+|付録[A-Z])[：:]", re.MULTILINE)
ASPECTS = ("math", "consistency", "granularity", "diff", "flow")
NEEDS_BASE = {"diff", "flow"}

COMMON = """研究ノートを監査してください。ファイルは編集しないでください。
対象のノート：{note}
基準：docs/note_style.md と docs/concepts.md。
名前が _source のフォルダは、読まないでください（対象外）。
指摘する前に、対象の文を含む段落を通して読み、その文が段落の中で言おうとしていること（書き手の意図）を1行で書いてください。そのうえで、指摘を次の3つに分けてください。
- 誤り：意図に照らしても、成り立たない、または足りない。
- 曖昧：意図は正しいが、言い方が別の読み方を許す。または、量や条件が書かれていない。
- 好み：どちらの言い方でも正しく、読みやすさの差だけ。
字面だけの読み方で成り立たないことを、誤りとしないでください。
報告は日本語で、重大な順に、(行番号、引用、意図、分類、問題、根拠、最小の直し方) の形で書いてください。問題がなければ、そう書いてください。推測で問題を作らないでください。
報告の最後に、「行ったこと」として、コマンドを実行して計算したか、読んだだけか、読んだ行の範囲、確かめられなかったことを書いてください。
"""

MATH = """観点：数式と論理の正しさ。番号つきの式と数値例を、できる範囲で独立に再計算してください。端点（0、1、空集合、次元 0 など）、量化（「すべて」「どの」「だけ」）、式番号の参照が正しいかを確かめてください。
指示書 .claude/agents/math-auditor.md の進め方と観点に従ってください（ツール名やサブエージェントの話は、読み替えてください）。"""

CONSISTENCY = """観点：説明の文と、直後の式の一致。「入れます」「使います」「なので」「から」と書いた文ごとに、その操作を実際に行った結果が、直後の式と合うかを確かめてください。
指示書 .claude/agents/proposal-auditor.md の観点に従ってください（案のファイルはなく、ノートそのものが対象です）。"""

GRANULARITY = """観点：説明の粒度。初学者（手で書き写しながら読む学習者）の目で読んでください。式の計算の正しさは、対象外です。
対象の範囲：このノートの「{part}」だけ（その見出しから、次の Part・付録・まとめの見出しの前まで）。ほかの部分は、記号の定義を確かめるために読んで構いません。
基準：docs/note_style.md（§2 と §5）と、.claude/agents/granularity-reviewer.md。

次の点検を、対象の範囲の、導出の段（「*(D1) …*」のような斜体の見出し）と、定義・数値例の段落ごとに、1つずつ行ってください。
(a) 等号・不等号1つごとに、使った規則が、その場の文に書かれているか。1つの式で、2つ以上の操作を同時に行っていないか。途中の式が抜けていないか。
(b) 「〜を使います」「(式番号) から」と書いた参照で、何に何を当てはめるかが書かれているか。参照先の式が数十行より遠いのに、内容の再掲がない所はないか。
(c) 用語と記号が、定義の文より前で使われていないか。定義がないまま使われていないか。同じ文字が2つの意味で使われていないか。
(d) 背理法、場合分け、対偶が、そうと分かるように書かれているか。
(e) その段を行う目的、選んだ値や例の理由が、書かれているか。
(f) 「だけ」「すべて」「どの」「必ず」「〜とは限りません」の断定が、言い過ぎたり、弱すぎたりしていないか。
(g) 同じ意味の語が、揺れていないか。
見つけたものは、軽いものも省かずに、すべて挙げてください（件数の上限はありません）。確かめて問題がなかった段は、段の名前だけを挙げてください。"""

DIFF = """観点：差分の監査。{patch} は、直す前のファイルから対象のノートへの差分（unified diff）です。差分のまとまり（hunk）ごとに、次を確かめてください。
(1) 足した文・式が正しいか（式は計算で確かめる）。
(2) 足した文の操作を実際に行った結果が、直後の式と合うか。式を分けた所では、分けた式を順につなぐと、元の式になるか。
(3) 前後の文とつながっているか（重複、指す先のない語、式番号のずれ、書式の崩れ）。
(4) 直したことで、新しく生じた問題（未定義の記号、言い過ぎ、定義の順の逆転）がないか。
(5) 削った文（差分の「-」の行）があれば、その文が述べていた事実を1つずつ取り出し、直した後のノートのどこで導かれているかを行番号で挙げてください。どこにも導かれていない事実が、ほかの文（まとめなど）で使われていれば、問題として挙げてください。
差分に含まれない箇所への指摘は、不要です（(5) で、削った事実を使っている箇所を挙げるのは除きます）。hunk ごとに、問題がなければ「一致」と1行で書いてください。"""

FLOW = """観点：前後関係を含めた論理の流れ。式1つ1つの正しさではなく、式と式のつながりを見てください。
対象の範囲：対象のノートの {ranges} 行（直した箇所を含む項目の全体。直していない文も含みます）。
読む範囲：{sections} 行（直した箇所を含む節の全体。見出しから次の見出しの前まで）を、頭から通して読んでください。前後の数行だけで判断しないでください。(3)・(6)・(9) の確かめ（記号の宣言、前に示したことの中身、主張を導いた所）は、この節の全体から探してください。
まず、範囲の中の別行の式（$$ … $$）を順に並べ、隣り合う2つの式ごとに、表の1行を作ってください：（前の式の行｜次の式の行｜間の文に書かれた操作｜操作は1つか｜判定）。
そのうえで、次を確かめてください。
(1) 次の式は、前の式（またはその場で再掲・参照した式）から、間の文に書かれた操作だけで得られるか。書かれていない操作（和の範囲の分割、零の項を落とす、分配、和の順序の入れ替え、移項、複素共役、内積の線形性、両辺に掛ける・割るなど）を使っていないか。
(2) 1つの等号・1つの段で、2つ以上の操作を同時に行っていないか。
(3) 新しく出る記号・添字・用語は、その段より前に、何を指すか（どの集合の、どの範囲か）が書かれているか。同じ文字が2つの意味で使われていないか。
(4) 「〜とします」「〜と置きます」で置いた値や式は、導かれているか、置く理由が書かれているか（答えを先に置く天下りでないか）。
(5) 方針・場合分け・その段の目的が、段に入る前に述べられているか。結論は、前提をすべて述べたあとに1回だけ述べられているか（後者を先に片付けてから前者に戻る、のような順序の前後がないか）。
(6) 前に示したことを使う所で、使う事実の中身が書かれているか（「〜の2つ目」のように名前だけで引いていないか）。数十行より遠い式は、再掲されているか。
(7) 動詞が操作に合っているか（移項を「解く」と言う、のような言い過ぎ・言い足りない語）。用語が数学的に正確か。
(8) 同じことの言い直し、使わない説明、結論の重複がないか（ノートが不要に長くならないように）。
(9) まとめ・結び・「〜を示しました」「したがって」で述べた主張を1つずつ取り出し、それを導いた文または式の行番号を、範囲の中（または明示された参照先）から挙げてください（表をもう1つ作る：主張｜導いた行｜判定）。まとめ・結び・箇条書きの要約の文そのものは、導いた所として数えないでください（要約の中に理由が一言添えてあっても、要約の前の本文で導いていなければ、導いていないとみなします）。導いた所が見つからない主張、前の段の言い直しに見えて実は新しい事実（個数の計算、場合の網羅など）を含む主張は、問題として挙げてください。
表のあとに、問題のある所だけを、（行番号、引用、問題、最小の直し方）の形で挙げてください。範囲の外への指摘は不要です。問題がなければ、そう書いてください。"""

BLOCK_RE = re.compile(r"^(#|\*\*)")
SECTION_RE = re.compile(r"^#")


def find_parts(text: str) -> list[str]:
    """ノートの Part・付録の名前（「Part I」「付録A」など）を、出てくる順に返す。"""
    return [m.group(1) for m in PART_RE.finditer(text)]


def changed_blocks(base_text: str, text: str, boundary: re.Pattern[str] = BLOCK_RE) -> list[tuple[int, int]]:
    """直す前（base_text）から変わった行を含む範囲（直した後のノートの行番号、1始まり、両端を含む）を返す。

    範囲は、boundary に合う行から、次に合う行の前まで。既定（BLOCK_RE）は項目で、見出し（「#」）か
    太字の項目名（「**」）で区切る。SECTION_RE を渡すと、見出しだけで区切った節になる。
    重なる・隣り合う範囲は1つにまとめる。"""
    old = base_text.splitlines()
    new = text.splitlines()
    changed: list[int] = []
    for tag, _i1, _i2, j1, j2 in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        if j2 > j1:
            changed.extend(range(j1, j2))
        else:
            # 行を消しただけのとき：消した位置の前の行と後ろの行の両方を入れる。消した行が項目の末尾なら
            # 前の項目、先頭なら後ろの項目に属するので、両方を含めて、消した側の項目を落とさない
            changed.extend(k for k in (j1 - 1, j1) if 0 <= k < len(new))
    starts = [k for k, line in enumerate(new) if boundary.match(line)]
    blocks: list[tuple[int, int]] = []
    for k in sorted(set(changed)):
        if k < 0:
            continue
        start = max((s for s in starts if s <= k), default=0)
        end = min((s for s in starts if s > k), default=len(new)) - 1
        if blocks and start <= blocks[-1][1] + 1:
            blocks[-1] = (blocks[-1][0], max(blocks[-1][1], end))
        else:
            blocks.append((start, end))
    return [(a + 1, b + 1) for a, b in blocks]


def build_jobs(note: Path, text: str, only: set[str], patch: Path | None,
               blocks: list[tuple[int, int]] | None = None,
               sections: list[tuple[int, int]] | None = None) -> dict[str, str]:
    """監査の名前 → Codex に渡す指示、の辞書を作る。"""
    common = COMMON.format(note=note)
    jobs: dict[str, str] = {}
    if "math" in only:
        jobs["math"] = common + MATH
    if "consistency" in only:
        jobs["consistency"] = common + CONSISTENCY
    if "granularity" in only:
        parts = find_parts(text)
        if parts:
            for part in parts:
                jobs["granularity-" + part.replace(" ", "")] = common + GRANULARITY.format(part=part)
        else:
            jobs["granularity"] = common + GRANULARITY.format(part="ノートの全体")
    if "diff" in only and patch is not None:
        jobs["diff"] = common + DIFF.format(patch=patch)
    if "flow" in only and blocks:
        ranges = "、".join(f"{a}–{b}" for a, b in blocks)
        wide = "、".join(f"{a}–{b}" for a, b in (sections or blocks))
        jobs["flow"] = common + FLOW.format(ranges=ranges, sections=wide)
    return jobs


def make_patch(base: Path, note: Path, out: Path) -> Path:
    """直す前（base）から対象（note）への unified diff を書き出す。"""
    old = base.read_text(encoding="utf-8").splitlines(keepends=True)
    new = note.read_text(encoding="utf-8").splitlines(keepends=True)
    patch = out / "changes.patch"
    patch.write_text("".join(difflib.unified_diff(old, new, str(base), str(note), n=2)), encoding="utf-8")
    return patch


def codex_command(executable: str, answer: Path) -> list[str]:
    return [executable, "exec", "--skip-git-repo-check", "--sandbox", "read-only",
            "--output-last-message", str(answer), "-"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="研究ノートを Codex に読み取り専用で監査させる（報告だけ）")
    parser.add_argument("note", type=Path, help="対象のノート（コミット前の下書きでもよい）")
    parser.add_argument("--base", type=Path, help="直す前のファイル。渡すと、差分の監査（diff）と流れの監査（flow）も行う")
    parser.add_argument("--only", nargs="+", choices=ASPECTS,
                        help="行う監査（既定は、math・consistency・granularity と、--base があるときの diff・flow）")
    parser.add_argument("--timeout", type=int, default=1200, help="監査1つの上限（秒）")
    parser.add_argument("--dry-run", action="store_true", help="起動する監査の一覧だけを表示する")
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")

    note = args.note.resolve()
    if not note.is_file():
        print(f"対象のノートがありません：{note}", file=sys.stderr)
        return 1
    if args.base is not None and not args.base.is_file():
        print(f"直す前のファイルがありません：{args.base}", file=sys.stderr)
        return 1
    if args.only is None:
        only = set(ASPECTS) if args.base is not None else set(ASPECTS) - NEEDS_BASE
    else:
        only = set(args.only)
        if only & NEEDS_BASE and args.base is None:
            print("--only diff・flow には、--base <直す前のファイル> が必要です", file=sys.stderr)
            return 1
    text = note.read_text(encoding="utf-8")
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    out = REPORTS / f"{note.stem}-{stamp}"
    base_text = args.base.read_text(encoding="utf-8") if args.base else None
    blocks = changed_blocks(base_text, text) if base_text is not None else None
    sections = changed_blocks(base_text, text, SECTION_RE) if base_text is not None else None
    # 指示は、ドライランと実際の起動で同じものを使う（差分は、起動する前に make_patch がこの場所に書く）
    patch_path = out / "changes.patch" if args.base else None
    jobs = build_jobs(note, text, only, patch_path, blocks, sections)
    if not jobs:
        print("起動する監査がありません", file=sys.stderr)
        return 1

    if args.dry_run:
        print("起動する監査：" + "、".join(jobs))
        if blocks:
            print("流れの監査の範囲（行）：" + "、".join(f"{a}–{b}" for a, b in blocks))
        return 0

    executable = shutil.which("codex.cmd" if os.name == "nt" else "codex")
    if executable is None:
        print("Codex CLI が見つかりません", file=sys.stderr)
        return 1
    out.mkdir(parents=True, exist_ok=True)
    if args.base:
        make_patch(args.base.resolve(), note, out)  # patch_path（out / "changes.patch"）に書く
    log_file = out / "log.txt"
    lock = threading.Lock()
    failed: list[str] = []

    def log(message: str) -> None:
        line = f"{datetime.datetime.now():%H:%M:%S} {message}"
        with lock:
            print(line, flush=True)
            with log_file.open("a", encoding="utf-8") as handle:
                handle.write(line + "\n")

    def run(name: str, prompt: str) -> None:
        answer = out / f"{name}.md"
        log(f"{name}: 開始")
        start = datetime.datetime.now()
        try:
            result = subprocess.run(
                codex_command(executable, answer), cwd=ROOT, input=prompt, text=True, encoding="utf-8",
                errors="replace", capture_output=True, timeout=args.timeout, check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            failed.append(name)
            log(f"{name}: 完了できず（{type(error).__name__}）")
            return
        seconds = (datetime.datetime.now() - start).seconds
        if result.returncode != 0 or not answer.exists() or not answer.read_text(encoding="utf-8").strip():
            failed.append(name)
            (out / f"{name}.stderr.txt").write_text(result.stderr[-20000:], encoding="utf-8")
            log(f"{name}: 完了できず（終了コード {result.returncode}、{seconds} 秒）")
            return
        log(f"{name}: 終了（{seconds} 秒、{answer.stat().st_size} バイト）")

    log(f"対象：{note}（監査 {len(jobs)} 個を同時に起動、上限 {args.timeout} 秒）")
    threads = [threading.Thread(target=run, args=item) for item in jobs.items()]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    log(f"すべて終了。報告：{out}")
    if failed:
        print("完了できなかった監査：" + "、".join(failed), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
