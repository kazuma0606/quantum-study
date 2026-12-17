"""測定ノートの固定版と編集案を読み取り専用で照合する。引数は各作業ツリーのルート。"""

import argparse
import ast
import hashlib
import re
import subprocess
from collections import Counter
from pathlib import Path

from build_toc import build

NOTE = Path("研究ノート/08_量子コンピュータ/measurement_projection_born_rule.md")
EXPERIMENT = Path("experiments/measurement_projection")
FROZEN_SHA256 = "c12702b15b122955b31bad775ca753ef48797476a1148bf63ab79a3255cb54a9"


def check_toc(text, edition):
    generated, _, warnings, _ = build(text)
    if warnings:
        raise ValueError(f"{edition}の目次・リンクに警告 {warnings}")
    if generated != text:
        raise ValueError(f"{edition}の目次・アンカーが再生成結果と違います")
    anchors = re.findall(r'<a id="([^"]+)"></a>', text)
    if len(anchors) != len(set(anchors)):
        raise ValueError(f"{edition}のアンカーが重複しています")
    return set(anchors)


def displays(text):
    """移動時に変えた式番号・再掲注記だけを除く。内容の異なる同名の式や重複を見落とさない。"""
    equations = Counter()
    for formula in re.findall(r"^\$\$\n(.*?)\n\$\$$", text, re.M | re.S):
        formula = re.sub(r"\\tag\{[^}\n]+\}$", "", formula)
        # 固定版では添字の範囲と再掲注記が一つの括弧に入っていた。
        formula = formula.replace(r"\qquad(k\ge1\text{。完全性の証明の式：再掲})", r"\quad(k\ge1)")
        formula = re.sub(r"\\qquad\(\\text\{[^\n]*?再掲\}\)$", "", formula)
        formula = re.sub(
            r"\\qquad\\text\{\([IVX]+-\d+[a-z]?\)(?:, \([IVX]+-\d+\))? の(?:再掲|両端)\}$",
            "",
            formula,
        )
        equations[formula.strip()] += 1
    return equations


def check_appendix_map(fixed, proposal):
    """付録Aの旧番号から、内容が同じ Part XV の式を引けることを確認する。"""
    def numbered(text):
        formulas = {}
        for body in re.findall(r"^\$\$\n(.*?)\n\$\$$", text, re.M | re.S):
            if match := re.search(r"\\tag\{([^}]+)\}", body):
                formulas[match[1]] = body.replace(match[0], "").strip()
        return formulas

    links = re.findall(r"\| (A-\d+) \| \((XV-\d+[a-z]?)\) (?=\|)", proposal)
    if Counter(key for key, _ in links) != Counter(f"A-{k}" for k in range(66, 76)):
        raise ValueError("付録Aの対応表には旧 A-66〜A-75 が各1件必要です")
    old, new = numbered(fixed), numbered(proposal)
    for key, target in links:
        if key not in old or key in new or old[key] != new.get(target):
            raise ValueError(f"付録Aの対応表と数式が一致しません {key} → {target}")


def check_relocation(fixed, proposal):
    # この行番号は SHA-256 を照合した固定版にだけ使う。
    lines = fixed.splitlines()
    original = displays("\n".join(lines[7100:10710]))
    if original.total() != 383:
        raise ValueError(f"固定版 7101〜10710 行から抽出した数式が {original.total()} 件です。383 件のはずです")
    moved = proposal[proposal.index("# Part XV："):proposal.index("# まとめ")]
    missing = original - displays(moved)
    if missing:
        raise ValueError(f"移動した数式の差分 {missing.total()} 件。最初の式 {next(iter(missing))[:130]}")
    for i, (source, repeat) in enumerate([(7572, 8880), (7608, 8888), (7692, 8894), (7736, 8944)], 4):
        tag = f"XV-{i}"
        formula = lines[source - 1] + r"\tag{" + tag + "}"
        annotation = "両端" if i == 7 else "再掲"
        copy = lines[repeat - 1].split(r"\qquad(\text")[0] + rf"\qquad\text{{({tag}) の{annotation}}}"
        if formula not in moved or copy not in moved:
            raise ValueError(f"固定版 {repeat}→{source} 行の ({tag}) の対応が変わっています")
    check_appendix_map(fixed, proposal)
    return original.total()


def check_references(proposal, test_source):
    tags = Counter(re.findall(r"\\tag\{([^}]+)\}", proposal))
    duplicates = [t for t, count in tags.items() if count > 1]
    if duplicates:
        raise ValueError(f"式番号が重複しています {duplicates}")
    # 数字のほか、テンソル積の左右 (L), (R) と置換行列の (★) を使う。
    references = set(re.findall(r"[（(]\s*((?:[A-G]|[IVX]+)-\d+[a-z]?|[LR★])\s*[）)]", proposal))
    missing = references - tags.keys()
    if missing:
        raise ValueError(f"参照先のない式番号 {sorted(missing)}")
    appendix = proposal[proposal.index("# 付録D："):proposal.index("# 付録E：")]
    tests = {node.name for node in ast.parse(test_source).body if isinstance(node, ast.FunctionDef)}
    cited = set(re.findall(r"\btest_\w+", appendix))
    if not cited or cited - tests:
        raise ValueError(f"付録Dのテスト名を照合できません {sorted(cited - tests)}")
    return len(tags), len(cited)


def check_checkpoint(fixed_memo, draft_memo, draft_bytes, last_change):
    """保存時と復元時に限り、両版で共有する作業メモの現在地を実物と照合する。"""
    if fixed_memo != draft_memo:
        raise ValueError("固定版と編集案の作業メモが一致しません")
    # 作業履歴の欄に残した以前のハッシュを、現在の記録と取り違えない。
    records = re.findall(
        r"編集案の原稿最終変更は `([0-9a-f]{7,40})`。([0-9,]+) 行、SHA-256 は `([0-9a-f]{64})`",
        draft_memo.decode("utf-8"),
    )
    if len(records) != 1:
        raise ValueError("作業メモに編集案の原稿最終変更・行数・SHA-256 を一組記載してください")
    revision, lines, expected = records[0]
    if not last_change.startswith(revision):
        raise ValueError(f"編集案の原稿最終変更は作業メモで {revision}、Git では {last_change}")
    actual = hashlib.sha256(draft_bytes).hexdigest()
    if expected != actual:
        raise ValueError(f"編集案の SHA-256 が作業メモと異なります。実際の値は {actual}")
    count = len(draft_bytes.splitlines())
    if int(lines.replace(",", "")) != count:
        raise ValueError(f"編集案の行数が作業メモと異なります。実際は {count} 行")
    return revision


def check(fixed_root, draft_root, *, checkpoint=False):
    raw = (fixed_root / NOTE).read_bytes()
    if hashlib.sha256(raw).hexdigest() != FROZEN_SHA256:
        raise ValueError("固定版が再添付原稿の SHA-256 と一致しません")
    fixed = raw.decode("utf-8")
    draft_bytes = (draft_root / NOTE).read_bytes()
    proposal = draft_bytes.decode("utf-8")
    parts = re.findall(r"^# Part ([IVX]+)：", proposal, re.M)
    if parts != "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI".split():
        raise ValueError("編集案の Part I〜XVI の順序を確認してください")
    lost = check_toc(fixed, "固定版") - check_toc(proposal, "編集案")
    if lost:
        raise ValueError(f"固定版から失われたアンカー {sorted(lost)}")
    for pattern, label in [(r"!\[[^\]]*\]\([^)]+\)", "図"), (r"<!-- 出典.*?-->", "出典コメント")]:
        if Counter(re.findall(pattern, fixed, re.S)) - Counter(re.findall(pattern, proposal, re.S)):
            raise ValueError(f"固定版の{label}が保持されていません")
    count = check_relocation(fixed, proposal)
    source = (draft_root / EXPERIMENT / "tests/test_measurement_projection.py").read_text(encoding="utf-8")
    tags, cited = check_references(proposal, source)
    if checkpoint:
        memo = EXPERIMENT / "README.md"
        last_change = subprocess.check_output(
            ["git", "log", "-1", "--format=%H", "--", str(NOTE)], cwd=draft_root, text=True
        ).strip()
        revision = check_checkpoint(
            (fixed_root / memo).read_bytes(), (draft_root / memo).read_bytes(), draft_bytes, last_change
        )
        print(f"両版の作業メモが一致。編集案の原稿最終変更 {revision}、行数、SHA-256 を確認。")
    print(
        "固定版の SHA-256 を確認。両版で目次の再生成差分なし。旧アンカー、図、出典コメントを保持。"
        f"移動した別行数式 {count} 件、式番号 {tags} 件、付録Dのテスト名 {cited} 件を照合。"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixed", type=Path, help="固定版のルート")
    parser.add_argument("proposal", type=Path, help="編集案のルート")
    parser.add_argument(
        "--checkpoint", action="store_true", help="Git の原稿最終変更、行数、SHA-256 を両版の作業メモと照合"
    )
    args = parser.parse_args()
    try:
        check(args.fixed, args.proposal, checkpoint=args.checkpoint)
    except (OSError, ValueError, SyntaxError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"照合を中止しました。{error}\n")
