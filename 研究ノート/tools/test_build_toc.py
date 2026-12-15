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
