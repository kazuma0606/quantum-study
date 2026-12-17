"""TeX のインストールがない環境でも、原稿と組版用データの対応を検査する。"""

import re
from hashlib import sha256
from types import SimpleNamespace

import pytest

import build_measurement_pdf as book


@pytest.fixture(scope="module")
def manuscript():
    source = book.SOURCE.read_text(encoding="utf-8")
    text, paths = book.render(source)
    return source, text, paths


def test_whole_manuscript_and_reciprocal_notes(manuscript):
    source, text, images = manuscript
    assert "md-sha256=" + sha256(source.encode()).hexdigest() in text
    assert all((book.SOURCE.parent / img).is_file() for img in images)
    assert text.count(r"\begin{pairlead}") == text.count(r"\end{pairlead}") == 2
    assert r"\go{p16-1d}{図1と比べる" in text
    assert r"\go{p16-1d-2}{図2と比べる" in text
    for key in re.findall(r'<a id="cite16-(\d+)">', source):
        for here, there in (("ref16", "cite16"), ("cite16", "ref16")):
            assert text.count(r"\locate{%s-%s}" % (here, key)) == 1
            assert text.count(r"\jump{%s-%s}{＊%s}" % (there, key, key)) == 1
    assert r"\endhead" in text and r"\begin{tabular}" in text
    assert text.count(r"\eqentry{") == len(book.TAG.findall(source))


def test_lost_equation_or_figure_stops_publication(manuscript):
    source, text, paths = manuscript
    for altered, message in [
        (text.replace(r"\expression{eq-G-3}{G-3}{", r"\expression{eq-G-3}{G-3}{-", 1), "別行数式"),
        (text.replace(r"\eqentry{eq-F-2}", r"\eqentry{eq-F-1}", 1), "索引"),
        (text.replace(r"\illustration{mp29}", r"\skipped{mp29}", 1), "図"),
        (text.replace(r"\locate{cite16-2}", "", 1), "未定義"),
        (text + r"\locate{cite16-1}", "重複"),
        (text.replace(r"\jump{ref16-3}", r"\jump{ref16-4}", 1), "内部リンク"),
        (text.replace(r"$\alpha_x$", "α"), "文中"),
    ]:
        with pytest.raises(ValueError, match=message):
            book.check_document(source, altered, paths)


def test_inline_separates_asterisk_and_equation_reference():
    line = r"**確率**　$\alpha_x^*\alpha_x$ は (F-2) と（G-4）を参照。"
    result = book.inline(line)
    assert r"\sublead{確率}" in result and r"$\alpha_x^*\alpha_x$" in result
    assert r"\eqgo{eq-F-2}{(F-2)}" in result
    assert r"\eqgo{eq-G-4}{（G-4）}" in result
    with pytest.raises(ValueError, match="記号"):
        book.inline("確率 $p")


def test_wrapping_preserves_equalities_and_matrix():
    expr = r"\sum_{i=1}^N p_i=\frac{1}{N}\sum_{i=1}^N 1=\frac{N}{N}=1\qquad(N=123456789)"
    wrapped = book.continuation(expr)
    assert wrapped.count(r"\\ &{}=") == 3
    assert wrapped.count("=") == expr.count("=")
    assert r"\sum_{i=1}" in wrapped and r"(N=123456789)" in wrapped
    assert not book.continuation(r"\begin{pmatrix}" + "1&0" * 30 + r"\end{pmatrix}=M")
    with pytest.raises(ValueError, match="式番号"):
        book.display(r"x=y\tag{G-1}\tag{G-2}", 1)


def test_unprintable_text_and_overflow_are_errors():
    book.check_log("BOOKWRAP 999")
    for warning in ("Overfull \\hbox", "Missing character: ř", "BOOKFIT 8", "LaTeX Warning: undefined"):
        with pytest.raises(ValueError, match="組版"):
            book.check_log(warning)
    with pytest.raises(ValueError, match="表の列"):
        book.table(["|a|b|", "|---|---|", "|1|"])


def test_failure_keeps_existing_pdf(tmp_path, monkeypatch, manuscript):
    _, document, images = manuscript
    monkeypatch.setattr(book, "render", lambda source: (document, images))
    monkeypatch.setattr(book.subprocess, "run", lambda *a, **kw: SimpleNamespace(returncode=1, stdout="error"))
    out = tmp_path / "previous.pdf"
    out.write_bytes(b"original")
    with pytest.raises(RuntimeError, match="xelatex"):
        book.make_pdf(out)
    assert out.read_bytes() == b"original"
    assert list(tmp_path.iterdir()) == [out]
    with pytest.raises(ValueError, match="拡張子"):
        book.make_pdf(tmp_path / "notes.md")


def test_markdown_only_links_and_printed_sources(manuscript):
    source, text, _ = manuscript
    rows = [line for line in source.splitlines() if book.is_supplement(line)]
    assert rows
    for row in rows:
        for _, target in re.findall(r"\[([^]]+)\]\(([^)]+)\)", row):
            path, _, key = target.partition("#")
            asset = (book.SOURCE.parent / path).resolve()
            assert asset.is_relative_to(book.ROOT) and asset.is_file()
            if key:
                assert key in book.ANCHOR.findall(asset.read_text(encoding="utf-8"))
    for name in ("関連資料", "編集案", "固定版 48f8312", "kazuma0606/quantum-study",
                 "test\\_", "experiments/", ".py}", ".md}"):
        assert name not in text
    assert r"\href{https://github.com/leanprover-community/" in text
    assert r"\go{A-guide}" in text and r"\locate{A-guide}" in text


def test_supplements_cannot_silently_hide_body_or_citations():
    row = "**関連資料**　[関数](../01_基礎・ベクトル解析/functions.md#p9-7)"
    assert book.is_supplement(row + "　[コード](figures/script.py)")
    assert not book.is_supplement("この段落は印刷する。")
    for extra in ("　補足です。", "　$x$", "　[本文](#p15-3)", "　[＊1](https://example.org)",
                  "　[不正](/file.py)", "　[式 $a$](extra.md)"):
        with pytest.raises(ValueError, match="関連資料"):
            book.is_supplement(row + extra)
    with pytest.raises(ValueError, match="相対リンク"):
        book.inline("詳細は[別資料](functions.md#p9-7)にあります。")


def test_only_check_identifiers_are_removed_from_the_printed_table():
    header = ["| 本書の箇所 | 確かめたこと | テスト |", "|---|---|---|"]
    comparison = r"| (A-11a) | 平均は $2$ | "
    ids = "`test_one`、`test_two`"
    result = book.table(header + [comparison + ids + " |"], checks=True)
    assert r"\eqgo{eq-A-11a}" in result and "平均は $2$" in result
    assert "テスト" not in result and "test" not in result
    for bad in (ids + " と証明", "$m=0$", "`test_one`、参照", "[参照](#p1)", ""):
        with pytest.raises(ValueError, match="テスト列"):
            book.table(header + [comparison + bad + " |"], checks=True)


def test_loss_of_external_source_is_detected(manuscript):
    source, text, paths = manuscript
    damaged = text.replace(r"\href{https://", r"\href{https://wrong.example/", 1)
    with pytest.raises(ValueError, match="外部出典"):
        book.check_document(source, damaged, paths)
