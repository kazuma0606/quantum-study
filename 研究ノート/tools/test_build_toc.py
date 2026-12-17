"""測定ノートの長い本編と付録を繰り返し生成しても参照先を保つ。"""

from build_toc import build


def test_part_xvi_and_appendix_e():
    source = """# 測定

<a id="toc"></a>

<!-- toc:start -->
<!-- toc:end -->

# Part XVI：積分

## 1. 単関数

# 付録D：検算

# 付録E：グラム行列

## E-1. 定義

## E-3. まとめ
"""
    generated, heads, warnings, _ = build(source)
    assert not warnings
    assert [h[2] for h in heads] == ["p16", "p16-1", "appD", "appE", "E-1", "E-3"]
    for _, _, anchor, _, _ in heads:
        assert generated.count(f'<a id="{anchor}"></a>') == 1
        assert f"](#{anchor})" in generated
    assert build(generated)[0] == generated


def test_numbered_appendix_subsections_only_enter_local_toc():
    source = """# 測定

<a id="toc"></a>

<!-- toc:start -->
<!-- toc:end -->

# Part III：テンソル積

#### 2-f-1. 設定

# 付録A：検算

## A-5. 一般の測定

### A-5-3. 環境

#### A-5-3-1. 基底の延長

#### 数値例
"""
    generated, heads, warnings, _ = build(source)
    assert not warnings
    assert [h[2] for h in heads] == ["p3", "appA", "A-5", "A-5-3", "A-5-3-1"]
    toc, body = generated.split("<!-- toc:end -->")
    assert "A-5-3-1" not in toc
    assert "    - [A-5-3-1. 基底の延長](#A-5-3-1)" in body
    assert build(generated)[0] == generated


def test_recovery_check_catches_stale_toc_without_writing():
    import pytest
    from check_measurement_manuscripts import check_toc

    source = """# 測定

<a id="toc"></a>

<!-- toc:start -->
<!-- toc:end -->

# Part XVI：積分
"""
    generated = build(source)[0]
    assert check_toc(generated, "編集案") == {"toc", "p16"}
    with pytest.raises(ValueError, match="再生成結果"):
        check_toc(generated.replace("：積分](#p16)", "：旧名](#p16)"), "編集案")


def test_recovery_check_preserves_multiplicity_and_index_range():
    from check_measurement_manuscripts import displays

    def display(formula):
        return f"$$\n{formula}\n$$\n"

    body = r"\chi_k=y+r\quad(k\ge1)"
    tagged = display(body + r"\tag{XV-22}")
    copy = display(body + r"\qquad\text{(XV-22) の再掲}")
    old = display(r"\chi_k=y+r\qquad(k\ge1\text{。完全性の証明の式：再掲})")
    assert displays(tagged + copy) == displays(old + old) == {body: 2}
    assert displays(copy.replace(r"\ge1", r"\ge0")) != displays(old)
    assert displays(copy.replace("+r", "-r")) != displays(old)
    assert displays(old + old) - displays(tagged) == {body: 1}


def test_recovery_check_catches_missing_references_and_tests():
    import pytest
    from check_measurement_manuscripts import check_references

    source = r"""\tag{XVI-13c}
（XVI-13c）
# 付録D：検算
test_example
# 付録E：まとめ
"""
    test = "def test_example(): pass"
    assert check_references(source, test) == (1, 1)
    with pytest.raises(ValueError, match="参照先"):
        check_references(source.replace("（XVI-13c）", "(XVI-13d)"), test)
    with pytest.raises(ValueError, match="重複"):
        check_references(source + r"\tag{XVI-13c}", test)
    for label in ("L", "R", "★"):
        with pytest.raises(ValueError, match="参照先"):
            check_references(f"（ {label} ）" + source, test)
        assert check_references(r"\tag{" + label + f"}}（{label}）" + source, test) == (2, 1)
    with pytest.raises(ValueError, match="付録D"):
        check_references(source, "# test_example")


def test_checkpoint_matches_memo_with_frozen_and_draft_separate():
    import hashlib

    import pytest
    from check_measurement_manuscripts import check_checkpoint

    draft = ("検算\n" * 1000 + "最終行").encode()
    revision = "1234567890abcdef" * 2 + "12345678"
    digest = hashlib.sha256(draft).hexdigest()
    memo = f"編集案の原稿最終変更は `{revision[:7]}`。1,001 行、SHA-256 は `{digest}`。".encode()
    assert check_checkpoint(memo, memo, draft, revision) == revision[:7]
    with pytest.raises(ValueError, match="作業メモが一致"):
        check_checkpoint(memo, memo + b"!", draft, revision)
    with pytest.raises(ValueError, match="Git"):
        check_checkpoint(memo, memo, draft, "a" * 40)
    with pytest.raises(ValueError, match="SHA-256"):
        check_checkpoint(memo, memo, draft + b"!", revision)
    wrong = memo.replace(b"1,001", b"1,000")
    with pytest.raises(ValueError, match="行数"):
        check_checkpoint(wrong, wrong, draft, revision)
    for broken in (b"", memo + memo):
        with pytest.raises(ValueError, match="一組"):
            check_checkpoint(broken, broken, draft, revision)


def test_appendix_f_g_links_and_equation_references():
    import pytest
    from check_measurement_manuscripts import check_references

    source = """# 測定

<a id="toc"></a>

<!-- toc:start -->
<!-- toc:end -->

# 付録D：検算

test_example

# 付録E：まとめ
"""
    for letter in "FG":
        source += f"\n# 付録{letter}：測定\n\n## {letter}-1. 設定\n\n（{letter}-1）\n\n$$\nx=1\\tag{{{letter}-1}}\n$$\n"
    text, _, warnings, _ = build(source)
    assert not warnings and build(text)[0] == text
    test = "def test_example(): pass"
    assert check_references(text, test) == (2, 1)
    for letter in "FG":
        assert f"](#{letter}-1)" in text and f' id="app{letter}"' in text
        with pytest.raises(ValueError, match=f"{letter}-999"):
            check_references(text + f"({letter}-999)", test)


def test_appendix_map_tracks_the_original_equation_contents():
    import pytest
    from check_measurement_manuscripts import check_appendix_map

    def formula(n, tag):
        return "$$\n" + rf"t^{n}\tag{{{tag}}}" + "\n$$\n"

    fixed = "".join(formula(i, f"A-{i}") for i in range(66, 76))
    moved = "".join(formula(i, f"XV-{i-55}") for i in range(66, 76))
    rows = [f"| A-{i} | (XV-{i-55}) | A-{i+5} | (XV-{i-50}) |\n" for i in range(66, 71)]
    table = "".join(rows)
    check_appendix_map(fixed, moved + table)
    for broken in (table + rows[0], table.removeprefix(rows[0]), table.replace("XV-11", "XV-12")):
        with pytest.raises(ValueError, match="対応表"):
            check_appendix_map(fixed, moved + broken)
    with pytest.raises(ValueError, match="A-75"):
        check_appendix_map(fixed, moved.replace("t^75", "t^74") + table)
