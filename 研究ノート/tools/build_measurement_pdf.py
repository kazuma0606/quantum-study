"""編集案の Markdown を XeLaTeX で組む。生成物は作業ツリーの外に置ける。

python 研究ノート/tools/build_measurement_pdf.py --output ../measurement.pdf
python 研究ノート/tools/build_measurement_pdf.py --check-pdf ../measurement.pdf  # PyMuPDF を使用
本文・図・目次・式番号の入力はノートの1ファイルとその参照画像だけ。
このノートの Markdown 方言に限定し、見出しとリンクは build_toc と照合する。
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from build_toc import build, plain
from check_measurement_manuscripts import NOTE

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = ROOT / NOTE
TEMPLATE = HERE / "measurement_book.tex"
# 別資料を読まなくても追える本文を印刷する。対象はリンクだけを並べた独立行に限る。
SUPPLEMENT = "**関連資料**"
LOCAL_LINK = re.compile(r"\[[^][<>$\x60]+\]\((?:\.\./){0,2}(?:[\w・-]+/)*[\w-]+\.(?:md|py)(?:#[\w-]+)?\)")
SOURCE_LINK = re.compile(r"\]\((https?://[^ )]+)\)")
CHECK_HEADER = ["本書の箇所", "確かめたこと", "テスト"]
CHECK_IDS = re.compile(r"\x60test_\w+\x60(?:、\x60test_\w+\x60)*|\x60figures/make_measurement_projection_figures\.py\x60")
TAG = re.compile(r"\\tag\{([^}]+)\}")
ANCHOR = re.compile(r'<a id="([^"]+)"></a>')
REF = re.compile(r"[（(]((?:[IVX]+|[A-G])-\d+[a-z]?|[LR★])[）)]")
IMAGE = re.compile(r"!\[(.*?)\]\((figures/mp\d+_\w+\.png)\)")
TOKENS = re.compile(
    r'(?P<anchor><a id="[^"]+"></a>)|(?P<sup><sup>.*?</sup>)|'
    r'(?P<link>\[[^\]]+\]\([^ )]+\))|(?P<code>\x60[^\x60]+\x60)|'
    r'(?P<math>\$[^$]+\$)|(?P<weight>\*\*?)'
)
ESCAPES = str.maketrans({
    "ř": r"{\latin ř}",
    "\\": r"\textbackslash{}", "^": r"\textasciicircum{}", "~": r"\textasciitilde{}",
    **{c: "\\"+c for c in "#%&{}_$"},
})
LEVEL = ("", "major", "leveltwo", "levelthree", "levelfour")


def tex(s):
    return s.translate(ESCAPES)


def eqid(tag):
    return "eq-" + tag.replace("★", "star")


def code_text(s):
    # 日本語コメントも印刷する。識別子を途中で折る場合に文字を追加しない。
    return "".join(
        r"\inlinecode{" + tex(part).replace(r"\_", r"\_\allowbreak{}").replace("/", r"/\allowbreak{}")
        .replace(".", r".\allowbreak{}").replace(" ", r"\ ") + "}"
        if part.isascii() else tex(part)
        for part in re.findall(r"[\x00-\x7f]+|[^\x00-\x7f]+", s)
    )


def is_supplement(text):
    if not text.startswith(SUPPLEMENT):
        return False
    # 数式や本文、出典、書内リンクが一緒に書かれていたら黙って消さない。
    links = text[len(SUPPLEMENT):].strip().split("　")
    if not all(LOCAL_LINK.fullmatch(link) for link in links):
        raise ValueError("関連資料の行には相対リンクだけを置いてください " + text)
    return True


def href(target):
    if not target.startswith(("https://", "http://")):
        raise ValueError("本文の相対リンクを関連資料の行に分けてください " + target)
    return target.replace("%", r"\%").replace("#", r"\#")


def running_text(s):
    # 句読点と数式・参照の間にある改行候補を XeTeX に伝える。
    return re.sub(r"([、。〜])(?=\S|$)", r"\1\\allowbreak{}", tex(s))


def prose(s, refs):
    if not refs:
        return running_text(s)
    parts, start = [], 0
    for m in REF.finditer(s):
        parts.extend((running_text(s[start:m.start()]), r"\eqgo{%s}{%s}" % (eqid(m[1]), m[0])))
        start = m.end()
    return "".join(parts) + running_text(s[start:])


def inline(s, *, refs=True):
    """先に数式とコードを切り出し、積・複素共役の * を強調に使わない。"""
    out, emphasis, start = [], [], 0
    for match in TOKENS.finditer(s):
        out.append(prose(s[start:match.start()], refs))
        start = match.end()
        val, kind = match[0], match.lastgroup
        if kind == "math":
            out.append(val)
        elif kind == "anchor":
            out.append(r"\locate{%s}" % ANCHOR.fullmatch(val)[1])
        elif kind == "sup":
            out.append(r"\nobreak\textsuperscript{%s}" % inline(val[5:-6]))
        elif kind == "code":
            out.append(code_text(val[1:-1]))
        elif kind == "link":
            title, target = val[1:-1].split("](", 1)
            if target.startswith("#"):
                out.append(r"\jump{%s}{%s}" % (target[1:], inline(title, refs=False)))
            else:
                out.append(r"\href{%s}{%s}" % (href(target), inline(title, refs=False)))
        elif emphasis and emphasis[-1] == val:
            emphasis.pop()
            out.append("}")
        else:
            emphasis.append(val)
            out.append(r"\sublead{" if val == "**" else r"\bookemph{")
    if emphasis or "$" in s[start:]:
        raise ValueError("文中の記号の対応を確認 " + s[:130])
    return "".join(out) + prose(s[start:], refs)


def continuation(expr):
    """長い一行用の改行候補。TeX の実測で幅を超えたときだけ利用する。"""
    if len(expr) < 70 or "\n" in expr or r"\left" in expr or r"\boxed" in expr:
        return ""
    # 隣り合う行列、成分の組は2列ごと。再掲の出所も省かない。
    rows = re.split(r"(?<=,)\\qquad\s*|(?<=,)\\quad\s*", expr)
    if len(rows) == 4:
        result = [r"\quad ".join(rows[:2]), r"\quad ".join(rows[2:])]
    elif len(rows) == 2:
        result = rows
    elif r"\qquad(\text" in expr and "固有ベクトル" in expr:
        result = expr.split(r"\qquad")
    else:
        depth = 0
        cuts = []
        for pos, ch in enumerate(expr):
            if ch in "{([":
                depth += 1
            elif ch in "})]":
                depth -= 1
            elif ch == "=" and depth == 0:
                cuts.append(pos)
        if not cuts or depth or r"\begin" in expr:
            return ""
        result = [expr[:cuts[0]]]
        result.extend("{}"+expr[i:j] for i, j in zip(cuts, cuts[1:]+[len(expr)]))
    return r"\begin{aligned}&" + r"\\ &".join(result) + r"\end{aligned}"


def display(s, line):
    tags = TAG.findall(s)
    if len(tags) > 1:
        raise ValueError(f"{line}行目の式番号が複数")
    label = tags[0] if tags else ""
    expr = TAG.sub("", s).strip()
    return r"\expression{%s}{%s}{%s}{%s}{%s}" % (
        eqid(label) if label else "", label, expr, continuation(expr), line
    )


# 本文の表を列の役割で区別する。行番号が変わっても見出しは変わらない。
WIDTHS = {
    "読む範囲": (23, 34, 43), "確かめたいこと": (38, 28, 34), "記法": (34, 66),
    "対象": (25, 46, 29), "量子ビット数": (25, 45, 30), "成分": (16,)+(10.5,)*8,
    "項": (15, 18, 25, 42), "入力$x": (15, 28, 30, 27), "入力 $x": (20, 45, 35),
    r"$\theta": (13, 23, 20, 44), "入力の準備": (29, 20, 26, 25),
    "手順": (19, 55, 26), r"$\lvert2": (19, 18, 33, 30),
    "手元": (34, 66), "線形最小": (49, 51), "書き方": (20, 33, 27, 20),
    "問う対象": (23, 45, 32), "値": (14, 46, 40), "問い": (42, 58), "装置": (22, 35, 43),
    "性質": (29, 71), "本編の問い": (36, 34, 30), "語": (19, 30, 25, 26),
    "記号": (11, 37, 52), "本書の箇所": (26, 74), "確かめたい計算": (43, 23, 34),
    "$s$": (10, 21, 21, 21, 27), "測る手順": (23, 26, 26, 25), "測る順序": (22, 18, 39, 21),
}


def table_widths(head):
    if len(head) == 6:
        return (9, 19, 20, 12, 23, 17)
    if head[0] == "手順" and len(head) == 5:
        return (13, 13, 32, 22, 20)
    if head[0] == "関数":
        return (22, 34, 44) if len(head) == 3 else (24, 35, 15, 26)
    if head[0] == "例":
        return (37, 29, 11, 23)
    if not head[0] and len(head) == 4:
        return (10, 22, 42, 26)
    if not head[0] and len(head) == 3:
        return (18, 41, 41)
    for start, widths in WIDTHS.items():
        if head[0].startswith(start) and len(head) == len(widths):
            return widths
    return [100/len(head)] * len(head)


def table(rows, *, checks=False):
    cells = [[v.strip() for v in line[1:-1].split("|")] for line in rows]
    n = len(cells[0])
    if (len(cells) < 3 or any(len(row) != n for row in cells)
            or not set("".join(cells[1])) <= set("-: ")):
        raise ValueError("表の列を確認 " + rows[0])
    if checks:
        # Markdown の付録Dだけが具体的なテスト名を必要とする。説明欄は全行を残す。
        if cells[0] != CHECK_HEADER or not all(CHECK_IDS.fullmatch(row[-1]) for row in cells[2:]):
            raise ValueError("付録Dのテスト列を確認してください")
        cells = [row[:-1] for row in cells]
    width = table_widths(cells[0])
    if len(width) != len(cells[0]):
        raise ValueError("表の列幅を確認 " + rows[0])
    spec = "".join(r"p{\dimexpr%.6f\linewidth-2\tabcolsep\relax}" % (x/100) for x in width)

    def row(line, command):
        return " & ".join(command+"{"+inline(v)+"}" for v in line) + r"\\"

    header = r"\rowcolor{mint}" + row(cells[0], r"\headtext")
    # 短い比較表では対になる行を改ページで分けない。長い検算一覧だけ見出しを再掲する。
    long = len(cells) > 20
    begin = r"\begin{longtable}" if long else r"\noindent\begin{tabular}"
    end = r"\end{longtable}" if long else r"\end{tabular}\par"
    return "\n".join([
        r"\par\addvspace{6pt}\begingroup\smallfont\setlength{\extrarowheight}{3.5pt}\arrayrulecolor{linegray}",
        begin + "{" + spec + "}", header + (r"\endhead" if long else ""),
        *(row(line, r"\celltext")+r"\hline" for line in cells[2:]),
        end + r"\endgroup\addvspace{6pt}",
    ])


def bookmark(key, title, level=0):
    text = plain(title.replace(r"\Psi", "Ψ")).replace("\\", "")
    return r"\bookmark[dest=%s,level=%d]{%s}" % (key, level, tex(text))


def chapter_title(label):
    name, _, title = label.partition("：")
    return ("本編", name) if not title else (name, title)


def chapter(key, label, title, *, section=""):
    # Part V のベクトルから VI の確率を求める短い計算は同じページに置く。
    start = r"\clearpage\normalspace\runhead{%s}{%s}{%s}" % (inline(title), key, label)
    if key == "p6":
        start = (r"\par\ifdim\pagetotal<.55\textheight"
                 r"\runhead{正解の成分とノルムの2乗}{p5}{Part V・VI}"
                 r"\vspace{10mm}{\color{linegray}\hrule}\vspace{9mm}\else " + start + r"\fi")
    elif key in {"p8", "p9", "p13", "p14"}:
        start += r"\shortspace"
    return "\n".join([
        start,
        bookmark(key, section or title),
        r"\major{%s}{%s}{%s}" % (key, label, inline(title)),
    ])


def contents(heads, local=None):
    """全体目次は目的別の4ページ。小目次は Markdown の階層と同じ。"""
    groups = {"p1": "正解を読む確率", "p9": "測定後の状態と測定装置",
              "p15": "発展編　無限次元の測定", "summary": "まとめと付録"}
    out = []
    if local:
        out.append(r"\tocname{%s}" % ("この付録の内容" if local.startswith("app") else "この Part の内容"))
    for _, level, key, label, parent in heads:
        if local:
            if parent != local or level == 1:
                continue
            level -= 1
        elif level > 2:
            continue
        if not local and key in groups:
            nr = list(groups).index(key)+1
            name = "目次　%02d ／ 04" % nr
            out.append(chapter("toc" if nr == 1 else f"toc{nr}", name, groups[key], section=name+"　"+groups[key]))
            if nr == 1:
                out.append(r"\smallfont\go{notation}{記法と約束　\pnum{notation}}　　"
                           r"\go{figures}{図の索引　\pnum{figures}}　　\go{equations}{式番号索引　\pnum{equations}}\par")
        if level == 1:
            out.append(r"\par\Needspace{39pt}\vspace{4pt}")
        out.append(r"\tocline{%d}{%d}{%s}{%s}" % (level-1, (level-1)*6, key, inline(label)))
    out.append(r"\tocend\bodyfont")
    return "\n".join(out)


def indexes(images, equations, titles):
    out = []
    for i, (key, title, parent, _) in enumerate(images):
        if i == 0 or (parent.startswith("app") and not images[i-1][2].startswith("app")):
            dest = "figures" if i == 0 else f"figures{i}"
            sub = "本編" if i == 0 else "付録"
            out.append(chapter(dest, "図の索引", sub, section="図の索引　"+sub))
        name = chapter_title(titles[parent])[0]
        out.append(r"\vspace{6pt}\tocline{1}{0}{%s}{\makebox[22mm][l]{\bfseries %s}%s}" % (
            key, name, inline(title)))
    for j, ends in enumerate([("p1", "p15"), ("p15", "appA"), ("appA", None)]):
        lo, hi = ends
        dest = "equations" if j == 0 else f"equations{j}"
        label = ("Part I ～ XIV", "Part XV ～ XVI", "付録 A ～ G")[j]
        out.append(chapter(dest, "式番号索引", label, section="式番号索引　"+label))
        out.append(r"\begingroup\parskip=1pt\smallfont\color{muted}式番号の右の数字は掲載ページです。式番号を選ぶと、その式へ移ります。\par")
        if lo == "appA":
            out.append(r"\noindent\go{A-guide}{A-66 ～ A-75 の移動先　付録Aの読み方　\pnum{A-guide}頁}\par")
        active = False
        for part, title in titles.items():
            if part == hi:
                break
            active |= part == lo
            tags = equations.get(part)
            if not active or not tags:
                continue
            out.append(r"\par\Needspace{35pt}\vspace{1.5pt}\noindent{\bfseries\go{%s}{%s}}\par\nobreak" % (
                part, inline(title)))
            for i in range(0, len(tags), 5):
                out.append(r"\noindent " + "".join(r"\eqentry{%s}{(%s)}" % (eqid(tag), tag)
                                                   for tag in tags[i:i+5]) + r"\par")
        out.append(r"\endgroup")
    out.append(r"\locate{last}")
    return "\n".join(out)


def figure_title(name, alt):
    # 索引の一行に収まらない代替テキストは見出しを短くする。
    return {
        "mp02": r"$P_{11}\otimes I_2$ の行列", "mp22": r"$\chi_0,\chi_1,\chi_2$ のグラフ",
        "mp23": r"$|t|$ と $e_0,\ldots,e_N$ の線形結合 $s_N$",
        "mp20": "状態ベクトルの集合と線形結合、規格化",
        "mp27": "リーマン和　放物線の横軸を8等分する",
        "mp28": "ルベーグ積分の近似　放物線の高さから二つの区間を選ぶ",
        "mp18": "環境の部分トレース　ブロックの対角成分を足す",
        "mp17": r"同じ $E_0$ で結果 0 のあとの状態が違う例",
    }.get(name, alt)


def paragraph(s):
    if s.startswith('<a id="A-guide">'):
        return r"\par\Needspace{415pt}\noindent " + inline(s) + r"\par\nobreak"
    if s.startswith("**照合先**"):
        return r"\par\begingroup\smallfont\raggedright " + inline(s) + r"\par\endgroup"
    if s == "**何を先に分けたか**":
        return r"\par\Needspace{360pt}\noindent " + inline(s) + r"\par\nobreak"
    if s.startswith(("**角度を変数にすると**", "区間の書き方をまとめると", "3つの場合を、表にまとめます", "**ルベーグ積分**を考える出発点")):
        return r"\par\Needspace{199pt}" + inline(s) + r"\par"
    if s.startswith(("最後に、直交化と展開で", "**(5) 付録B の係数行列", "**補足（(A-6) の足す順序）",
                     "階数とエントロピーを、次の4つ", "状態ベクトルの成分を、添字の順に")):
        return r"\par\Needspace{433pt}" + inline(s) + r"\par"
    if s.startswith('<a id="ref16-'):
        return r"\sourceentry{%s}" % inline(s)
    item = re.match(r"^(\s*)(-|\d+\.) (.+)$", s)
    if item:
        return r"\bulletpara{%d}{%s}{%s}" % (
            len(item[1])*3, r"\textbullet" if item[2] == "-" else item[2], inline(item[3]))
    if s == "**出典**":
        return r"\par\Needspace{48pt}\smallskip\noindent{\bfseries\color{teal}出典}\par\nobreak"
    if s.startswith(("**表題の計算へ", "**ここまでの結論", "**有限次元での区切り", "**発展編　",
                     "**ここで読み分け", "**測定の問いに戻ると", "**表題との関係", "**順序と状態")):
        return r"\marknote{%s}" % inline(s)
    if s.startswith("**") and s.endswith("**") and len(s) < 88:
        return r"\par\Needspace{48pt}\noindent %s\par\nobreak" % inline(s)
    return inline(s)+r"\par"


def render(source):
    generated, heads, warnings, _ = build(source)
    if generated != source or warnings:
        raise ValueError("先に Markdown の目次を確認してください " + str(warnings))
    titles = {key: title for _, level, key, title, _ in heads if level == 1}
    lines = source.splitlines()
    title = re.fullmatch(r"# (.*?) ―\$(.*?)\$の導出―", lines[0])
    if not title:
        raise ValueError("ノートの表題を確認してください")
    out = [TEMPLATE.read_text(encoding="utf-8").replace("@@MD_SHA256@@", sha256(source.encode()).hexdigest()),
           r"\cover{%s}{%s}{%s}" % (title[1], title[2], inline(lines[2][2:])),
           chapter("guide", "はじめに", "本書の読み方")]
    images, equations = [], {}
    parent = anchor = ""
    comparison = ""
    i = 3
    while i < len(lines):
        line = i+1
        raw = lines[i]
        text = raw.strip()
        i += 1
        if not text or text == "---" or is_supplement(text):
            continue
        if text in ("<!-- toc:start -->", "<!-- part-toc:start -->"):
            i = lines.index(text.replace(":start", ":end"), i)+1
            out.append(contents(heads, parent if "part-toc" in text else None))
            continue
        if text.startswith("<!--"):
            if not text.endswith("-->"):
                raise ValueError(f"{line}行目のコメントを確認")
            continue
        found = ANCHOR.fullmatch(text)
        if found:
            anchor = found[1]
            continue
        if text.startswith("#"):
            symbols, label = text.split(" ", 1)
            level = len(symbols)
            if text == "## 目次":
                anchor = ""
                continue
            if text == "## 記法と約束":
                out.append(chapter("notation", "はじめに", label))
                parent = "notation"
            elif level == 1:
                parent = anchor
                name, subtitle = chapter_title(label)
                out.append(chapter(parent, name, subtitle, section=label))
            else:
                dest = anchor or f"head-{line}"
                # 比較や反例をまとめた短い最終節は、見出しと計算を一緒に読む。
                if dest in {"p15-1", "p16-1"}:
                    out.append(r"\clearpage")
                elif dest == "p16-1d":
                    comparison = inline(label)
                    out.append(r"\begin{pairlead}")
                elif dest == "F-2":
                    out.append(r"\par\Needspace{314pt}")
                elif dest in {"p10-4", "p12-6d", "G-3"}:
                    out.append(r"\par\Needspace{415pt}")
                out.append(bookmark(dest, label, min(3, level-1)))
                out.append(r"\%s{%s}{%s}" % (LEVEL[level], dest, inline(label)))
            anchor = ""
            continue
        if text.startswith(chr(96)*3):
            end = lines.index(chr(96)*3, i)
            parts = [code_text(v) or r"\strut" for v in lines[i:end]]
            out.append(r"\codesample{"+r"\\ ".join(parts)+"}")
            i = end+1
            continue
        if text.startswith(">"):
            # まとまった引用の中にも数式と表がある。長いブロック内の表は独立に改ページする。
            if i < len(lines) and lines[i].startswith(">"):
                lines[i-1] = text[1:].lstrip()
                while i < len(lines) and lines[i].startswith(">"):
                    lines[i] = lines[i][1:].lstrip()
                    i += 1
                if any(v.startswith("|") for v in lines[line-1:i]):
                    i = line-1
                    continue
                out.append(r"\marknote{")
                j = line-1
                while j < i:
                    if lines[j] == "$$":
                        end = lines.index("$$", j+1, i)
                        expr = "\n".join(lines[j+1:end])
                        equations.setdefault(parent, []).extend(TAG.findall(expr))
                        out.append(display(expr, j+1))
                        j = end
                    elif lines[j]:
                        out.append(paragraph(lines[j]))
                    j += 1
                out.append("}")
            else:
                out.append(r"\marknote{%s}" % inline(text[1:].lstrip()))
            continue
        if text.startswith("$$"):
            if text == "$$":
                j = i
                while j < len(lines) and lines[j].strip() != "$$":
                    j += 1
                if j == len(lines):
                    raise ValueError(f"{line}行目の数式が閉じていません")
                expr = "\n".join(lines[i:j])
                i = j+1
            elif text.endswith("$$"):
                expr = text[2:-2]
            else:
                raise ValueError(f"{line}行目の数式の終端を確認")
            equations.setdefault(parent, []).extend(TAG.findall(expr))
            out.append(display(expr, line))
            continue
        if text.startswith("|") and text.endswith("|"):
            while i < len(lines) and lines[i].startswith("|"):
                i += 1
            out.append(table(lines[line-1:i], checks=parent == "appD"))
            continue
        img = IMAGE.fullmatch(text)
        if img:
            name = Path(img[2]).stem.split("_", 1)[0]
            caption = figure_title(name, img[1])
            images.append((name, caption, parent, img[2]))
            if i+1 < len(lines) and re.fullmatch(r"\*[^*].*\*", lines[i+1]):
                caption = lines[i+1][1:-1]
                i += 2
            caption = inline(caption)
            if name in {"mp27", "mp28"}:
                out.append(r"\end{pairlead}")
                other, number = ("p16-1d-2", 2) if name == "mp27" else ("p16-1d", 1)
                caption += r"\hfill\go{%s}{図%dと比べる　\pnum{%s}頁}" % (other, number, other)
            out.append(r"\illustration{%s}{%s}{%s}{%s}" % (
                name, img[2], chapter_title(titles[parent])[0], caption))
            continue
        if text.startswith("!["):
            raise ValueError(f"{line}行目の図の形式を確認")
        if parent == "p16" and text.startswith("**図2　ルベーグ積分の近似"):
            out.append(r"\begin{pairlead}\levelthree{p16-1d-2}{%s　（続き）}\vfil" % comparison)
        out.append(paragraph(raw))
    out.append(indexes(images, equations, titles))
    out.append(r"\end{document}")
    document = "\n".join(out) + "\n"
    paths = [v[-1] for v in images]
    check_document(source, document, paths)
    return document, paths


def check_document(source, document, paths):
    """組版の前に、別行数式・表・図・式番号索引・リンク先の脱落を検出する。"""
    data = re.sub(r"<!--.*?-->", "", source, flags=re.S)
    # 変換時と違う手順で引用符を取り除き、元の式が順にすべて残ることを確かめる。
    displays = re.findall(r"\$\$(.*?)\$\$", re.sub(r"^> ?", "", data, flags=re.M), re.S)
    blocks = document.split("\n\\expression{")[1:]
    if data.count("$$") != 2 * len(blocks) or len(displays) != len(blocks):
        raise ValueError("別行数式の件数が原稿と一致しません")
    for n, (formula, block) in enumerate(zip(displays, blocks), 1):
        tag = TAG.search(formula)
        number = tag[1] if tag else ""
        prefix = "}{".join([eqid(number) if number else "", number, TAG.sub("", formula).strip(), ""])
        if not block.startswith(prefix):
            raise ValueError(f"別行数式の{n}番目が原稿と一致しません")
    # 本文の式は目次・索引にも現れる。表題の式だけは表紙用の引数に入る。
    front, body = data.split("\n", 1)
    cover_math = front.split("$")[1]
    payload = document.split("\n\\cover{", 1)[1]
    pattern = r"\$([^$\n]+)\$"
    expected = Counter(re.findall(pattern, re.sub(r"\$\$.*?\$\$", "", body, flags=re.S)))
    if cover_math not in payload.splitlines()[0] or expected - Counter(re.findall(pattern, payload)):
        raise ValueError("表題または文中の数式が原稿と一致しません")
    jumps = re.findall(r"\\(?:jump|go)\{([^\\#{}]+)\}", document)
    jumps += re.findall(r"\\tocline\{\d+\}\{\d+\}\{([^{}]+)\}", document)
    if Counter(re.findall(r"\]\(#([^)]+)\)", data)) - Counter(jumps):
        raise ValueError("原稿中の内部リンクが失われました")
    sources = Counter(href(uri) for uri in SOURCE_LINK.findall(data))
    if sources != Counter(re.findall(r"\\href\{([^{}]+)\}", document)):
        raise ValueError("外部出典のリンクが原稿と一致しません")
    tables = re.findall(r"^(?:> )?\|[ :-]+\|[| :-]+$", data, re.M)
    if len(tables) != document.count(r"\begin{tabular}") + document.count(r"\begin{longtable}"):
        raise ValueError("表の件数が原稿と一致しません")
    if paths != [name for _, name in IMAGE.findall(data)] or len(paths) != document.count(r"\illustration{"):
        raise ValueError("図の順序または件数が原稿と一致しません")
    tags = [eqid(t) for t in TAG.findall(data)]
    if tags != re.findall(r"\\eqentry\{([^}]+)\}", document):
        raise ValueError("式番号と索引が一致しません")
    keys = Counter(re.findall(
        r"\\(?:locate|major|leveltwo|levelthree|levelfour|illustration|expression)\{([^#{}]+)\}",
        document,
    ))
    repeated = [k for k, v in keys.items() if v != 1]
    if repeated:
        raise ValueError(f"重複する飛び先 {repeated}")
    required = set(ANCHOR.findall(data)) | set(tags)
    required.update(re.findall(r"\\(?:go|jump|eqgo|eqentry|pnum)\{([^\\#{}]+)\}", document))
    required.update(re.findall(r"\\tocline\{\d+\}\{\d+\}\{([^{}]+)\}", document))
    required.update(re.findall(r"\\bookmark\[dest=([^,]+)", document))
    if document.count(r"\begin{pairlead}") != document.count(r"\end{pairlead}"):
        raise ValueError("積分の比較図とその前の見出しを確認してください")
    if missing := required - keys.keys():
        raise ValueError(f"未定義の飛び先 {sorted(missing)}")


def check_log(log):
    """幅の自動縮小や欠字のある出力で前回の PDF を置き換えない。"""
    errors = [line for line in log.splitlines() if re.search(
        r"^(?:Overfull|Missing character|BOOKFIT|! )|Warning:|:warning:", line, re.I
    )]
    if errors:
        raise ValueError("組版の確認が必要です\n" + "\n".join(errors[:12]))


def make_pdf(output):
    """一時ディレクトリで相互参照が安定するまで組み、完成時にだけ保存する。"""
    output = Path(output)
    if output.suffix.lower() != ".pdf":
        raise ValueError("出力ファイルの拡張子は .pdf にしてください")
    source = SOURCE.read_bytes().decode("utf-8")
    document, images = render(source)
    output.parent.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    # 作成時刻はノートの更新日を既定値にし、復元後の照合を容易にする。
    stamp = re.search(r"\*\*更新\*\* (\d{4}-\d{2}-\d{2})", source.splitlines()[2])
    if stamp:
        date = datetime.fromisoformat(stamp[1]).replace(tzinfo=timezone.utc)
        env.setdefault("SOURCE_DATE_EPOCH", str(int(date.timestamp())))
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        folder = Path(tmp)
        (folder / "book.tex").write_text(document, encoding="utf-8")
        (folder / "figures").mkdir()
        for name in images:
            shutil.copyfile(SOURCE.parent / name, folder / name)

        def run(*args):
            result = subprocess.run(
                args, cwd=folder, env=env, stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace",
            )
            if result.returncode:
                raise RuntimeError(f"{args[0]} の実行に失敗しました\n" + result.stdout[-1600:])
            return result.stdout

        previous = None
        for _ in range(4):
            log = run("xelatex", "-no-shell-escape", "-no-pdf", "-halt-on-error",
                      "-interaction=nonstopmode", "book.tex")
            aux = (folder / "book.aux").read_bytes()
            if aux == previous:
                break
            previous = aux
        else:
            raise ValueError("ページ参照が4回の組版で安定しませんでした")
        check_log(log)
        check_log(run("xdvipdfmx", "-o", "book.pdf", "book.xdv"))
        (folder / "book.pdf").replace(output)
    pages = re.search(r"Output written on .*?\((\d+) pages?", log)
    return (f"{pages[1]}ページ、" if pages else "") + (
        f"図{len(images)}枚、式番号{len(TAG.findall(source))}件、"
        f"長い式の折り返し{log.count('BOOKWRAP')}件"
    )


def check_pdf(path):
    """配布物を開き、印字されたページ番号・式番号とクリック後の位置を照合する。"""
    try:
        import pymupdf
    except ImportError as error:
        raise RuntimeError("PDF の検査には PyMuPDF が必要です（検査済みの版は 1.26.6）") from error

    source = SOURCE.read_bytes().decode("utf-8")
    equations = {eqid(t): f"({t})" for t in TAG.findall(source)}
    figures = {Path(img).stem.split("_", 1)[0] for _, img in IMAGE.findall(source)}
    notes = set(re.findall(r'<a id="cite16-(\d+)">', source))
    entries = equations.keys() | figures
    required = set(ANCHOR.findall(source)) | entries | {"figures", "equations", "last"}
    expected_uris = set(SOURCE_LINK.findall(re.sub(r"<!--.*?-->", "", source, flags=re.S)))
    printed_uris = set()
    indexed = Counter()
    links = []
    total = 0
    with pymupdf.open(path) as pdf:
        if pdf.metadata["keywords"] != "md-sha256=" + sha256(source.encode()).hexdigest():
            raise ValueError("PDF に記録した原稿の SHA-256 が現在の Markdown と一致しません")
        names = pdf.resolve_names()
        if missing := required - names.keys():
            raise ValueError(f"PDF にない飛び先 {sorted(missing)}")
        for page in pdf:
            words = page.get_text("words")
            if any(w[4] == "??" for w in words):
                raise ValueError(f"{page.number + 1} ページに未解決の参照があります")
            joined = "".join(w[4] for w in words)
            if re.search(r"編集案|固定版48f8312|関連資料|\.md\b|\.py\b|test_|experiments/|figures/", joined):
                raise ValueError(f"{page.number + 1} ページに原稿管理用の表記があります")
            targets = {}
            for link in page.get_links():
                if "uri" in link:
                    printed_uris.add(link["uri"])
                    if "github.com/kazuma0606/quantum-study" in link["uri"]:
                        raise ValueError(f"{page.number + 1} ページに作業用のリンクがあります")
                    continue
                dest = link.get("nameddest")
                if (dest not in names or not 0 <= link.get("page", -1) < len(pdf)
                        or link["page"] != names[dest]["page"]):
                    raise ValueError(f"{page.number + 1} ページから {dest} へのリンクが不正です")
                targets[dest] = link["page"]
                total += 1
                if page.number < names["figures"]["page"] or dest not in entries:
                    continue
                indexed[dest] += 1
                parts = [w[4].replace("‑", "-") for w in words
                         if pymupdf.Point((w[0]+w[2])/2, (w[1]+w[3])/2) in link["from"]]
                if not parts or parts[-1] != str(link["page"] + 1):
                    raise ValueError(f"{dest} の索引の印字ページがリンク先と一致しません")
                if dest in equations and parts[0] != equations[dest]:
                    raise ValueError(f"式番号 {dest} と索引の表示が一致しません")
            if page.number and not {"toc", "figures", "equations"} <= targets.keys():
                raise ValueError(f"{page.number + 1} ページの案内リンクが不足しています")
            links.append(targets)
        # 一つのリンクが改行をまたぐと PDF では領域が複数になる。URL の集合で比べる。
        if expected_uris != printed_uris:
            raise ValueError("PDF の外部出典のリンクが原稿と一致しません")
        if indexed != Counter(entries):
            raise ValueError("図または式番号の索引に欠落・重複があります")
        for dest, label in equations.items():
            ref = names[dest]
            page = pdf[ref["page"]]
            top = page.rect.height - ref["to"][1]
            # 参照文中の同じ番号を拾わず、飛び先の下、本文右端にあるタグを読む。
            if not any(w[4].replace("‑", "-") == label and abs(w[2] - (page.rect.width - 17.5*72/25.4)) < 1
                       and top - 1 < w[1] < top + 130 for w in page.get_text("words")):
                raise ValueError(f"{label} のリンク先に印字された式番号が見つかりません")
        for dest in figures:
            ref = names[dest]
            page = pdf[ref["page"]]
            top = page.rect.height - ref["to"][1]
            if not any(abs(img["bbox"][1] - top) < 2 for img in page.get_image_info()):
                raise ValueError(f"{dest} のリンク先に図がありません")
        first, second = names["mp27"], names["mp28"]
        # 表紙を1ページと数えて、図1を偶数の左ページ、図2を右ページに置く。
        if (first["page"] % 2 != 1 or second["page"] != first["page"] + 1
                or abs(first["to"][1] - second["to"][1]) > 1
                or links[first["page"]].get("p16-1d-2") != second["page"]
                or links[second["page"]].get("p16-1d") != first["page"]):
            raise ValueError("積分の二図の見開きと往復リンクを確認してください")
        for number in notes:
            a, b = f"cite16-{number}", f"ref16-{number}"
            if b not in links[names[a]["page"]] or a not in links[names[b]["page"]]:
                raise ValueError(f"出典注 ＊{number} が往復できません")
        return (f"{len(pdf)}ページ、内部リンク{total}件、図{len(figures)}枚、"
                f"式番号{len(equations)}件、出典注{len(notes)}組、外部URL{len(printed_uris)}件を照合しました")


def main():
    parser = argparse.ArgumentParser(description="測定ノートの編集案を XeLaTeX で PDF にする")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--output", type=Path, help="出力する PDF のパス")
    action.add_argument("--check-pdf", type=Path, help="現在の原稿と照合する PDF のパス（PyMuPDF を使用）")
    args = parser.parse_args()
    try:
        report = check_pdf(args.check_pdf) if args.check_pdf else make_pdf(args.output)
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"{args.check_pdf or args.output}  {report}")


if __name__ == "__main__":
    main()
