# 射影演算子による測定確率の検算

> **作成** 2026-10-17　**更新** 2026-12-16
> 研究ノート「射影演算子による測定確率の計算」（measurement_projection_born_rule.md）の、式と数値を確かめるスクリプトとテスト。Qiskit での確認を含む。

ノート [measurement_projection_born_rule.md](../../研究ノート/08_量子コンピュータ/measurement_projection_born_rule.md) の本編（テンソル積の作用、ボルン則、$P(x^\ast)=\frac1N$、4候補の例）と、付録A〜C（完全な射影測定とPOVM、結果レジスタの測定とエンタングルメント、クロネッカー積の性質とQiskit の並び順）、編集案の付録F・G（繰り返し測定と再準備、順序を変えた逐次測定）と、別ノート「[部分トレースと縮約密度行列](../../研究ノート/08_量子コンピュータ/partial_trace_reduced_density_matrix.md)」を、NumPy・SciPy・SymPy・Qiskit で確かめます。

```bash
uv run python experiments/measurement_projection/measurement_projection.py   # 値を表示する
uv run pytest experiments/measurement_projection -q                          # 検算
```

| ファイル | 内容 |
|---|---|
| `measurement_projection.py` | 状態 $\lvert\Psi\rangle$、射影演算子 $M_x=P_x\otimes I$、確率、測定後の状態、係数行列とシュミット係数、測定演算子（Kraus）、Qiskit の回路、部分トレースと干渉の確率 |
| `tests/test_measurement_projection.py` | ノートの各主張に対応する検算（一覧はノートの付録D） |

編集案の付録D に、ノートの箇所とテストの対応表があります。固定版の「52件」は添付当時の件数です。図は [研究ノート/08_量子コンピュータ/figures/make_measurement_projection_figures.py](../../研究ノート/08_量子コンピュータ/figures/make_measurement_projection_figures.py) で作り、各図の値は `assert` でノートの式と照合しています。

`post_measurement_state` と `result_register_collapse` は、どちらも測定後の全体系の状態と確率を返します。射影が零ベクトルなら条件付き状態は未定義なので `ValueError`、零でない射影の二乗ノルムが計算上 0 になった場合は `FloatingPointError` を送出します。確率だけを求める関数も、真の零は 0 として返し、零でない射影の二乗が 0 に丸まったときは同じ例外で区別します。確率が最小の正の倍精度数まで丸められる場合は、二乗する前のノルムを使って規格化します。

## 引き継ぎ

### 原稿と確定範囲

- 2026-12-15 に照合した GitHub の `master` は `3e256332d96c43308bc7a731fe4d4daa1e471a1b`（10,503 行）。旧環境の `codex/measurement-structure` と `95d3c0a`、`7c8a8b6`、`b96ecab` はこの環境に存在せず、復元済みとみなさない。
- **固定版** は `codex/measurement-recovery`。2026-12-15 の再添付を `48f8312` で無変更で取り込んだ。12,575 行、SHA-256 は `c12702b15b122955b31bad775ca753ef48797476a1148bf63ab79a3255cb54a9`。同日の本人指定で全行を固定。日付・目次・式番号も含む。旧 master のコミット本文にある確定範囲は 1〜8349 行（A-70 直後）。手計算済みの正確な終点は未確認。全行の手計算が済んだとは解釈しない。
- **編集案** は `codex/measurement-proposal` の同名ファイル。別の作業ツリーに置き、固定版へマージしない。ノートや図を複製して追跡せず、差分を Git で管理する。旧スレッドで未保存の Part IX〜XVI は新規に検証する。
- 手計算の報告があれば、以下の表に日付・本人の確認範囲・版・始終の式または見出しを記す。行番号だけで別の版に転記しない。既存の `.claude/frozen/` と `.codex/audit-reports/` は Git 管理外で、この環境に記録はない。これらを再作成したり、欠落を解除とみなしたりしない。

### 検証記録と判断

| 版・対象 | 操作と根拠 | 結果・残件 |
|---|---|---|
| 固定版全体 | 本人指定、`48f8312` の Git blob と添付の SHA-256 を照合 | 一致。本人による手計算の範囲は未確認 |
| 旧実装の入力・結果の規格化 | 状態 00 で結果 1 を指定。旧 52 件が通っても両方 NaN | `2d0f054` で零・微小な正値・二乗のアンダーフローを区別。54 件合格 |
| 目次 | 付録 E を D の一部と誤認、XVI が未登録 | `caf4b4d` で修正。固定版を変更せず再生成結果との一致を確認 |
| 条件付き状態の再検証 | 振幅 2×10⁻¹⁶² では、丸めた確率から平方根を取ると規格化後のノルムが約 0.900 | `8b02059` で二乗前のノルムを保持。表現不能な確率と数学的な零を分離 |
| 編集案 Part I〜VIII | `74d82fd`。固定版 806 行の仮定の範囲、908 行の付録の先取り、1182・1199 行の入力と正解の混同を再検討 | (IV-5) を実対角行列から導出。正解は 11 のまま |
| Part IX〜XIV | `635a8a7`、`b90585e`。入力2ビット・結果1ビットの全16関数、位相、同一 POVM の二装置を照合 | 支持集合上で判定。表示後の反転で再測定の結果が変わる。局所統計と全体系を区別 |
| 編集案 Part IX〜XII | `e0e71ba`、検算 `9463367`。純粋状態の範囲、(X-5) で虚部の負号と対角和、(X-6) で同じ密度行列の異なる準備を確認 | 一般の2行2列の自己共役行列を SymPy で検算。(XII-1) の必要性を本文で導出 |
| 編集案 Part XII〜XIV | `230903b`、検算 `3dffff2`。同じ効果と再現性から (IX-3) まで従うかを再検証 | (XII-7) の必要十分条件を導出。縮退があるとき (XIV-6) の三手順で再現性は同じでも、もう一方を $+$ で読む確率は 1、0、1/2。記号行列と Qiskit の理想回路で照合 |
| Part XV〜XVI | `b4c32b4`、`f6c2e27`、`0ec25c7`、`8adb84d`。有限次元の拡張と独立な固定版 7101〜10710 行を移動 | 別行数式 383 件を式番号・再掲注記などを除いて照合。単関数から単調収束、内積、完備性、稠密性、複素パーセバルの順に導出 |
| Part XVI §11〜13 | `fd4db8b`、`a80c6ef`、検算 `997fdf8`。完備性の循環と近似の値域を再点検 | 原点で発散する例の二乗誤差は (XVI-13c)。実数値だけでは定数関数 i を近似できない。段差の二乗誤差は (XVI-16c) と (XV-28) で一致 |
| Part XVI §16 | `aeaba76`、検算 `cfc5c05`。高次での一致を引用に留めていた箇所を再検証 | (XVI-22)〜(XVI-30) で全次数を導出。SymPy で次数0〜8を比較。Mathlib の変数の向きも照合 |
| 付録B末尾（固定版12235行） | `0863747`、検算 `e3ab4b4` と `b687e3c`。候補外だけで値が違う関数で反例を構成 | (XI-5)〜(XI-11) で逆像とシュミット係数を結ぶ。全4入力と3候補では積状態の判定も異なる |
| エントロピー | `12dc5eb`。旧実装は正の確率 2⁻⁵⁰ を除外し、二値分布で約 1.28×10⁻¹⁵ bit | 零だけを除き約 4.57×10⁻¹⁴ bit。50桁で評価した式と倍精度の範囲で照合。規格化済みの非負の確率を入力とする |
| 付録A-5-1-1 | `bdfa9f3`、検算 `cb9b589`。向きが変わらないという説明では負・零の固有値を扱えない | (A-8a)〜(A-8e) で上限の達成、固有基底の構成、縮退した測定値の確率を導出。期待値の途中にあった行列式の計算を直後に移動 |
| 付録B-3、付録E | `a3a64ef`、検算 `cb9b589`。複素係数の場合、結果側の縮約密度行列は列のグラム行列の転置 | (B-3a)〜(B-4c) で特異値分解を構成。横長・縦長・零特異値を検算。転置を取り違えると確率が 1 から 0 に変わる例を提示 |
| Part XV §4 | `8a32e92`、検算 `a5cd6a1`。二項定理の係数を数え、格子点に限られていた図 mp24 の誤差評価を検証 | (XV-19a)〜(XV-19d) で絶対値の近似の最大誤差を区間全体で導出。偶数と次の奇数で等しい。次数の上限 2〜129 について原点の値を有理数で比較 |
| Part XV §3 | `2792266`、検算 `523e2e8`。端点で発散する重みを広義積分として定義し、連続な重みと区別 | (XV-8a)〜(XV-8d) で変数変換と直交性を導出。二次関数に最も近い定数は重みなしで 1/3、第一種チェビシェフの重みで 1/2 |
| Part XVI §15-d、15-e | `04b8681`、検算 `50a4486`。同じ区間を二分して測り記録を捨てた場合を比較 | (XVI-21a)〜(XVI-21f)。区間に入る確率は 1/2。次の射影は 1 と 265/512。区間の中の2方向に限った回路と積分で照合。幅を縮める例で規格化した隣接状態の距離は 1 |
| Part XII §1-a、付録A-5-2-2 | `4cc9cfb`、検算 `9d76b78` と `212fcf9`。本文から付録のスペクトル定理を先取りしない | (XII-2a)〜(XII-2d) の平方完成では零の対角成分を別扱い。(A-44a)、(A-44b) では半正定値な平方根だけが一意。再測定の確率の違いを検算 |
| Part XII §6 | `523663d`、検算 `212fcf9`。表示の再現性から射影性が従う範囲を区別 | (XII-12)〜(XII-18)。3次元の2結果で、内部記録を許せば非射影でも表示は再現可能。各表示の行列が一つなら有限次元で射影性が必要。本文中で証明 |
| Part XVI §1〜6、§9〜12 | `779e8e8`。本人の指摘を受け、長い項目の列挙を符号関数の例と、問いから各節をたどる表に変更。§2-a で上限と下限の使い分けを説明 | §1-a の二つの目標を §11-b と §12-c に接続。(XVI-0) の二乗誤差に合わせて (XVI-16a) の許容値を平方根にした。Part XVI の内部リンク167件の表示番号を照合し、既存の別行数式を保持 |
| 編集案 Part XVI §1-b、§1-d、§6-b | 図 `6676880`、本文 `6c228d3`。同じ放物線と目盛で区間ごとの和と、値の帯ごとに長さを集める和を比較。作図時は有理数で検算し、別途 SymPy で四つの逆像の端点・長さ・被覆を照合 | 強調した二つの長方形は合計 1/8。近似値はどちらも 7/16、積分値は 2/3。標本点を変えた場合と、ディリクレ関数で両者の可積分性が異なる理由を本文で確認 |
| 編集案 Part XVI の出典 | `62f449f`。各主張から節末の注に移動し、番号から元の文へ戻る。旧稿の出典コメントは保持。Lebl、Mathlib などの定義・定理と、本文で用いる仮定や区間の違いを明記 | Markdown を HTML に変換し、31 組の往復リンクと図2枚を確認。旧稿の Wikipedia 参照は接続制限で再照合できず、該当する9件の注で「原注」と明記。本文の採否と本人の手計算は未確認 |
| 復元後の照合 | `87aea9c`。既存の目次処理を呼び、両版の内容を読み取り専用で比較 | 一時コピーのハッシュ違い・目次のずれ・再掲先・式中の下限・重複・未定義参照・図・出典・テスト名・Part の順序の異常を検出 |
| 作業メモの鮮度 | `2d6b364`。中断時に本文コミットだけが先行し得る | `--checkpoint` で古い `8a32e92` と実際の `523663d` の不一致を検出。通常の査読中にはメモを更新する前でも本文の検査ができる |
| 再掲箇所（固定版の行） | 8880→7572、8888→7608、8894→7692、8944→7736 | 順に (XV-4)、(XV-5)、(XV-6)、(XV-7) の両端。`c1098de` までに周辺の定義も特定 |
| 付録と検査 | `ba45927`、`482be93`。長い付録Aを小目次から参照可能にした | 旧アンカー・図参照24件・出典コメント23件を保持。編集案の目次再生成差分と lint の指摘はいずれも零 |
| 編集案の構成と7図 | 本人が承認した構成案。図 `6db2c37`、原稿 `0abe2a5`。Part VIII と XIV を区切り、XV〜XVI を発展編にした。手書き参照を保つため III §2-e→§3、XV §5→XVI §14→XV §6 はリンクで案内 | 直前の編集案 `62f449f` から別行数式1,654件、式番号269件、図26件を保持。mp29〜mp35 は各値を検算し表示も確認。付録A-5の表に本編に戻る式を追加 |
| 付録F・G | 検算 `37355cc`、本文 `0abe2a5`。同じ系の再測定と独立な再準備、入力の二つの射影の順序を比較。目次と参照切れの検査を F・G にも適用 | 1〜4候補、1〜3回の全履歴、(G-3) と (G-4) は SymPy と Qiskit の理想回路で確認。計算基底の情報を記録して捨てると差が消える例も検算。実機は使用せず |
| 編集案の PDF | §1-d の放物線を同じ位置に置き、目次・図・式番号を相互参照する。組版 `fba3792`、配布物の検査 `8613333`。短い比較表を途中で分けず、付録Dでは列見出しを再掲 | 全337ページ、図33枚、表45件、別行数式1,726件（折り返し13件）、式番号279件、出典注31組。PDF の内部リンク3,708件と印字した索引を照合。原稿の識別値の変更、式番号索引や注へのリンクの欠落を一時コピーで検出 |

### 現在地と次回の確認事項

2026-12-16 の編集案の原稿最終変更は `0abe2a5`。15,615 行、SHA-256 は `ed17f471adbf238a631d5686d82c15dfae0cac1712ebf297e6e17cce7cd8969f`。`git log -1 --format=%h -- 研究ノート/08_量子コンピュータ/measurement_projection_born_rule.md` で、メモや検算を含むブランチ先端と区別する。本文は査読用。固定版への採用は未決定。両ブランチでこのメモと検算を共有し、原稿・図の式参照・概念表の変更は編集案だけに置く。手計算済みと明示された範囲の変更は本人の指示があるまで行わない。

- Markdown を編集元とし、本人指定の教科書形式で本文・付録・索引を含む PDF を作成した。下の「PDF の作成と確認」を参照。構成案7ページは旧提案。Part V・VI の導出は同じ25ページ、積分の比較は104〜105ページ、付録F・G は328〜332ページ。追加の手計算候補は (F-1)〜(F-3)、(G-2)〜(G-4)。
- 計算環境は Python 3.12.14。`uv.lock` の主要版（NumPy 2.5.3、SymPy 1.14.0、SciPy 1.18.1、Qiskit 2.5.2、pytest 9.1.1、Matplotlib 3.11.2）を分離環境に入れた。`python -m pytest experiments/measurement_projection 研究ノート/tools/test_build_toc.py -q -W error` で測定77件・目次と復元時の照合7件に合格。状態ベクトルと行列による検算で、ショット・ノイズ・実機は使っていない。既存の図26件は一時出力先で生成し数値検査を実行。mp24 の表示を確認。編集案だけの追加図 mp27〜mp35 は `python 研究ノート/08_量子コンピュータ/figures/make_measurement_projection_figures.py mp27 mp28 mp29 mp30 mp31 mp32 mp33 mp34 mp35` で再生成できる。9枚の表示を確認し、一時出力と保存した PNG のバイト列が一致。
- 定理文の照合先は編集案 Part XVI の各節末の出典注に記載。Mathlib は `lean4/lake-manifest.json` と同じ版。Lean の形式証明は未実行。SymPy の有限例や表示検査では無限次元の証明の妥当性は判定できない。既存の全出典の再照合と全式の本人による手計算確認は未完了。
- 本人の手計算候補は (IX-3) と (XII-5)〜(XII-11) の比較、(XI-9) と (XI-11)、(XVI-13c) と (XVI-16c)。追加の手計算候補は (A-8b)、(B-4a)〜(B-4c)、(XV-19c)。今回の反例は (XII-15)〜(XII-18) と (XVI-21d)〜(XVI-21f) から再確認できる。再現性の論文については接続先の HTTP 403 で本文を照合できず、出典扱いしていない。IBM Quantum の教材で照合したのは射影の規格化、平方根の構成、ユニタリによる確率の不変性。付録Aの詳解をどこまで残すかは、本文との重複だけで削らず、確認済みの式と照合して決める。
- 共通の変更は固定版側から編集案側に反映する。固定版への逆向きのマージは禁止。
- 初回の GitHub 保存時点は固定版 `ebcce66`、編集案 `09f23b2`。2026-12-15 の再保存で確認した GitHub の先端は固定版 `3043ed6`、編集案 `9c01ed9`。2026-12-16 に `git ls-remote` で確認した GitHub の先端は固定版 `9cd1783`、編集案 `f29f846`。同日の追加保存の対象は、固定版 `d026d4d`、編集案 `46ccced` までの履歴と、この保存範囲を記したメモの更新。Part XVI の図・本文・出典は編集案のみに含める。`master` は対象外。以後の push には改めて本人の明示的な許可が必要。
- 2026-12-16 の作業再開時に確認した GitHub の先端は固定版 `6c70a5f`、編集案 `3e701af`。以後の構成変更、図、検算、PDF 組版はローカルに保存。バックアップからの再開時に未プッシュ分を確認する。
- 再開時は GitHub と bundle の両ブランチの先端を照合する。`git merge-base --is-ancestor 旧候補 新候補` が成功すれば新候補は旧候補を含む。履歴が分岐している場合は両方を残して差分を確認する。

### PDF の作成と確認

編集案のルートで実行する。固定版では実行しない。PDF 本体を Git に重複保存せず、組版用テンプレート `研究ノート/tools/measurement_book.tex` と変換処理を編集案に置く。本文・図・目次・式番号の訂正は Markdown と作図元に反映する。PDF から原稿へ書き戻さない。

```bash
python 研究ノート/tools/build_measurement_pdf.py --output ../measurement_projection_born_rule.pdf
python 研究ノート/tools/build_measurement_pdf.py --check-pdf ../measurement_projection_born_rule.pdf
python -m pytest experiments/measurement_projection 研究ノート/tools/test_build_toc.py 研究ノート/tools/test_build_measurement_pdf.py -q -W error
```

- 作成には Python の標準ライブラリ、XeLaTeX、xdvipdfmx、Noto Sans CJK JP、Noto Serif CJK JP、Nimbus Sans、DejaVu Sans Mono を使う。TeX Live 2025/dev（Debian）で確認。原稿の更新日を PDF の作成日時の既定値とし、文書情報のキーワードに Markdown の SHA-256 を入れる。目次や式の変換に差がある場合、欠字・はみ出し・未解決参照がある場合は既存の PDF を置き換えない。
- `--check-pdf` のみ PyMuPDF を使う（1.26.6 で確認）。原稿との対応、式番号と図の索引のページ、二つの積分図と出典注の往復、各ページの案内を検査する。組版用テスト6件は TeX なしでも実行できる。上記の合計90件が合格。数式の導出や外部出典の内容の正しさは別に調べる。
- フォントや TeX の版により改ページが変わり得る。再生成後は比較表、Part XVI §1-d の見開き、付録Dの列幅、式番号索引を紙面でも見る。関連ノート・作図元への相対リンクは PDF では GitHub の編集案ブランチを指す。未プッシュの内容の確認には配布した原稿と Git bundle を使う。

### 新しいスレッドでの再開

まず [AGENTS.md](../../AGENTS.md)、この節、[執筆規約](../../docs/note_style.md) を読む。`git status -sb`、`git worktree list`、`git log --oneline --all --graph -20`、`git ls-remote origin refs/heads/master 'refs/heads/codex/measurement-*'` を確認する。GitHub に両ブランチがあれば、取得後、未使用のディレクトリにそれぞれの作業ツリーを作れる。既存の変更は残し、同名ブランチがあれば先端を比較する。`master` だけに戻って作業を始めない。

```bash
git fetch origin refs/heads/codex/measurement-recovery:refs/remotes/origin/codex/measurement-recovery refs/heads/codex/measurement-proposal:refs/remotes/origin/codex/measurement-proposal
git worktree add -b codex/measurement-recovery ../fixed origin/codex/measurement-recovery
git worktree add -b codex/measurement-proposal ../proposal origin/codex/measurement-proposal
```

### バックアップの作成

両方の差分を確認し、依頼された変更をコミットしてから固定版のルートで実行する。全履歴版は単独復元用。小型版は添付の容量制限に備えた差分で、指定の基点を含む Git 履歴が必要。どちらにも作業メモが入る。未コミット・未追跡・無視ファイルや環境設定は含まれない。出力はリポジトリ外に置き、検証後に利用者に渡す。

```bash
set -e
fixed=refs/heads/codex/measurement-recovery
draft=refs/heads/codex/measurement-proposal
base=3e256332d96c43308bc7a731fe4d4daa1e471a1b
out="../measurement-$(git rev-parse --short "$fixed")-$(git rev-parse --short "$draft")"
git merge-base --is-ancestor "$base" "$fixed"
git merge-base --is-ancestor "$base" "$draft"
git bundle create "$out.bundle" "$fixed" "$draft" refs/remotes/origin/master
git bundle create "$out-delta.bundle" "$fixed" "$draft" "^$base"
git bundle verify "$out.bundle"
git bundle verify "$out-delta.bundle"
(
  cd "$(dirname "$out")"
  name=$(basename "$out")
  sha256sum "$name.bundle" "$name-delta.bundle" > "$name-SHA256SUMS"
  sha256sum -c "$name-SHA256SUMS"
)
```

### バックアップからの復元

新規ディレクトリに bundle と対応する `-SHA256SUMS` を置く。配布名のまま `sha256sum -c --ignore-missing 測定用ファイル名-SHA256SUMS`（GNU 版。実際の名前に置き換える）で手元の bundle が `OK` と表示されることを確かめ、`git bundle list-heads ファイル名.bundle` で両先端を記録する。以下は完全版を `measurement.bundle`、差分版を `measurement-delta.bundle` とした例。いずれか一方を使う。

**完全版**。GitHub への接続は不要。バックアップのリモート名は `snapshot` にし、GitHub のブランチとは区別する。

```bash
git clone --origin snapshot -b codex/measurement-recovery measurement.bundle restored
cd restored
git fetch snapshot refs/remotes/origin/master:refs/remotes/origin/master
git worktree add --no-track -b codex/measurement-proposal ../proposal snapshot/codex/measurement-proposal
```

**差分版**。作業ディレクトリ直下の `quantum-study` が基点の履歴を持つ場合に使う。手元のチェックアウトには書き込まない。

```bash
git init restored
cd restored
git fetch ../quantum-study 3e256332d96c43308bc7a731fe4d4daa1e471a1b:refs/remotes/origin/master
git bundle verify ../measurement-delta.bundle
git fetch ../measurement-delta.bundle 'refs/heads/codex/measurement-*:refs/heads/codex/measurement-*'
git switch codex/measurement-recovery
git worktree add ../proposal codex/measurement-proposal
```

**共通の確認**。`restored` で実行する。両先端を配布物の `git bundle list-heads` と比較し、固定版のハッシュを上記の値と照合する。次回の作業前に GitHub の最新の先端も確認する。

```bash
git fsck --full
git worktree list --porcelain
git remote add origin https://github.com/kazuma0606/quantum-study.git
f=研究ノート/08_量子コンピュータ/measurement_projection_born_rule.md
sha256sum "$f" "../proposal/$f"
cmp experiments/measurement_projection/README.md ../proposal/experiments/measurement_projection/README.md
python 研究ノート/tools/check_measurement_manuscripts.py --checkpoint . ../proposal
```

[原稿の照合](../../研究ノート/tools/check_measurement_manuscripts.py) は Python 標準ライブラリで動く。引数は固定版・編集案の順に作業ツリーのルートを渡す。固定版の SHA-256、両版の目次の再生成結果、旧アンカー・図・出典の保持、移動式の内容と出現回数、4組の再掲先、式番号の重複・参照先、付録Dのテスト名を照合する。保存・復元時の `--checkpoint` は Git と両方の作業メモも使い、上の「編集案の原稿最終変更は」で始まる記録のコミット・行数・SHA-256 と照合する。査読中はオプションを外せる。差があれば `git log -1 --format=%H -- "$f"`、`wc -l "$f"`、`sha256sum "$f"` を編集案側で確かめる。古いメモに合わせて本文を戻さない。数式の正しさは別途確認する。両作業ツリーで上の検算も再実行する。ハッシュ不一致や未コミット変更があれば、別の復元先で差分を調べる。復元に push は不要。
