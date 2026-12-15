# 射影演算子による測定確率の検算

> **作成** 2026-10-17　**更新** 2026-12-15
> 研究ノート「射影演算子による測定確率の計算」（measurement_projection_born_rule.md）の、式と数値を確かめるスクリプトとテスト。Qiskit での確認を含む。

ノート [measurement_projection_born_rule.md](../../研究ノート/08_量子コンピュータ/measurement_projection_born_rule.md) の本編（テンソル積の作用、ボルン則、$P(x^\ast)=\frac1N$、4候補の例）と、付録A〜C（完全な射影測定とPOVM、結果レジスタの測定とエンタングルメント、クロネッカー積の性質とQiskit の並び順）と、別ノート「[部分トレースと縮約密度行列](../../研究ノート/08_量子コンピュータ/partial_trace_reduced_density_matrix.md)」を、NumPy・SciPy・SymPy・Qiskit で確かめます。

```bash
uv run python experiments/measurement_projection/measurement_projection.py   # 値を表示する
uv run pytest experiments/measurement_projection -q                          # 検算
```

| ファイル | 内容 |
|---|---|
| `measurement_projection.py` | 状態 $\lvert\Psi\rangle$、射影演算子 $M_x=P_x\otimes I$、確率、測定後の状態、係数行列とシュミット係数、測定演算子（Kraus）、Qiskit の回路、部分トレースと干渉の確率 |
| `tests/test_measurement_projection.py` | ノートの各主張に対応する検算（一覧はノートの付録D） |

ノートの付録D に、ノートの箇所とテストの対応表があります。図は [研究ノート/08_量子コンピュータ/figures/make_measurement_projection_figures.py](../../研究ノート/08_量子コンピュータ/figures/make_measurement_projection_figures.py) で作り、各図の値は `assert` でノートの式と照合しています。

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

### 再開と復元

新しいスレッドではこの節と [AGENTS.md](../../AGENTS.md) を読み、`git status -sb`、`git worktree list`、`git log --oneline --all --graph -20`、`git ls-remote origin refs/heads/master` を確認する。参照先が bundle の場合は下の復元手順で GitHub の URL を設定する。リモートが進んでいても固定版を上書きしない。

節目では各作業ツリーの差分を確認し、対象の変更をコミットしてから、固定版のルートで次を実行する。未コミット・未追跡・無視ファイル、環境設定、外部の監査 DB は含まれない。端末外にも保存できるよう、毎回 bundle と検証値を利用者に渡す。

```bash
fixed=codex/measurement-recovery
draft=codex/measurement-proposal
out="../measurement-$(git rev-parse --short "$fixed")-$(git rev-parse --short "$draft").bundle"
git bundle create "$out" "refs/heads/$fixed" "refs/heads/$draft" refs/remotes/origin/master
git bundle verify "$out"
sha256sum "$out"
```

復元先は新規のディレクトリを使う。受け取ったファイルを `measurement.bundle` とした例。最初に SHA-256 を配布時の値と照合する。

```bash
sha256sum measurement.bundle
git bundle list-heads measurement.bundle
git clone -b codex/measurement-recovery measurement.bundle restored
cd restored
git worktree add -b codex/measurement-proposal ../proposal origin/codex/measurement-proposal
git fsck --full
f=研究ノート/08_量子コンピュータ/measurement_projection_born_rule.md
sha256sum "$f"
git diff codex/measurement-recovery codex/measurement-proposal -- "$f"
git remote set-url origin https://github.com/kazuma0606/quantum-study.git
git ls-remote origin refs/heads/master
```

両方の HEAD を `git bundle list-heads` と照合する。各ルートで `python 研究ノート/tools/build_toc.py --check "$f"` の「変更なし」を確かめ、上記の検算を行う。復元作業で push は不要。
