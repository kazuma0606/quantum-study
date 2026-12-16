# 概念の一覧 ―どのノートで導出済みか―

> **作成** 2026-10-20　**更新** 2026-12-16
> 研究ノートで使う概念が、どのノートのどの節で詳しく導出されているかの一覧。新しい概念を使うときの「初出か既出か」の判定に使う。

使い方は `docs/note_style.md` の §1 にあります。

- 使いたい概念が表にある → 導出し直さず、「○○ノートで導出済み」とリンクして使う。
- 表にない → このリポジトリで初めて出る概念として詳解し、**同じコミットで表に追加する**。
- 表の「場所」は、詳しい手順つきの導出がある節です。節が分かるものは節まで、まだ確認していないものはノート名だけを書きます（節を確認したら書き足す）。

パスは `研究ノート/` からの相対パスです。

## 量子コンピュータ（08_量子コンピュータ/）

| 概念 | 場所 |
|---|---|
| テンソル積（ベクトル、行列、$(A\otimes B)(u\otimes v)=Au\otimes Bv$） | `08_量子コンピュータ/measurement_projection_born_rule.md` Part III §2-c〜2-e |
| 3つ以上のテンソル積、テンソル積の分解の判定 | 同上 Part III §2-f、§2-g |
| 射影演算子 $P_x=\lvert x\rangle\langle x\rvert$ | 同上 Part II |
| ボルン則、入力レジスタだけを測る確率 | 同上 Part IV |
| テンソル積の性質（混合積、転置、ユニタリ性、トレース、固有値、行列式） | 同上 付録A-1 |
| 射影測定の完全性、条件付け、測定後の状態、再現性 | 同上 Part IX、付録A-2〜A-4 |
| 再測定と独立な再準備、一度以上正解する確率 | 同上 付録F |
| 二つの射影を順に測る同時確率、順序による差と初期状態の関係 | 同上 付録G |
| 記録の破棄、干渉と位相、測定確率からの密度行列の復元、部分トレース、振幅の台と積状態、逆像ごとのシュミット分解、入力の準備方向への射影と純度 | 同上 Part X〜XI |
| POVM から平方完成で測定演算子を作る手順、測定インストゥルメント、表示の再現性の必要十分条件、射影でない効果での再現性と内部記録、縮退と状態更新の非一意性、環境の測定、等長写像のユニタリ拡張 | 同上 Part XII〜XIV |
| コーシー列と連続関数の空間の非完備性 | 同上 Part XV §6 |
| リーマン和と値の範囲で分ける近似の比較、ディリクレ関数の積分 | 同上 Part XVI §1-b、§1-d、§6-b |
| 外測度、可測集合、可測関数、単関数の積分 | 同上 Part XVI §3〜6 |
| 非負関数の積分、単調収束定理、積分の線形性、零集合、リーマン和との一致 | 同上 Part XVI §7〜9 |
| L² の同値類と内積、コーシー・シュワルツの不等式、完備性、閉集合への距離と連続関数の稠密性、一様近似の限界、各点収束とノルム収束の反例 | 同上 Part XVI §10〜13 |
| パーセバルの等式、射影の強収束と作用素ノルム、基底測定、位置の区間測定と条件付き確率、区間を細分した記録の破棄、区間を一点に縮めたときの非収束 | 同上 Part XVI §14〜15 |
| ルジャンドル多項式、ロドリゲスの公式、直交性と規格化、グラム・シュミット法との一致、微分方程式 | 同上 Part XVI §16 |
| 測定演算子、クラウス演算子、トレースが確率になる理由、トレースの巡回性 | 同上 付録A-5-1 |
| エルミート行列のスペクトル定理（有限次元）、縮退した固有値の確率と基底の選び方、固有値と行列式 | 同上 付録A-5-1-1 |
| POVM、効果の半正定値な平方根の構成と一意性、測定演算子の選び方と再測定 | 同上 付録A-5-2 |
| 誤差のある測定、環境を使った見方 | 同上 付録A-5-3 |
| 部分空間、張る（span）、部分空間の正規直交基底と次元（選び方によらないこと）、グラム・シュミットの直交化、正規直交基底への延長、像、直交補空間とその次元 | 同上 付録A-5-3 (E5) |
| ベクトル空間（和とスカラー倍の8つの規則）、関数の和とスカラー倍（各点の値で定める）、連続関数の空間とその積分の内積（$f\neq0$ なら $\langle f,f\rangle>0$）、基底と座標（基底を変えると座標が変わる） | 同上 Part XV |
| 正規直交な組での展開 $s_N=\sum_{k\le N}\langle e_k,f\rangle e_k$（$f-s_N$ の直交性、$\langle f-s_N,f-s_N\rangle=\langle f,f\rangle-\sum\langle e_k,f\rangle^2$、$s_N$ が最も近いこと）、正規直交な組の完全性（直交化が終わらないこととの違い）、一様連続性と有界性（閉区間の連続関数、区間縮小法の原理は証明なし）、重み付き内積と第一種チェビシェフ多項式の直交性、二項定理、ワイエルシュトラスの近似定理（バーンスタイン多項式による証明）、絶対値のバーンスタイン近似の最大誤差 | 同上 Part XV |
| 係数行列、積状態の判定、特異値分解の構成、シュミット分解、結果側の縮約密度行列と転置、エンタングルメントエントロピー | 同上 付録B |
| 教科書と Qiskit の並び順 | 同上 付録C |
| 純粋状態の密度行列、期待値 $\operatorname{tr}(\rho A)$ | `08_量子コンピュータ/partial_trace_reduced_density_matrix.md` Part I §2 |
| 部分トレース、縮約密度行列 | 同上 Part II、Part III |
| 結果レジスタが入力を覚えると干渉が消える | 同上 Part V |
| 環境を使った見方（クラウス表現の導出） | 同上 Part VI |

## 基礎・ベクトル解析（01_）

| 概念 | 場所 |
|---|---|
| 関数、線形写像、微分、積分の統一的な見方 | `01_基礎・ベクトル解析/functions_linear_maps_derivatives_integrals.md` |
| 微分の定義の強さ、対象と構造（微分の地図） | `01_基礎・ベクトル解析/derivative_map.md` |
| 自動微分、余接ベクトル | `01_基礎・ベクトル解析/autodiff_and_coordinates.md` |
| grad、div、rot の恒等式 | `01_基礎・ベクトル解析/grad_div_rot_identities_full_derivation.md` |
| ラグランジュの未定乗数法 | `01_基礎・ベクトル解析/lagrange_multipliers.md` |
| $p$-ラプラシアン | `01_基礎・ベクトル解析/nonlinear_laplacian_p_laplacian.md` |
| べき級数、収束半径 | `01_基礎・ベクトル解析/power_series_radius_of_convergence.md` |

## 微分幾何・多様体（02_、03_）

| 概念 | 場所 |
|---|---|
| 計量テンソル、共変・反変 | `02_微分幾何/計量テンソルと共変反変_まとめ.md`、`02_微分幾何/球座標の計量テンソル計算例.md` |
| ヤコビ行列、ラプラス・ベルトラミ作用素 | `02_微分幾何/laplace_beltrami_from_jacobian_matrix.md` |
| リー微分 | `02_微分幾何/lie_derivative.md` |
| クリストッフェル記号、リーマン曲率 | `02_微分幾何/christoffel_riemann_intro.md` |
| リッチテンソル、アインシュタイン方程式 | `02_微分幾何/ricci_tensor_einstein_equations.md` |
| 接ベクトル、接続（抽象的な微分幾何） | `02_微分幾何/abstract_differential_geometry_bridge.md` |
| 多様体 | `03_多様体・微分形式・トポロジー/manifolds_introduction.md` |
| 微分形式、ホッジスター | `03_多様体・微分形式・トポロジー/differential_forms_hodge_star.md` |
| ポアンカレの補題、$d^2=0$ | `03_多様体・微分形式・トポロジー/poincare_lemma_d_squared_zero.md` |
| ストークスの定理、ド・ラームコホモロジー | `03_多様体・微分形式・トポロジー/integration_algebraic_structure_stokes.md` |
| トポロジー、ガウス・ボンネの定理 | `03_多様体・微分形式・トポロジー/topology_introduction.md` |
| 行列値の微分形式、ゲージ理論 | `03_多様体・微分形式・トポロジー/matrix_valued_forms_gauge_theory.md` |
| 複素多様体、ツイスター理論 | `03_多様体・微分形式・トポロジー/complex_manifolds_twistor_theory.md` |

## 群論・代数（04_）

| 概念 | 場所 |
|---|---|
| パウリ行列、交換関係、ブロッホ球 | `04_群論・代数/pauli_matrices_derivation_and_group.md` |
| 一般化パウリ行列、$SU(n)$ の生成子 | `04_群論・代数/generalized_pauli_and_sun_generators.md` |
| 行列の指数関数、交換子、BCH、トロッター分解 | `04_群論・代数/matrix_exponential_commutator_bch_trotter.md` |
| $\det(e^A)=e^{\operatorname{tr}A}$ | `04_群論・代数/det_exp_trace_proof.md` |
| ユニタリ行列の位相分離 | `04_群論・代数/unitary_matrix_full_decomposition.md`、`04_群論・代数/unitary_matrix_phase_separation_derivation.md` |
| 複素数の幾何 | `04_群論・代数/complex_numbers_geometry.md` |
| 四元数とパウリ行列 | `04_群論・代数/quaternions_pauli_matrices.md` |
| 古典群、例外型リー群 | `04_群論・代数/classical_and_exceptional_lie_groups.md` |

## 量子力学（05_）、確率・統計（06_）、数値計算（07_）

| 概念 | 場所 |
|---|---|
| ブラケット記法、経路積分への接続 | `05_量子力学/bra_ket_notation_path_integral.md` |
| 密度行列とブラケット記法 | `05_量子力学/density_matrix_bracket_notation.md` |
| ノイズのモデル化、T1・脱位相、量子チャネル | `05_量子力学/noise_modeling_through_mri.md` |
| トロッター実験の読み方、イジング模型 | `05_量子力学/trotter_experiment_translation.md` |
| 角運動量のラダー演算子 | `05_量子力学/angular_momentum_ladder_operators.md` |
| 水素原子（変数分離、ルジャンドル・ラゲール） | `05_量子力学/hydrogen_atom_legendre_laguerre.md`、`05_量子力学/hydrogen_textbook_notation.md` |
| 正規化フロー、確率密度の変数変換 | `06_確率・統計/normalizing_flows_introduction.md` |
| ヴァンデルモンド行列、スペクトル微分 | `07_数値計算/vandermonde_finite_difference_spectral.md` |

## 論文読解（09_）

| 概念 | 場所 |
|---|---|
| 離散立方体 $Q_n$、符号を変えた点 $x^S$、対蹠点、$(x^S)^T=x^{S\triangle T}$ | `09_論文読解/aaronson_ambainis/01_functions_on_discrete_cube.md` Part II §1〜§4 |
| $Q_n$ 上の平均と分散、平均の線形性、$x\mapsto x^S$ で平均が変わらないこと | 同上 Part II §6、§7 |
| 関数 $\chi_T$、$\chi_T\chi_U=\chi_{T\triangle U}$、関数の展開 $f=\sum_T\hat f(T)\chi_T$、次数が $d$ 以下の関数 | 同上 Part III |
| 影響力、平均絶対増分、$\mathbb E[(h-c)^2]=\mathrm{Var}(h)+(\mathbb Eh-c)^2$ | 同上 Part I §3、Part IV |
| $0$ と $1$ の列の上の多項式と、$Q_n$ 上の関数の対応 | 同上 Part V |
| クエリの演算子 $O_X$、クエリの回数、受理確率（クエリの模型） | `09_論文読解/aaronson_ambainis/02_acceptance_probability_polynomial.md` Part II |
| 複素係数の多項式の次数（一次結合、積）、振幅は次数 $t$ 以下の多項式 | 同上 Part III |
| 受理確率は次数 $2T$ 以下の実係数の多項式で、値は $0$ 以上 $1$ 以下、多重線形の多項式 | 同上 Part IV、Part V |
| 決定的な古典アルゴリズム（クエリの模型）、履歴と、履歴と合う入力の集合 $A_h$ | `09_論文読解/aaronson_ambainis/03_conjecture_to_classical_algorithm.md` Part II §1 |
| 変数の固定 $p\vert_{i\leftarrow b}$、総影響力 $\mathrm{Inf}[p]$ と、固定による変わり方、固定した座標によらない関数の平均 | 同上 Part II §2〜§4 |
| チェビシェフの不等式、マルコフの不等式（$\{0,1\}^N$ の上の確率） | 同上 Part II §5 |
| 次数の対応（$p$ の次数が $d$ 以下なら $f=2p-1$ も）、$\mathrm{Inf}_j(f)=\sum_{S\ni j}\hat f(S)^2$、$\mathbb E[f^2]=\sum_S\hat f(S)^2$、総影響力は次数以下 | 同上 Part III |

## 頻出する基本語（初めて使うときに1行で意味を述べれば足りる）

行列の積、転置、複素共役、共役転置、トレースの定義（対角成分の和）、行列式の定義、固有値・固有ベクトルの定義、ユニタリ行列・エルミート行列の定義、基底、正規直交、内積。

これらを使う証明の中で、**性質**（たとえばトレースの巡回性）が必要になったら、使う前に導出する（例：付録A-5-1）。
