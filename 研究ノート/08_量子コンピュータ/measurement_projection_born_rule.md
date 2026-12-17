# 射影演算子による測定確率の計算 ―$P(x^\ast)=\big\|(|x^\ast\rangle\langle x^\ast|\otimes I)|\Psi\rangle\big\|^2=\tfrac1N$の導出―

> **作成** 2026-10-17　**更新** 2026-12-17
> 入力と結果の二つのレジスタを使い、指定した入力を読み出す確率を射影演算子で計算します。

関数の値をすべての候補について一度に書き込めたとき、正解を読み出す確率も上がるでしょうか。最初に、入力を計算基底で測る場合を調べます。

| 読む範囲 | 問い | どこまで確かめるか |
|---|---|---|
| [Part I〜VIII](#p1) | 正解は読みやすくなるか | 均等な入力での導出、一般の入力、[4候補の計算](#p8) |
| [Part IX〜XI](#p9) | 結果を知るときと、記録を使わないときで何が変わるか | 条件付き確率と、[入力だけを別の方向で測る例](#p11-5) |
| [Part XII〜XIV](#p12) | 最初の確率が同じなら、測定後の状態も同じか | 同じ POVM の二つの装置と、[環境を含めた回路](#p14) |
| [発展編　Part XV〜XVI](#p15) | 結果が無限個でも、確率を足すと 1 になるか | 直交展開、ルベーグ積分、[基底と位置の測定](#p16-15c) |

表題の計算は Part VIII までで完結します。測定後の状態に進む場合は、Part XIV までで有限次元の議論が一段落します。

**付録の使い方**

| 確かめたいこと | 読む場所 | 本編に戻るとき |
|---|---|---|
| 積の作用、確率の和、再測定 | [付録Aの読み方](#A-guide)・[A-1〜A-4](#A-1) | [Part III §2-e](#p3-2e)、[Part IX §2](#p9-2) |
| 測定演算子、効果、環境の記録 | [付録A-5 の対応表](#A-5) | [Part XII](#p12)〜[XIV](#p14) |
| 同じ結果を与える入力と相関 | [付録B](#appB) | [Part XI §4](#p11-4) |
| Qiskit でのビットの順序 | [付録C](#appC) | [Part VIII §2](#p8-2) |
| 式と数値の検算 | [付録D](#appD) | 表中の Part と式番号 |
| 列の内積と直交化の関係 | [付録E](#appE) | [Part XIV §1](#p14-1)、[Part XV §1](#p15-1) |
| 同じ系を測り直すときと独立に準備し直すとき | [付録F](#appF) | [Part VI](#p6)、[Part IX §2](#p9-2) |
| 二つの測定の順序を入れ替えるとき | [付録G](#appG) | [Part IX §3](#p9-3)、[Part XI §5](#p11-5) |

**関連資料**　[密度行列と完全性関係](../05_量子力学/density_matrix_bracket_notation.md)　[ブラケット記法とボルン則](../05_量子力学/bra_ket_notation_path_integral.md)

**関連資料**　[パウリ行列とブロッホ球](../04_群論・代数/pauli_matrices_derivation_and_group.md)　[行列指数関数とトロッター分解](../04_群論・代数/matrix_exponential_commutator_bch_trotter.md)　[緩和と量子チャネル](../05_量子力学/noise_modeling_through_mri.md)

<a id="toc"></a>

## 目次

<!-- toc:start -->

- [Part I：何を計算するのか](#p1)
- [Part II：正解の成分だけを取り出す演算子|x^\*⟩⟨ x^\*|](#p2)
- [Part III：なぜ⊗ Iが必要なのか](#p3)
  - [1. 全体の状態空間と、入力だけに作用する演算子](#p3-1)
  - [2. テンソル積の演算子は、それぞれのレジスタに別々に作用する](#p3-2)
  - [3. M\_x^\*を各項に作用させる](#p3-3)
  - [4. 線形性：和の各項に別々に作用させてよい](#p3-4)
- [Part IV：確率は、取り出した成分のノルムの2乗（ボルン則）](#p4)
  - [1. 一般の状態の展開](#p4-1)
  - [2. 仮定：ボルン則](#p4-2)
  - [3. 入力レジスタだけを測定する場合](#p4-3)
  - [4. 成分を取り出す](#p4-4)
  - [5. テンソル積の内積](#p4-5)
  - [6. ノルムの2乗を計算する](#p4-6)
  - [7. 結論](#p4-7)
- [Part V：|Psi⟩に当てはめる](#p5)
- [Part VI：ノルムの2乗を取る](#p6)
- [Part VII：一般の入力の場合](#p7)
- [Part VIII：数値例：4候補・正解1個](#p8)
  - [1. 設定](#p8-1)
  - [2. 列ベクトルで書く](#p8-2)
  - [3. 射影演算子を行列で書く](#p8-3)
  - [4. 状態に作用させる（Part Vの確認）](#p8-4)
  - [5. ノルムの2乗（Part VIの確認）](#p8-5)
  - [6. ほかの候補](#p8-6)
- [Part IX：射影測定と条件付き確率](#p9)
  - [1. 候補を足す場合と基底全体を足す場合](#p9-1)
  - [2. 状態更新について何を仮定したか](#p9-2)
  - [3. 二つのレジスタを順に測る](#p9-3)
- [Part X：測定記録を捨てたときの密度行列](#p10)
  - [1. 確率を平均する](#p10-1)
  - [2. 未測定と、測って記録を捨てた状態](#p10-2)
  - [3. 干渉が見える基底](#p10-3)
  - [4. 測定確率からどこまで行列を決められるか](#p10-4)
- [Part XI：積状態、エンタングルメント、部分トレース](#p11)
  - [1. 片方だけの測定を再現する行列](#p11-1)
  - [2. 積状態になるための必要十分条件](#p11-2)
  - [3. 結果を読んでから忘れる場合](#p11-3)
  - [4. 同じ結果を与える入力をまとめる](#p11-4)
  - [5. 入力を準備した方向で測り直す](#p11-5)
- [Part XII：POVM で決まる確率と、装置ごとに異なる状態更新](#p12)
  - [1. 結果を出す行列と効果](#p12-1)
  - [2. 状態更新に残る情報](#p12-2)
  - [3. 同じ POVM を持つ二つの装置](#p12-3)
  - [4. 再現性を要求すると、状態はどこまで決まるか](#p12-4)
  - [5. 同じ結果を再現する三つの装置](#p12-5)
  - [6. 射影でない効果でも、同じ結果を再現できるか](#p12-6)
- [Part XIII：環境を測る場合と記録を捨てる場合](#p13)
  - [1. 環境の記録を成分として取り出す](#p13-1)
  - [2. 残す記録で和の範囲が変わる](#p13-2)
- [Part XIV：測定演算子をユニタリな回路に拡張する](#p14)
  - [1. 入力の内積が保たれる部分](#p14-1)
  - [2. 二つの正規直交系を延長する](#p14-2)
  - [3. 1量子ビットの環境で確かめる](#p14-3)
  - [4. 二つの記録用量子ビットで再現性の例を確かめる](#p14-4)
- [Part XV：発展編　正規直交系の完全性と空間の完備性](#p15)
  - [1. 連続関数の内積と直交化](#p15-1)
  - [2. 単項式を直交化する](#p15-2)
  - [3. 直交射影が誤差を最小にする理由](#p15-3)
  - [4. ワイエルシュトラスの近似定理](#p15-4)
  - [5. 多項式から作った組の完全性](#p15-5)
  - [6. 連続関数の空間から抜け出すコーシー列](#p15-6)
- [Part XVI：ルベーグ積分から量子測定へ](#p16)
  - [1. 積分を広げる理由](#p16-1)
  - [2. 上限と下限、可算性](#p16-2)
  - [3. 外測度と区間の長さ](#p16-3)
  - [4. 可測集合とルベーグ測度](#p16-4)
  - [5. 可測関数](#p16-5)
  - [6. 単関数とその積分](#p16-6)
  - [7. 非負関数の積分と単調収束定理](#p16-7)
  - [8. 単関数近似と積分の線形性](#p16-8)
  - [9. 長さ零の集合と連続関数の積分](#p16-9)
  - [10. L² の定義と内積](#p16-10)
  - [11. L² の完備性](#p16-11)
  - [12. 連続関数による近似](#p16-12)
  - [13. 各点収束とノルム収束の二つの反例](#p16-13)
  - [14. 実数値の連続関数でのパーセバルの等式](#p16-14)
  - [15. 複素 L² での直交展開と量子測定](#p16-15)
  - [16. ルジャンドル多項式との対応](#p16-16)
- [まとめ](#summary)
- [付録A：完全な射影測定、測定後の状態、POVM](#appA)
  - [A-1. 準備：テンソル積の性質](#A-1)
  - [A-2. 完全性：確率の和が1になる](#A-2)
  - [A-3. 測定後の状態（射影仮説）](#A-3)
  - [A-4. 同じ測定をもう一度すると](#A-4)
  - [A-5. 一般の測定と POVM](#A-5)
- [付録B：結果レジスタを測る、係数行列とエンタングルメント](#appB)
  - [B-1. 係数行列](#B-1)
  - [B-2. 結果レジスタを測る](#B-2)
  - [B-3. 積状態の判定：係数行列の階数](#B-3)
- [付録C：Qiskit の並び順](#appC)
  - [C-1. Qiskit の並び順](#C-1)
- [付録D：検算の一覧](#appD)
- [付録E：グラム行列で見直す](#appE)
  - [E-1. 定義と性質](#E-1)
  - [E-2. 本書に現れるグラム行列](#E-2)
  - [E-3. まとめ](#E-3)
- [付録F：2回のうち一度でも正解する確率](#appF)
  - [F-1. 同じ系を測り直す](#F-1)
  - [F-2. 毎回、独立に準備し直す](#F-2)
  - [F-3. 候補が N 個で、測定が r 回のとき](#F-3)
- [付録G：入力だけを二通りに測ると順序は効くか](#appG)
  - [G-1. 二つの「はい」をどう計算するか](#G-1)
  - [G-2. 4候補で順序を入れ替える](#G-2)
  - [G-3. 非可換ならどの状態でも差が出るか](#G-3)

<!-- toc:end -->

---

## 記法と約束

本書では、**記号の宣言**（この節）、**演算の定義**（初めて使う箇所で定義）、**性質の証明**（必要な箇所で証明）を区別します。この節で宣言した記号は、以降は説明なしで使います。

### 共通の記法

| 記法 | 意味 |
|---|---|
| $\mathbb N,\ \mathbb R,\ \mathbb C$ | 自然数、実数、複素数の集合 |
| $\mathcal H$ | 有限次元の複素ヒルベルト空間（内積を持つ複素ベクトル空間） |
| $\dim\mathcal H=m$ | $\mathcal H$の次元が$m$ |
| $\lvert\psi\rangle\in\mathcal H$ | $\mathcal H$に属するケット |
| $\langle\psi\rvert$ | $\lvert\psi\rangle$に対応するブラ（成分を複素共役にして横に並べたもの） |
| $\langle\phi\vert\psi\rangle$ | 内積。成分で$\sum_k\phi_k^\ast\psi_k$ |
| $\lVert\psi\rVert$ | ノルム（長さ）。$\lVert\psi\rVert^2:=\langle\psi\vert\psi\rangle$ |
| $\mathcal L(\mathcal H)$ | $\mathcal H$上の線形演算子（$\mathcal H\to\mathcal H$の線形写像）全体 |
| $z^\ast$、$A^\ast$ | 複素数$z$の複素共役。ベクトル・行列では、成分ごとに複素共役を取ったもの（複素共役はすべてこの記法で書く。$x^\ast$（正解）とは別の意味） |
| $P(x)$、$P_x$ | $P(x)$ は入力が $x$ になる**確率**（数）、$P_x=\lvert x\rangle\langle x\rvert$ は**射影演算子**（行列）。同じ文字だが、別のもの |
| $A^\dagger$ | $A$の随伴演算子（行列では、転置して複素共役を取ったもの） |
| $I_{\mathcal H}$、$I_m$ | $\mathcal H$上の恒等演算子、$m\times m$の単位行列 |
| $\otimes$ | テンソル積（Part III §2で定義） |
| $\cong$ | 同型（基底を対応させることで同一視できる） |
| $\delta_{ij}$ | クロネッカーのデルタ（$i=j$なら$1$、それ以外は$0$） |

**基底を固定した表示**：有限次元のヒルベルト空間$\mathcal H$で正規直交基底（量子計算では計算基底）を1つ固定すると、ベクトルは成分を並べた列ベクトルで、演算子は行列で表せます。本書では、この意味で$\mathcal H=\mathbb C^m$、$\mathcal L(\mathcal H)=\mathbb C^{m\times m}$（$m\times m$の複素行列全体）と書きます。有限次元なので、すべての線形演算子は行列で表せます（無限次元の空間では、$\mathcal L(\mathcal H)$を有界な線形演算子に限る、などの条件が文献によって付きます）。

**書体の使い分け**：$\mathbb C$のような黒板太字は数の集合、$\mathcal H$のような筆記体は空間、$|\psi\rangle$のようなケットはベクトル、$A$のような斜体の大文字は演算子（行列）、$\mathrm{CNOT}$のような立体の文字は名前の付いたゲートや群（例：$\mathrm{SU}(2)$）、$\mathfrak{su}(2)$のようなフラクトゥール体はリー代数を表します。

### 量子計算の約束

$q$量子ビットのレジスタの状態空間は

$$
\mathcal H_q:=(\mathbb C^2)^{\otimes q}\cong\mathbb C^{2^q}
$$

です。まず、規格化された状態ベクトル $|\psi\rangle\in\mathcal H_q$、$\langle\psi|\psi\rangle=1$ で表せる**純粋状態**を考えます。計算基底$|j\rangle$（$j=0,\dots,2^q-1$）は、$j$を2進数で書いたビット列の順に並べます（例：2量子ビットでは$|00\rangle,|01\rangle,|10\rangle,|11\rangle$）。$|ab\rangle$は$|a\rangle\otimes|b\rangle$の略記で、$|u\rangle|v\rangle$も$|u\rangle\otimes|v\rangle$の略記です。量子ビットの個数$q$と状態空間の次元$2^q$は別のものです（Part III §2-f-5）。

### 本書で使う記号

- $x_1,\dots,x_N$：入力の候補となるビット列。すべて異なるとします。$|x_i\rangle$はその計算基底ベクトルで、正規直交：$\langle x_i|x_j\rangle=\delta_{ij}$。
- $x^\ast$：正解。候補$x_1,\dots,x_N$の中にちょうど1つ含まれるとします。$\delta_{x^\ast,x_i}$は$x_i=x^\ast$なら$1$、それ以外は$0$です。
- $f(x)$：候補$x$に対して計算する関数の値（ビット列）。$|f(x)\rangle$はその計算基底ベクトルです。
- **入力レジスタ**：$x$を入れる量子ビットの組。**結果レジスタ**：$f(x)$を書き込む量子ビットの組。
- $I$：結果レジスタ上の恒等演算子。
- **レジスタの次元**：入力レジスタは $q_A$ 量子ビット、結果レジスタは $q_B$ 量子ビットで、状態空間は $\mathcal H_A=(\mathbb C^2)^{\otimes q_A}\cong\mathbb C^{d_A}$、$\mathcal H_B=(\mathbb C^2)^{\otimes q_B}\cong\mathbb C^{d_B}$（$d_A=2^{q_A}$、$d_B=2^{q_B}$）です。全体は $\mathcal H_A\otimes\mathcal H_B\cong\mathbb C^{d_Ad_B}$ です。$|x_i\rangle\in\mathcal H_A$、$|f(x)\rangle\in\mathcal H_B$ です。
- **候補の個数**：$N$ 個の候補は、$d_A$ 個ある入力レジスタの基底のうちの $N$ 個です（$N\le d_A$）。Part VIII の例は $N=d_A=4$ です。入力レジスタの全基底を使う場合（$N=d_A$）、付録A・付録B では、入力レジスタの次元 $d_A$ を $m$、結果レジスタの次元 $d_B$ を $n$ と書きます（付録A-1 の記号です）。
- **演算子の大きさ**：$P_{x^\ast}\in\mathbb C^{d_A\times d_A}$（Part II）、$I\in\mathbb C^{d_B\times d_B}$、$M_{x^\ast}=P_{x^\ast}\otimes I\in\mathbb C^{d_Ad_B\times d_Ad_B}$（Part III §1）です。

---

<a id="p1"></a>

# Part I：何を計算するのか

この Part から Part VIII まで、候補の集合を $S=\{x_1,\ldots,x_N\}$ とします。$1\le N\le d_A$ です。$f$ が候補にしか定義されていないときは、候補外で任意の $q_B$ ビット列を返すように延長しておきます。

結果レジスタを初めに零にそろえたとき、関数を計算する回路 $U_f$ には次の作用を求めます。

$$
U_f\,|x\rangle|0\cdots0\rangle=|x\rangle|f(x)\rangle\tag{I-1}
$$

これは回路の仕様です。たとえば任意の結果ビット列 $y$ に対し、$(x,y)$ を $(x,y\mathbin{\oplus} f(x))$ に移す置換を使えます。$\oplus$ は各ビットの排他的論理和です。同じ値を2回足すと元に戻るので全単射です。計算基底を並べ替えた行列の列は正規直交し、行列はユニタリです。$f$ 自体は単射でなくてもかまいません。

入力を候補の均等な重ね合わせにすると、線形性により各項に (I-1) を適用できます。

$$
|\Psi\rangle:=\frac1{\sqrt N}\sum_{i=1}^N|x_i\rangle|f(x_i)\rangle\tag{I-2}
$$

となります。これは入力レジスタと結果レジスタを合わせた量子状態です（$|x_i\rangle\in\mathcal H_A$、$|f(x_i)\rangle\in\mathcal H_B$、$|\Psi\rangle\in\mathcal H_A\otimes\mathcal H_B$。次元は「記法と約束」の宣言のとおり）。

**求めたいもの**は、(I-2) で入力を計算基底で測り、指定した候補 $x^\ast$ が得られる確率 $P(x^\ast)$ です。どの候補を正解と呼ぶかは問題ごとに決まります。確率の導出には、$x^\ast$ が候補の一つであることだけを使います。Part VIII では、$f(x)=1$ となる唯一の候補を正解とします。

**方針**：正解に対応する状態の成分だけを取り出し（Part II・Part III）、その大きさから確率を求めます（Part IV〜Part VI）。

![回路の流れ](figures/mp01_flow.png)

*回路の流れ。$U_f$ で $|\Psi\rangle$ を作り、結果レジスタには何もしない恒等演算子 $I$ を組み合わせた $M_{x^\ast}=P_{x^\ast}\otimes I$ で正解の成分を取り出し、ノルムの2乗を取ると確率 $P(x^\ast)$ が得られる。図を描くときに、$N=4$ の例で $P=\frac14$、$M_{x^\ast}|\Psi\rangle=\frac12|111\rangle$ を確かめています。*

---

<a id="p2"></a>

# Part II：正解の成分だけを取り出す演算子$|x^\ast\rangle\langle x^\ast|$

**記法**：正解$x^\ast$についての演算子を

$$
P_{x^\ast}:=|x^\ast\rangle\langle x^\ast|\tag{II-1}
$$

と定義します。これは、正解$x^\ast$の方向（1次元の部分空間）への**射影演算子**です。$|x^\ast\rangle\in\mathcal H_A=\mathbb C^{d_A}$（列ベクトル）、$\langle x^\ast|$ は行ベクトルなので、$P_{x^\ast}$ は $d_A\times d_A$ の行列です。

**作用**：候補の基底ベクトル$|x_i\rangle$に作用させると、ブラとケットの積$\langle x^\ast|x_i\rangle$が数になるので：

$$
P_{x^\ast}|x_i\rangle=|x^\ast\rangle\langle x^\ast|x_i\rangle=\delta_{x^\ast,x_i}\,|x^\ast\rangle\tag{II-2}
$$

（最後は正規直交性$\langle x^\ast|x_i\rangle=\delta_{x^\ast,x_i}$です。）したがって：

$$
P_{x^\ast}|x_i\rangle=\begin{cases}|x^\ast\rangle&(x_i=x^\ast)\\0&(x_i\ne x^\ast)\end{cases}
$$

**$P_{x^\ast}$は、正解の基底成分だけを残し、それ以外を零にする演算子です。** これは新しい仮定ではなく、計算基底の正規直交性から直接導かれる性質です。

**射影演算子の性質**：

- $P_{x^\ast}^2=P_{x^\ast}$：$P_{x^\ast}^2=|x^\ast\rangle\langle x^\ast|x^\ast\rangle\langle x^\ast|=|x^\ast\rangle\cdot1\cdot\langle x^\ast|=P_{x^\ast}$（一度取り出したものをもう一度取り出しても変わらない）。
- $P_{x^\ast}^\dagger=P_{x^\ast}$：$(|a\rangle\langle b|)^\dagger=|b\rangle\langle a|$なので、$a=b=x^\ast$では自分自身です。

---

<a id="p3"></a>

# Part III：なぜ$\otimes I$が必要なのか

<!-- part-toc:start -->

**この Part の内容**

- [1. 全体の状態空間と、入力だけに作用する演算子](#p3-1)
- [2. テンソル積の演算子は、それぞれのレジスタに別々に作用する](#p3-2)
  - [2-a. 設定：2つのレジスタ](#p3-2a)
  - [2-b. 複合系の状態空間](#p3-2b)
  - [2-c. ベクトルのテンソル積の定義](#p3-2c)
  - [2-d. 行列のテンソル積の定義](#p3-2d)
  - [2-e. 積ベクトルへの作用の証明](#p3-2e)
  - [2-f. 3つ以上のテンソル積](#p3-2f)
  - [2-g. どこまで分けられるか：分解の判定基準](#p3-2g)
- [3. M\_x^\*を各項に作用させる](#p3-3)
- [4. 線形性：和の各項に別々に作用させてよい](#p3-4)

<!-- part-toc:end -->

<a id="p3-1"></a>

## 1. 全体の状態空間と、入力だけに作用する演算子

$|\Psi\rangle$の各項は$|x_i\rangle\otimes|f(x_i)\rangle$という、入力レジスタと結果レジスタのテンソル積です。$P_{x^\ast}$は入力レジスタの上の演算子なので、そのままでは全体の状態に作用させられません（たとえば入力が2量子ビット、結果が1量子ビットなら、$P_{x^\ast}$は$4\times4$、全体の状態は8次元です）。

測定したいのは入力レジスタだけで、結果レジスタには何もしたくありません。そこで、結果レジスタには恒等演算子$I$を組み合わせて：

$$
M_{x^\ast}:=P_{x^\ast}\otimes I=|x^\ast\rangle\langle x^\ast|\otimes I\tag{III-0}
$$

と定義します。

**次元**：$P_{x^\ast}$ は $d_A\times d_A$、$I$ は $d_B\times d_B$ の単位行列なので、$M_{x^\ast}$ は $d_Ad_B\times d_Ad_B$ の行列で、全体の状態（$d_Ad_B$ 次元）に作用します。Part III §2-a の記号では $A=P_{x^\ast}$（$m=d_A$）、$B=I$（$n=d_B$）にあたります。

<a id="p3-2"></a>

## 2. テンソル積の演算子は、それぞれのレジスタに別々に作用する

各レジスタの演算子を別々に掛けてよい理由を、ベクトルと行列の成分から調べます。まず2つのレジスタで確かめ、次に3つ以上に広げます。

<a id="p3-2a"></a>

### 2-a. 設定：2つのレジスタ

2つのレジスタの状態空間と、そこに属するベクトル、そこに作用する演算子を次のように宣言します：

$$
\mathcal H_A=\mathbb C^m,\qquad\mathcal H_B=\mathbb C^n,\qquad|u\rangle\in\mathcal H_A,\qquad|v\rangle\in\mathcal H_B,\qquad A\in\mathcal L(\mathcal H_A),\qquad B\in\mathcal L(\mathcal H_B)
$$

基底を固定すると$A\in\mathbb C^{m\times m}$、$B\in\mathbb C^{n\times n}$です。$A,B$は一般の線形演算子で、ユニタリである必要はありません（量子ゲートも射影演算子も、この議論に含まれます）。

**記法**：$\mathcal H_A$の計算基底を$|k\rangle_A$（$k=0,\dots,m-1$）、$\mathcal H_B$の計算基底を$|l\rangle_B$（$l=0,\dots,n-1$）と書き、それぞれ正規直交です：${}_A\langle k|k'\rangle_A=\delta_{kk'}$、${}_B\langle l|l'\rangle_B=\delta_{ll'}$。ベクトルを基底で展開して、その係数（成分）を$u_k,v_l\in\mathbb C$と書きます：

$$
|u\rangle=\sum_{k=0}^{m-1}u_k|k\rangle_A,\qquad|v\rangle=\sum_{l=0}^{n-1}v_l|l\rangle_B
$$

演算子の行列成分は$A_{kk'}$、$B_{ll'}$と書きます。

<a id="p3-2b"></a>

### 2-b. 複合系の状態空間

2つのレジスタを合わせた系の状態空間は、テンソル積で

$$
\mathcal H_{AB}:=\mathcal H_A\otimes\mathcal H_B\cong\mathbb C^{mn}
$$

と表されます（Part III §2-cで定義します）。$m$次元と$n$次元の空間から、$mn$次元の空間ができます。対応関係をまとめると：

| 対象 | 属する空間・写像 | 次元・大きさ |
|---|---|---|
| $\lvert u\rangle$ | $\mathcal H_A$ | $m$ |
| $\lvert v\rangle$ | $\mathcal H_B$ | $n$ |
| $\lvert u\rangle\otimes\lvert v\rangle$ | $\mathcal H_{AB}$ | $mn$ |
| $A$ | $\mathcal H_A\to\mathcal H_A$ | $m\times m$ |
| $B$ | $\mathcal H_B\to\mathcal H_B$ | $n\times n$ |
| $A\otimes B$ | $\mathcal H_{AB}\to\mathcal H_{AB}$ | $mn\times mn$ |

<a id="p3-2c"></a>

### 2-c. ベクトルのテンソル積の定義

**記法**：複合系の計算基底を$|k,l\rangle:=|k\rangle_A\otimes|l\rangle_B$と書きます。

テンソル積は、各因子について線形（**双線形**）であるように定義されます：

$$
(a|u_1\rangle+b|u_2\rangle)\otimes|v\rangle=a\,|u_1\rangle\otimes|v\rangle+b\,|u_2\rangle\otimes|v\rangle,\qquad|u\rangle\otimes(a|v_1\rangle+b|v_2\rangle)=a\,|u\rangle\otimes|v_1\rangle+b\,|u\rangle\otimes|v_2\rangle
$$

（これはテンソル積の定義の一部で、作用の式のために新しく仮定したものではありません。）双線形性を左の因子、右の因子の順に使うと：

$$
|u\rangle\otimes|v\rangle=\Big(\sum_ku_k|k\rangle_A\Big)\otimes\Big(\sum_lv_l|l\rangle_B\Big)=\sum_ku_k\Big(|k\rangle_A\otimes\sum_lv_l|l\rangle_B\Big)=\sum_k\sum_lu_kv_l\,|k,l\rangle
$$

したがって、基底$|k,l\rangle$に対応する成分は：

$$
\boxed{\big(|u\rangle\otimes|v\rangle\big)_{(k,l)}=u_k\,v_l}\qquad(0\le k<m,\ 0\le l<n)
$$

これが「左の各成分に、右のベクトル全体を掛けて並べる（総当たりで成分同士の積を作る）」ことの式での表現です。

**成分の並べ方**：成分の添字を組$(k,l)$で表し、$(0,0),(0,1),\dots,(0,n-1),(1,0),\dots,(m-1,n-1)$の順（左の添字$k$を固定して、右の添字$l$を先に進める順）に並べます。普通の列ベクトルの添字$\alpha$（0から数える）との対応は：

$$
\alpha=kn+l
$$

です。$m=n=2$なら、$(0,0),(0,1),(1,0),(1,1)$がそれぞれ$\alpha=0,1,2,3$です。

**例**：$|0\rangle=(1,0)^T$、$|1\rangle=(0,1)^T$として、$|u\rangle=|1\rangle$（$u_0=0,u_1=1$）、$|v\rangle=|0\rangle$（$v_0=1,v_1=0$）とすると、成分は順に$u_0v_0=0$、$u_0v_1=0$、$u_1v_0=1$、$u_1v_1=0$なので：

$$
|1\rangle\otimes|0\rangle=(0,0,1,0)^T=|10\rangle
$$

**注意**：$|uv\rangle:=|u\rangle\otimes|v\rangle$という略記は、2つのレジスタの状態を並べたものです。複合系の一般の状態が、必ずこのような1つのテンソル積の形に書けるという意味ではありません（Part III §2-f-5）。

<a id="p3-2d"></a>

### 2-d. 行列のテンソル積の定義

$A\otimes B$は$mn\times mn$の行列で、行の添字を組$(k,l)$、列の添字を組$(k',l')$で表して、成分を

$$
\boxed{\big(A\otimes B\big)_{(k,l),(k',l')}:=A_{kk'}\,B_{ll'}}
$$

と定義します。これは、$A$の各成分に行列$B$全体を掛けて、ブロック状に並べることにあたります。$A,B$がともに$2\times2$なら：

$$
A\otimes B=\begin{pmatrix}A_{00}B&A_{01}B\\A_{10}B&A_{11}B\end{pmatrix}=\begin{pmatrix}A_{00}B_{00}&A_{00}B_{01}&A_{01}B_{00}&A_{01}B_{01}\\A_{00}B_{10}&A_{00}B_{11}&A_{01}B_{10}&A_{01}B_{11}\\A_{10}B_{00}&A_{10}B_{01}&A_{11}B_{00}&A_{11}B_{01}\\A_{10}B_{10}&A_{10}B_{11}&A_{11}B_{10}&A_{11}B_{11}\end{pmatrix}
$$

たとえば、行$(0,1)$・列$(1,0)$の成分は$A_{01}B_{10}$で、成分を1から数える普通の行列表示では第2行・第3列（$a_{12}b_{21}$）にあたります。

<a id="p3-2e"></a>

### 2-e. 積ベクトルへの作用の証明

ベクトルの定義と行列の定義を使い、次の両辺の成分を比べます。

$$
(A\otimes B)\big(|u\rangle\otimes|v\rangle\big)=A|u\rangle\otimes B|v\rangle
$$

ここで等号は、これから確かめる主張を表します。

**方針**：2つのベクトルが等しいとは、次元が同じで、すべての成分が等しいことです。左辺は$mn\times mn$の行列$A\otimes B$と$mn$次元のベクトル$|u\rangle\otimes|v\rangle$の積なので$mn$次元、右辺は$m$次元のベクトル$A|u\rangle$と$n$次元のベクトル$B|v\rangle$のテンソル積なので$mn$次元で、次元は同じです。そこで、**右辺の第$(k,l)$成分と左辺の第$(k,l)$成分を別々に計算し、すべての$(k,l)$で一致することを示します。**

**右辺の第$(k,l)$成分**：Part III §2-cのベクトルのテンソル積の定義を、$A|u\rangle$と$B|v\rangle$という2つのベクトルに当てはめると、第$(k,l)$成分は「$A|u\rangle$の第$k$成分」と「$B|v\rangle$の第$l$成分」の積です。それぞれを行列とベクトルの積の定義（第$k$行と、ベクトルの成分を掛けて、すべての列について足す）で書くと：

$$
\Big[A|u\rangle\otimes B|v\rangle\Big]_{(k,l)}=(A|u\rangle)_k\,(B|v\rangle)_l=\Big(\sum_{k'=0}^{m-1}A_{kk'}u_{k'}\Big)\Big(\sum_{l'=0}^{n-1}B_{ll'}v_{l'}\Big)\tag{R}
$$

**左辺の第$(k,l)$成分**：

*ステップ1（行列とベクトルの積の定義）*：行列$M$と列ベクトル$\mathbf z$の積の第$\alpha$成分は$(M\mathbf z)_\alpha=\sum_\beta M_{\alpha\beta}z_\beta$です。今は$M=A\otimes B$、$\mathbf z=|u\rangle\otimes|v\rangle$で、行の添字$\alpha$は組$(k,l)$、列の添字$\beta$は組$(k',l')$なので、「すべての列について足す」は「すべての$k'$とすべての$l'$について足す」ことです：

$$
\Big[(A\otimes B)\big(|u\rangle\otimes|v\rangle\big)\Big]_{(k,l)}=\sum_{k'=0}^{m-1}\sum_{l'=0}^{n-1}\big(A\otimes B\big)_{(k,l),(k',l')}\,\big(|u\rangle\otimes|v\rangle\big)_{(k',l')}
$$

*ステップ2（定義を代入）*：Part III §2-dの$(A\otimes B)_{(k,l),(k',l')}=A_{kk'}B_{ll'}$と、Part III §2-cの$(|u\rangle\otimes|v\rangle)_{(k',l')}=u_{k'}v_{l'}$を代入します：

$$
=\sum_{k'=0}^{m-1}\sum_{l'=0}^{n-1}A_{kk'}B_{ll'}\,u_{k'}v_{l'}
$$

*ステップ3（2つの和に分ける）*：各成分は複素数なので、掛け算の順序を入れ替えて$\big(A_{kk'}u_{k'}\big)\big(B_{ll'}v_{l'}\big)$とします。前の括弧は$k'$にだけ依存し$l'$には依存せず、後の括弧は$l'$にだけ依存し$k'$には依存しません。そのため、分配法則を逆向きに使って：

$$
\Big[(A\otimes B)\big(|u\rangle\otimes|v\rangle\big)\Big]_{(k,l)}=\Big(\sum_{k'=0}^{m-1}A_{kk'}u_{k'}\Big)\Big(\sum_{l'=0}^{n-1}B_{ll'}v_{l'}\Big)\tag{L}
$$

（分配法則の向きは、たとえば$(a_0+a_1)(b_0+b_1)=a_0b_0+a_0b_1+a_1b_0+a_1b_1$です。右辺の「すべての組の積の和」は、左辺の「和と和の積」に戻せます。）

**比較**：(L)と(R)の右辺は同じ式です。したがって、すべての$(k,l)$（$0\le k<m$、$0\le l<n$）について、左辺の第$(k,l)$成分と右辺の第$(k,l)$成分が等しくなります。

**結論**：次元が同じで、すべての成分が等しいので、

$$
\boxed{(A\otimes B)\big(|u\rangle\otimes|v\rangle\big)=A|u\rangle\otimes B|v\rangle}\tag{III-1}
$$

が成り立ちます。これで(III-1)が証明されました。

**補足**：ステップ1〜3（左辺の計算）だけを見ると、「テンソル積の行列とベクトルの積を、成分で書き直した」計算に見えます。それが右辺の成分(R)と一致することを確かめるところまでが、(III-1)の証明です。この証明は線形代数だけで、ボルン則のような量子力学の公理は使っていません。具体的な数値を入れて確かめると成り立つのは、ステップ3の「独立な2つの和が積に分かれる」ことを、各成分で見ていることにあたります。

**数値例**：$A=X=\begin{pmatrix}0&1\\1&0\end{pmatrix}$、$B=Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$、$|u\rangle=(1,2)^T$、$|v\rangle=(3,4)^T$ で (III-1) を確かめます。$A\otimes B$ は、$A$ の各成分に $B$ を掛けて並べたブロック行列（Part III §2-d）で

$$
A\otimes B=\begin{pmatrix}0\cdot Z&1\cdot Z\\1\cdot Z&0\cdot Z\end{pmatrix}=\begin{pmatrix}0&0&1&0\\0&0&0&-1\\1&0&0&0\\0&-1&0&0\end{pmatrix}
$$

です。左辺は、$|u\rangle\otimes|v\rangle=(1\cdot3,\ 1\cdot4,\ 2\cdot3,\ 2\cdot4)^T=(3,4,6,8)^T$ に $A\otimes B$ を掛けて

$$
(A\otimes B)\big(|u\rangle\otimes|v\rangle\big)=(6,\ -8,\ 3,\ -4)^T
$$

です。右辺は、$A|u\rangle=(2,1)^T$、$B|v\rangle=(3,-4)^T$ から

$$
A|u\rangle\otimes B|v\rangle=(2\cdot3,\ 2\cdot(-4),\ 1\cdot3,\ 1\cdot(-4))^T=(6,\ -8,\ 3,\ -4)^T
$$

で、両辺が一致します。

**表題の計算へ**　ここまでで、二つのレジスタに別々の演算子を作用させる準備ができました。[§3](#p3-3) で正解の項を取り出し、[§4](#p3-4) で和を扱います。レジスタをさらに分けたいときは [§2-f](#p3-2f) と [§2-g](#p3-2g) を使います。

<a id="p3-2f"></a>

### 2-f. 3つ以上のテンソル積

#### 2-f-1. 設定

3つのレジスタの状態空間を$\mathbb C^m$、$\mathbb C^n$、$\mathbb C^s$とし：

$$
|u\rangle\in\mathbb C^m,\quad|v\rangle\in\mathbb C^n,\quad|w\rangle\in\mathbb C^s,\qquad A\in\mathbb C^{m\times m},\quad B\in\mathbb C^{n\times n},\quad C\in\mathbb C^{s\times s}
$$

とします。合わせた系の状態空間は$\mathbb C^m\otimes\mathbb C^n\otimes\mathbb C^s\cong\mathbb C^{mns}$で、$A\otimes B\otimes C$は$mns\times mns$の行列です。成分の添字は$u_k$、$v_l$、$w_r$（$0\le k<m$、$0\le l<n$、$0\le r<s$）と書きます。

#### 2-f-2. 成分による定義

Part III §2-c、Part III §2-dと同じく、添字の3つの組で：

$$
\big(|u\rangle\otimes|v\rangle\otimes|w\rangle\big)_{(k,l,r)}:=u_kv_lw_r,\qquad\big(A\otimes B\otimes C\big)_{(k,l,r),(k',l',r')}:=A_{kk'}B_{ll'}C_{rr'}
$$

#### 2-f-3. 作用の式と証明

$$
\boxed{(A\otimes B\otimes C)\big(|u\rangle\otimes|v\rangle\otimes|w\rangle\big)=A|u\rangle\otimes B|v\rangle\otimes C|w\rangle}
$$

Part III §2-eと同じ方針で、左辺と右辺の第$(k,l,r)$成分を比べます。まず左辺の成分を計算します。ステップ1・2から：

$$
\sum_{k'}\sum_{l'}\sum_{r'}A_{kk'}B_{ll'}C_{rr'}\,u_{k'}v_{l'}w_{r'}
$$

掛け算を$\big(A_{kk'}u_{k'}\big)\big(B_{ll'}v_{l'}\big)\big(C_{rr'}w_{r'}\big)$と並べ替えると、3つの括弧はそれぞれ別の添字にだけ依存するので、3つの和の積に分かれます：

$$
=\Big(\sum_{k'}A_{kk'}u_{k'}\Big)\Big(\sum_{l'}B_{ll'}v_{l'}\Big)\Big(\sum_{r'}C_{rr'}w_{r'}\Big)=(A|u\rangle)_k\,(B|v\rangle)_l\,(C|w\rangle)_r
$$

一方、右辺の第$(k,l,r)$成分は、Part III §2-f-2のベクトルのテンソル積の定義を$A|u\rangle$、$B|v\rangle$、$C|w\rangle$に当てはめて$(A|u\rangle)_k\,(B|v\rangle)_l\,(C|w\rangle)_r$です。左辺と右辺の成分がすべての$(k,l,r)$で一致し、次元（$mns$）も同じなので、式が証明されました。4つ以上の場合も、和が個数分に分かれるだけで、同じ証明が成り立ちます。

#### 2-f-4. いくつかの量子ビットを1つのレジスタとしてまとめる

**括弧の位置**：成分で見ると$(u_kv_l)w_r=u_k(v_lw_r)$なので、$\big(|u\rangle\otimes|v\rangle\big)\otimes|w\rangle$と$|u\rangle\otimes\big(|v\rangle\otimes|w\rangle\big)$は同じ成分を持ちます。厳密には2つは自然な同型で対応する空間の元ですが、量子計算では同一視し、括弧を省略します。

**まとめて見る**：3つの1量子ビット$|u\rangle,|v\rangle,|w\rangle\in\mathbb C^2$について、**記法**：$|z\rangle:=|v\rangle\otimes|w\rangle\in\mathbb C^4$とおくと：

$$
|u\rangle\otimes|v\rangle\otimes|w\rangle=|u\rangle\otimes|z\rangle
$$

で、3量子ビットを「1量子ビットのレジスタ」と「2量子ビットのレジスタ」の2つのまとまりとして扱えます。演算子を$A\in\mathbb C^{2\times2}$、$B\in\mathbb C^{4\times4}$とすると$A\otimes B\in\mathbb C^{8\times8}$で、(III-1)から：

$$
(A\otimes B)\big(|u\rangle\otimes|v\rangle\otimes|w\rangle\big)=(A\otimes B)\big(|u\rangle\otimes|z\rangle\big)=A|u\rangle\otimes B|z\rangle=A|u\rangle\otimes B\big(|v\rangle\otimes|w\rangle\big)
$$

**前提**：行列の大きさと、作用させるベクトルの次元が一致している必要があります。$A$は2次元の$|u\rangle$に、$B$は4次元の$|v\rangle\otimes|w\rangle$に作用します。この先の計算は$B$の形で決まります（Part III §2-g）。

#### 2-f-5. 量子ビット数と状態空間の次元、積の形でない状態

1量子ビットの状態空間は$\mathbb C^2$、2量子ビットは$\mathbb C^2\otimes\mathbb C^2\cong\mathbb C^4$、3量子ビットは$\mathbb C^8$で、一般に$q$量子ビットでは$(\mathbb C^2)^{\otimes q}\cong\mathbb C^{2^q}$です：

| 量子ビット数 | 状態空間 | 次元 |
|---|---|---|
| 1 | $\mathbb C^2$ | 2 |
| 2 | $\mathbb C^4$ | 4 |
| 3 | $\mathbb C^8$ | 8 |
| $q$ | $\mathbb C^{2^q}$ | $2^q$ |

量子ビットが1つ増えるごとに、次元は2倍になります。量子ビットの個数と状態ベクトルの次元は別のもので、たとえば2量子ビットの状態は4次元ベクトルです。

**積の形でない状態**：$q$量子ビットの一般の状態$|\psi\rangle=\sum_{j=0}^{2^q-1}\alpha_j|j\rangle$（$\sum_j|\alpha_j|^2=1$）は、各量子ビットの状態の1つのテンソル積に書けるとは限りません。たとえば

$$
|\Phi^+\rangle:=\tfrac1{\sqrt2}\big(|00\rangle+|11\rangle\big)
$$

は、どんな1量子ビットの状態$|u\rangle,|v\rangle$を選んでも$|u\rangle\otimes|v\rangle$には等しくなりません。実際、$|u\rangle\otimes|v\rangle$の成分はPart III §2-cから$(u_0v_0,u_0v_1,u_1v_0,u_1v_1)$で、$|\Phi^+\rangle$の成分$(\tfrac1{\sqrt2},0,0,\tfrac1{\sqrt2})$と比べると、$u_0v_0\ne0$、$u_1v_1\ne0$から$u_0,v_1\ne0$なので$u_0v_1\ne0$となり、第2成分が$0$であることと矛盾します。このような状態を**エンタングルした状態**と呼びます。

**それでも$A\otimes B$は作用できる**：(III-1)は積の形の状態についての式ですが、一般の状態は積の形の状態（たとえば基底$|j\rangle$）の和なので、線形性（Part III §4）で各項に(III-1)を使えます：

$$
(A\otimes B)|\Phi^+\rangle=\tfrac1{\sqrt2}\big((A\otimes B)|00\rangle+(A\otimes B)|11\rangle\big)=\tfrac1{\sqrt2}\big(A|0\rangle\otimes B|0\rangle+A|1\rangle\otimes B|1\rangle\big)
$$

#### 2-f-6. $n$個への一般化

**記号**：$n$個のテンソル積を、総積$\prod$にならって次のように書きます：

$$
\bigotimes_{i=1}^nA_i:=A_1\otimes A_2\otimes\cdots\otimes A_n,\qquad\bigotimes_{i=1}^n|u_i\rangle:=|u_1\rangle\otimes|u_2\rangle\otimes\cdots\otimes|u_n\rangle
$$

同じものを$n$個並べる場合は$V^{\otimes n}$と書きます（$V$はベクトル空間や行列などの、並べる対象です。記法と約束の$(\mathbb C^2)^{\otimes q}$がその例です）。行列のテンソル積は**クロネッカー積**とも呼ばれます。

**設定**：$|u_i\rangle\in\mathbb C^{d_i}$、$A_i\in\mathbb C^{d_i\times d_i}$（$i=1,\dots,n$）とします。**記法**：成分の添字の組を$\mathbf k:=(k_1,\dots,k_n)$（$0\le k_i<d_i$）と書き、$\mathbf k'=(k_1',\dots,k_n')$も同様とします。

**成分による定義**：Part III §2-c、Part III §2-d、Part III §2-f-2を$n$個に広げて：

$$
\Big(\bigotimes_{i=1}^n|u_i\rangle\Big)_{\mathbf k}:=\prod_{i=1}^n(u_i)_{k_i},\qquad\Big(\bigotimes_{i=1}^nA_i\Big)_{\mathbf k,\mathbf k'}:=\prod_{i=1}^n(A_i)_{k_ik_i'}
$$

**テンソル積の成分は、各因子の成分の普通の数の総積**です。「総当たりで成分同士を掛ける」ことが、$\prod$でそのまま書けます。成分の番号の組は$\mathbf k$の取り方の数だけあるので、次元は$\prod_{i=1}^nd_i$です（$q$量子ビットなら$2^q$）。

**補題（積の和は和の積）**：$a_1,\dots,a_n$を、それぞれ1つの添字の関数とします（$a_i$は添字$k_i'$の関数）。このとき：

$$
\sum_{k_1'}\sum_{k_2'}\cdots\sum_{k_n'}\ \prod_{i=1}^na_i(k_i')=\prod_{i=1}^n\Big(\sum_{k_i'}a_i(k_i')\Big)\tag{III-1a}
$$

右辺の$\sum_{k_i'}a_i(k_i')$は、$a_i$の値をすべての添字について足した**1つの数**です。和の添字は「すべての値について足す」ための目印なので、どの文字で書いても同じ数を表しますが、ここでは文字を付け替えずに済むよう、左辺と同じ$k_i'$のまま書いています。

*証明*（$n$についての数学的帰納法）：次の2つを示します。

**(i) $n=1$のとき**：(III-1a) で $n=1$ とした式の左辺は$\sum_{k_1'}a_1(k_1')$、右辺も$\sum_{k_1'}a_1(k_1')$で、一致します。

**(ii) $n-1$で成り立つなら、$n$でも成り立つ**：$n-1$のときの式（帰納法の仮定）は：

$$
\sum_{k_1'}\cdots\sum_{k_{n-1}'}\ \prod_{i=1}^{n-1}a_i(k_i')=\prod_{i=1}^{n-1}\Big(\sum_{k_i'}a_i(k_i')\Big)\tag{III-1b}
$$

これを使って(III-1a)を示します。

*ステップa（最後の因子を総積から外に出す）*：総積の定義から、$n$個の積は「$n-1$個の積」と「$n$個目の因子」の積です：

$$
\prod_{i=1}^na_i(k_i')=\Big[\prod_{i=1}^{n-1}a_i(k_i')\Big]\,a_n(k_n')
$$

*ステップb（一番内側の和の外に出す）*：(III-1a)の左辺で、一番内側の和は$\sum_{k_n'}$です。ステップaの角括弧は$k_n'$を含まないので、$k_n'$について足すときは定数として扱えて、和の外に出せます（たとえば$\sum_kc\,b(k)=c\sum_kb(k)$と同じです）：

$$
\sum_{k_1'}\cdots\sum_{k_{n-1}'}\sum_{k_n'}\Big[\prod_{i=1}^{n-1}a_i(k_i')\Big]a_n(k_n')=\sum_{k_1'}\cdots\sum_{k_{n-1}'}\Big[\prod_{i=1}^{n-1}a_i(k_i')\Big]\Big(\sum_{k_n'}a_n(k_n')\Big)
$$

*ステップc（残りの和の外に出す）*：$\sum_{k_n'}a_n(k_n')$は、$k_n'$についての和を取り終えた1つの数で、$k_1',\dots,k_{n-1}'$を含みません。したがって、残りの和$\sum_{k_1'}\cdots\sum_{k_{n-1}'}$にとっても定数で、すべての和の外に出せます：

$$
=\Big(\sum_{k_n'}a_n(k_n')\Big)\cdot\sum_{k_1'}\cdots\sum_{k_{n-1}'}\ \prod_{i=1}^{n-1}a_i(k_i')
$$

*ステップd（帰納法の仮定を使う）*：後ろの部分は(III-1b)の左辺そのものなので、(III-1b)の右辺に置き換えます：

$$
=\Big(\sum_{k_n'}a_n(k_n')\Big)\cdot\prod_{i=1}^{n-1}\Big(\sum_{k_i'}a_i(k_i')\Big)
$$

*ステップe（総積にまとめ直す）*：前の因子$\sum_{k_n'}a_n(k_n')$は、右辺の総積で$i=n$とした因子です。ステップaと逆向きに総積の定義を使うと：

$$
=\prod_{i=1}^n\Big(\sum_{k_i'}a_i(k_i')\Big)
$$

これは(III-1a)の右辺です。したがって、(III-1b)が成り立てば(III-1a)も成り立ちます。

**結論**：(i)から$n=1$で成り立ち、(ii)から$n=1$で成り立てば$n=2$で、$n=2$で成り立てば$n=3$で、…と順に成り立つので、数学的帰納法により、すべての$n\ge1$で(III-1a)が成り立ちます。$n=2$の場合が、Part III §2-eのステップ3です。

**(III-1)の一般化**：

$$
\boxed{\Big(\bigotimes_{i=1}^nA_i\Big)\Big(\bigotimes_{i=1}^n|u_i\rangle\Big)=\bigotimes_{i=1}^nA_i|u_i\rangle}
$$

*証明*：Part III §2-eと同じく、両辺の第$\mathbf k$成分を比べます。次元はどちらも$\prod_id_i$です。

左辺の第$\mathbf k$成分は、行列とベクトルの積の定義（すべての列$\mathbf k'$について足す）と、上の成分による定義から：

$$
\sum_{k_1'}\cdots\sum_{k_n'}\Big(\prod_{i=1}^n(A_i)_{k_ik_i'}\Big)\Big(\prod_{i=1}^n(u_i)_{k_i'}\Big)=\sum_{k_1'}\cdots\sum_{k_n'}\ \prod_{i=1}^n\Big[(A_i)_{k_ik_i'}(u_i)_{k_i'}\Big]
$$

（数の積は順序を入れ替えてよいので、同じ$i$の因子どうしをまとめました。）いま求めているのは第$\mathbf k$成分なので、$k_1,\dots,k_n$は固定された番号です。したがって角括弧は、添字$k_i'$だけの関数とみなせます。補題で$a_i(k_i'):=(A_i)_{k_ik_i'}(u_i)_{k_i'}$とおくと：

$$
=\prod_{i=1}^n\Big(\sum_{k_i'}(A_i)_{k_ik_i'}(u_i)_{k_i'}\Big)
$$

各因子の括弧は、行列とベクトルの積の定義（第$k_i$行とベクトルの成分を掛けて、すべての列$k_i'$について足す）から$A_i|u_i\rangle$の第$k_i$成分です：

$$
=\prod_{i=1}^n\big(A_i|u_i\rangle\big)_{k_i}
$$

右辺の第$\mathbf k$成分は、ベクトルのテンソル積の定義を$A_i|u_i\rangle$に当てはめて$\prod_{i=1}^n(A_i|u_i\rangle)_{k_i}$です。すべての$\mathbf k$で一致するので、式が証明されました。

#### 2-f-7. 順序について：$A\otimes B\ne B\otimes A$

**テンソル積は、一般に順序を入れ替えられません。** $\bigotimes_{i=1}^n$は「$i=1$から順に左から並べる」という意味です。

**例**：$X=\begin{pmatrix}0&1\\1&0\end{pmatrix}$（反転）として、$X\otimes I_2$と$I_2\otimes X$を$|00\rangle$に作用させると、(III-1)から：

$$
(X\otimes I_2)|00\rangle=X|0\rangle\otimes|0\rangle=|10\rangle,\qquad(I_2\otimes X)|00\rangle=|0\rangle\otimes X|0\rangle=|01\rangle
$$

結果が違うので$X\otimes I_2\ne I_2\otimes X$です。左に置いた因子は1つ目のレジスタに、右に置いた因子は2つ目のレジスタに作用するので、入れ替えると作用するレジスタが変わります。

**交換子との区別**：**記法**：行列の交換子を$[A,B]:=AB-BA$と書きます。交換子は**行列の積**の順序を入れ替えたときの差で、テンソル積の順序とは別のものです。上の例では$[X,I_2]=XI_2-I_2X=0$（行列の積としては可換）ですが、$X\otimes I_2\ne I_2\otimes X$です。

**恒等演算子の添字と作用する空間**：Part III §2-aで宣言した$A\in\mathbb C^{m\times m}$、$B\in\mathbb C^{n\times n}$に対して、$I_m$は$m\times m$、$I_n$は$n\times n$の単位行列です。添字は隣に書かれた行列の名前ではなく、**その因子が作用するレジスタの次元**を示します。したがって、$A\otimes I_n$は第1レジスタに$A$、第2レジスタに$I_n$を作用させ、$I_m\otimes B$は第1レジスタに$I_m$、第2レジスタに$B$を作用させます。どちらも$mn\times mn$の行列です。$A\otimes I_m$とすると一般には$m^2\times m^2$となり、ここで考える複合系とは次元が一致しません。$X$が$2\times2$行列の上の例では、両レジスタが2次元なので$I_2$を使いました。

**交換子で書ける事実**：別々のレジスタに作用する演算子は、行列の積として可換です。$A\in\mathbb C^{m\times m}$、$B\in\mathbb C^{n\times n}$について：

$$
\boxed{(A\otimes I_n)(I_m\otimes B)=A\otimes B=(I_m\otimes B)(A\otimes I_n)}
$$

これを(III-1)とPart III §2-cの成分の定義から導きます。

*準備（基底ベクトルに作用させると列が出てくる）*：複合系の基底ベクトル$|k\rangle\otimes|l\rangle$の成分は、Part III §2-cの定義から$(|k\rangle\otimes|l\rangle)_{(k',l')}=\delta_{kk'}\delta_{ll'}$で、第$(k,l)$成分だけが$1$、他は$0$です。行列$M$にこのベクトルを掛けると、行列とベクトルの積の定義から$M$の第$(k,l)$列だけが取り出されます。したがって、2つの$mn\times mn$行列が、すべての基底ベクトル$|k\rangle\otimes|l\rangle$に対して同じ結果を返せば、すべての列が一致するので、行列として等しくなります。

*左の式*：$(A\otimes I_n)(I_m\otimes B)$を$|k\rangle\otimes|l\rangle$に作用させます。行列の積は右から順に作用するので、まず$I_m\otimes B$を作用させ、(III-1)と$I_m|k\rangle=|k\rangle$を使うと：

$$
(I_m\otimes B)\big(|k\rangle\otimes|l\rangle\big)=|k\rangle\otimes B|l\rangle
$$

次に$A\otimes I_n$を作用させ、(III-1)と$I_n\big(B|l\rangle\big)=B|l\rangle$を使うと：

$$
(A\otimes I_n)\big(|k\rangle\otimes B|l\rangle\big)=A|k\rangle\otimes B|l\rangle
$$

*右の式*：$(I_m\otimes B)(A\otimes I_n)$を$|k\rangle\otimes|l\rangle$に作用させます。まず$A\otimes I_n$を作用させ、(III-1)と$I_n|l\rangle=|l\rangle$を使うと：

$$
(A\otimes I_n)\big(|k\rangle\otimes|l\rangle\big)=A|k\rangle\otimes|l\rangle
$$

次に$I_m\otimes B$を作用させ、(III-1)と$I_m\big(A|k\rangle\big)=A|k\rangle$を使うと：

$$
(I_m\otimes B)\big(A|k\rangle\otimes|l\rangle\big)=A|k\rangle\otimes B|l\rangle
$$

*$A\otimes B$*：(III-1)から、$(A\otimes B)\big(|k\rangle\otimes|l\rangle\big)=A|k\rangle\otimes B|l\rangle$です。

3つの行列は、すべての基底ベクトル$|k\rangle\otimes|l\rangle$に対して同じ$A|k\rangle\otimes B|l\rangle$を返すので、準備から行列として等しく、上の式が成り立ちます。両端を引き算すると：

$$
\big[A\otimes I_n,\ I_m\otimes B\big]=(A\otimes I_n)(I_m\otimes B)-(I_m\otimes B)(A\otimes I_n)=0
$$

$A$と$B$自身が可換かどうか（そもそも大きさが違えば$AB$も定義されません）に関係なく成り立ちます。「1つ目のレジスタに$A$、2つ目に$B$を同時に掛けること」は「片方ずつ、どちらの順番で掛けても同じ」ということで、量子回路で別々の量子ビットに作用するゲートを順番に並べて描いてよいのは、このためです。

**括弧の位置は変えてよい**：一方、Part III §2-f-4で見たとおり、成分で$(u_kv_l)w_r=u_k(v_lw_r)$なので、括弧の位置は変えてよく（結合法則にあたる）、$\bigotimes$は括弧なしで書けます。テンソル積は「順序は変えられないが、括弧は自由」という点で、行列の積と同じ性質を持っています。

**テンソル積どうしの積**：$U_1,V_1$ を $m\times m$ 行列、$U_2,V_2$ を $n\times n$ 行列とします。基底ベクトル $|k\rangle\otimes|l\rangle$ に、右から順に作用させると、(III-1) を2回使って

$$
(U_1\otimes U_2)(V_1\otimes V_2)\big(|k\rangle\otimes|l\rangle\big)=(U_1\otimes U_2)\big(V_1|k\rangle\otimes V_2|l\rangle\big)=U_1V_1|k\rangle\otimes U_2V_2|l\rangle
$$

です。右辺は (III-1) から $(U_1V_1\otimes U_2V_2)\big(|k\rangle\otimes|l\rangle\big)$ に等しいので、すべての基底ベクトルで一致し、準備から行列として等しくなります。

$$
(U_1\otimes U_2)(V_1\otimes V_2)=U_1V_1\otimes U_2V_2
$$

このように、同じ因子に作用する行列を、作用の順序を保ってまとめられます。

<a id="p3-2g"></a>

### 2-g. どこまで分けられるか：分解の判定基準

#### 2-g-1. 判定基準

Part III §2-f-4の$B\big(|v\rangle\otimes|w\rangle\big)$を、さらに$|v\rangle$側と$|w\rangle$側に分けられるかどうかは、**行列$B$が$B=B_1\otimes B_2$（$B_1,B_2\in\mathbb C^{2\times2}$）の形に書けるかどうか**で決まります。書き方ではなく、行列そのものの性質です。

- **書ける場合**：(III-1)をもう一度使って$B\big(|v\rangle\otimes|w\rangle\big)=B_1|v\rangle\otimes B_2|w\rangle$なので、全体は

$$
(A\otimes B)\big(|u\rangle\otimes|v\rangle\otimes|w\rangle\big)=A|u\rangle\otimes B_1|v\rangle\otimes B_2|w\rangle
$$

- **書けない場合**：$B\big(|v\rangle\otimes|w\rangle\big)$を4次元のベクトルとしてそのまま計算します。計算はできますが、(III-1)を使って$B_1|v\rangle\otimes B_2|w\rangle$と演算子ごとに分けることはできません。ただし、特定の入力に対する出力が積状態になる可能性まで否定するものではありません。たとえば、**CNOT（制御NOT）**は、第1量子ビットが $|1\rangle$ のときだけ第2量子ビットを反転する2量子ビットのゲートで、基底の行き先は

$$
|00\rangle\mapsto|00\rangle,\qquad|01\rangle\mapsto|01\rangle,\qquad|10\rangle\mapsto|11\rangle,\qquad|11\rangle\mapsto|10\rangle
$$

です。入力が $|v\rangle\otimes|w\rangle=|0\rangle\otimes|0\rangle$ なら、出力は $|00\rangle=|0\rangle\otimes|0\rangle$ で、積状態（$|u\rangle\otimes|v\rangle$ の形に書ける状態）です（第1量子ビットが $|0\rangle$ なので、何も起きません）。一方、入力が $\frac1{\sqrt2}(|0\rangle+|1\rangle)\otimes|0\rangle$ なら、出力は $\frac1{\sqrt2}(|00\rangle+|11\rangle)$ で、積状態ではありません（積状態でない純粋状態を、エンタングルしている、といいます）。

#### 2-g-2. CNOTは$B_1\otimes B_2$の形に書けない

CNOT（§2-g-1 で定義）の行列は、基底の行き先を列に並べたものです（行列の第 $j$ 列は、$j$ 番目の基底ベクトルの行き先です）。§2-g-1 の4つの行き先から、次のとおりです。

$$\mathrm{CNOT}=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}$$

これを$2\times2$のブロックで見ると、$\begin{pmatrix}I_2&0\\0&X\end{pmatrix}$（$X=\begin{pmatrix}0&1\\1&0\end{pmatrix}$）です。仮に$\mathrm{CNOT}=B_1\otimes B_2$と書けたとすると、Part III §2-dのブロック表示から

$$
\begin{pmatrix}(B_1)_{00}B_2&(B_1)_{01}B_2\\(B_1)_{10}B_2&(B_1)_{11}B_2\end{pmatrix}=\begin{pmatrix}I_2&0\\0&X\end{pmatrix}
$$

です。左上のブロックから$(B_1)_{00}B_2=I_2$なので$(B_1)_{00}\ne0$で、$B_2=\frac1{(B_1)_{00}}I_2$です。右下のブロックから$(B_1)_{11}B_2=X$で、これに$B_2$を代入すると$X=\frac{(B_1)_{11}}{(B_1)_{00}}I_2$となります。しかし$X$は対角成分が$0$で非対角成分が$1$なので、単位行列の定数倍にはなりません。これは矛盾なので、CNOTは$B_1\otimes B_2$の形に書けません。

#### 2-g-3. 恒等演算子を付けても、$B$自体は分けられない

$B\in\mathbb C^{4\times4}$に恒等演算子を付けた$B\otimes I_2$は$8\times8$の行列で、3量子ビットに作用する**別の演算子**です（「2量子ビットに$B$を掛け、もう1つの量子ビットには何もしない」という意味）。$B$自身とは大きさが違うので等しくなく、$B$の中身（$|v\rangle$と$|w\rangle$をどう混ぜるか）も変わらないため、$|v\rangle$側と$|w\rangle$側に分けることにはなりません。

一方、**全体の演算子$A\otimes B$は、恒等演算子を使って行列の積に分解できます**。Part III §2-f-7で$m=2$、$n=4$として導いたとおり、

$$
(A\otimes I_4)(I_2\otimes B)=A\otimes B=(I_2\otimes B)(A\otimes I_4)
$$

です。ただし、この分解でも$B$は$I_2\otimes B$の中にまとまったままで、$|v\rangle$と$|w\rangle$には分かれません。

#### 2-g-4. 本書の$M_{x^\ast}$との対応

入力レジスタが2量子ビット、結果レジスタが1量子ビットなら、$\mathcal H_A=\mathbb C^4$、$\mathcal H_B=\mathbb C^2$で、$|x_i\rangle\in\mathbb C^4$、$|f(x_i)\rangle\in\mathbb C^2$、$|x_i\rangle\otimes|f(x_i)\rangle\in\mathbb C^8$です。射影演算子は$P_{x^\ast}\in\mathbb C^{4\times4}$、結果レジスタには$I_2\in\mathbb C^{2\times2}$を組み合わせて：

$$
M_{x^\ast}=P_{x^\ast}\otimes I_2\in\mathbb C^{8\times8}
$$

これはPart III §2-f-4の「まとめて見る」形で、$P_{x^\ast}$は入力レジスタの2量子ビットにまとめて作用し、$I_2$は結果レジスタに作用します。$P_{x^\ast}$を1量子ビットずつに分けるかどうか（Part III §2-g-1）は、この計算には必要ありません。ここからは、積状態で書かれた各項と、それらを足した状態を順に調べます。

<a id="p3-3"></a>

## 3. $M_{x^\ast}$を各項に作用させる

入力が2量子ビット、結果が1量子ビットなら、入力の基底は4個、結果の基底は2個です。組にすると $4\times2=8$ 個です。入力の4次元には $P_{x^\ast}$、結果の2次元には $I_2$ を作用させます。以下では、この二つのレジスタを任意の次元に戻して計算します。

(III-1) $(A\otimes B)(|u\rangle\otimes|v\rangle)=A|u\rangle\otimes B|v\rangle$ で$A=P_{x^\ast}$、$B=I$、$|u\rangle=|x_i\rangle$、$|v\rangle=|f(x_i)\rangle$とし、(II-2) $P_{x^\ast}|x_i\rangle=\delta_{x^\ast,x_i}|x^\ast\rangle$ と$I|f(x_i)\rangle=|f(x_i)\rangle$を使います：

$$
M_{x^\ast}\big(|x_i\rangle|f(x_i)\rangle\big)=\big(P_{x^\ast}|x_i\rangle\big)\otimes\big(I|f(x_i)\rangle\big)=\delta_{x^\ast,x_i}\,|x^\ast\rangle|f(x_i)\rangle\tag{III-2}
$$

**入力が正解の項だけを残し、結果レジスタはそのまま保ちます。**

<a id="p3-4"></a>

## 4. 線形性：和の各項に別々に作用させてよい

$M_{x^\ast}$は行列なので、行列の積の分配法則から、ベクトル$|u\rangle,|v\rangle$と数$a,b$について

$$
M_{x^\ast}\big(a|u\rangle+b|v\rangle\big)=a\,M_{x^\ast}|u\rangle+b\,M_{x^\ast}|v\rangle
$$

が成り立ちます（線形性）。これを繰り返し使うと、和についても

$$
M_{x^\ast}\Big(\sum_ic_i|v_i\rangle\Big)=\sum_ic_i\,M_{x^\ast}|v_i\rangle\tag{III-3}
$$

です。これは$M_{x^\ast}$が射影演算子であることとは関係なく、行列で表されるすべての演算子（量子ゲートを含む）について成り立つ性質です。

次は [Part IV](#p4) で、残った成分と確率を結び付けます。多体系への拡張を先に確かめる場合は、[§2-f](#p3-2f) から [§2-g](#p3-2g) までを読み、ここから Part IV に進めます。

---

<a id="p4"></a>

# Part IV：確率は、取り出した成分のノルムの2乗（ボルン則）

<!-- part-toc:start -->

**この Part の内容**

- [1. 一般の状態の展開](#p4-1)
- [2. 仮定：ボルン則](#p4-2)
- [3. 入力レジスタだけを測定する場合](#p4-3)
- [4. 成分を取り出す](#p4-4)
- [5. テンソル積の内積](#p4-5)
- [6. ノルムの2乗を計算する](#p4-6)
- [7. 結論](#p4-7)

<!-- part-toc:end -->

ここで、なぜ「成分を取り出してノルムの2乗を取る」と確率になるのかを導きます。

<a id="p4-1"></a>

## 1. 一般の状態の展開

入力レジスタと結果レジスタを合わせた規格化された一般の純粋状態を、計算基底で

$$
|\Phi\rangle=\sum_{x,y}c_{x,y}\,|x\rangle|y\rangle\tag{IV-0}
$$

と展開します（$x=0,\dots,d_A-1$ は入力、$y=0,\dots,d_B-1$ は結果の基底ラベル、$c_{x,y}$ は複素数の係数。$|\Phi\rangle\in\mathcal H_A\otimes\mathcal H_B$）。以下、一般の $x$ について $P_x:=|x\rangle\langle x|\in\mathbb C^{d_A\times d_A}$、$M_x:=P_x\otimes I\in\mathbb C^{d_Ad_B\times d_Ad_B}$ と書きます（$x=x^\ast$ なら Part II・Part III の $P_{x^\ast}$、$M_{x^\ast}$）。

<a id="p4-2"></a>

## 2. 仮定：ボルン則

**物理的仮定（ボルン則）**。規格化された状態を正規直交基底で測ると、各結果の確率は対応する係数の絶対値の2乗です。(IV-0) で全体を計算基底で測れば、結果 $(x,y)$ の確率は $|c_{x,y}|^2$ です。この仮定が与えるのは結果の分布です。測定後の状態はここでは決めません。

<a id="p4-3"></a>

## 3. 入力レジスタだけを測定する場合

全体を測って入力の値だけを読むとき、同じ $x$ に対応する事象 $(x,y)$ は $y$ ごとに排反です。入力だけを測るときには、同じ $x$ を持つすべての基底を一つの結果に対応させます。この直交部分空間の各成分の確率を足すのが、局所測定に対するボルン則です。ここで一致を求めるのは入力の統計だけです。

$$
P(x)=\sum_y|c_{x,y}|^2\tag{IV-1}
$$

<a id="p4-4"></a>

## 4. 成分を取り出す

この節の目標は、$(P_x\otimes I)|\Phi\rangle$ を求めることです。§5 で内積の式を用意し、§6 でそのノルムの2乗が $\sum_y|c_{x,y}|^2$ になることを示します。

Part III §3の計算は、候補$x_i$に限らず一般の基底$|x'\rangle|y\rangle$でも同じです。(III-1) $(A\otimes B)(|u\rangle\otimes|v\rangle)=A|u\rangle\otimes B|v\rangle$ で$P_x\otimes I$を$|x'\rangle\otimes|y\rangle$に作用させ、$P_x|x'\rangle=|x\rangle\langle x|x'\rangle=\delta_{x,x'}|x\rangle$（正規直交性$\langle x|x'\rangle=\delta_{x,x'}$）を使うと、$P_x:=|x\rangle\langle x|$について

$$
(P_x\otimes I)\,|x'\rangle|y\rangle=\big(P_x|x'\rangle\big)\otimes\big(I|y\rangle\big)=\big(\delta_{x,x'}|x\rangle\big)\otimes|y\rangle=\delta_{x,x'}\,|x\rangle|y\rangle
$$

です（最後の等号は、スカラー$\delta_{x,x'}$をテンソル積の外に出しています：Part III §2-cの双線形性）。(III-3) の線形性で$|\Phi\rangle$の和の各項に作用させます：

$$
(P_x\otimes I)|\Phi\rangle=\sum_{x',y}c_{x',y}\,\delta_{x,x'}\,|x\rangle|y\rangle
$$

$\delta_{x,x'}$は$x'=x$のときだけ$1$なので、$x'$についての和は$x'=x$の項だけが残ります：

$$
(P_x\otimes I)|\Phi\rangle=\sum_yc_{x,y}\,|x\rangle|y\rangle\tag{IV-1a}
$$

<a id="p4-5"></a>

## 5. テンソル積の内積

ノルムを計算する準備として、テンソル積同士の内積を求めます：

$$
\big(\langle a|\langle b|\big)\big(|c\rangle|d\rangle\big)=\langle a|c\rangle\,\langle b|d\rangle\tag{IV-2}
$$

**導出**：ブラは、ケットの成分を複素共役にして横に並べたものです。$|a\rangle|b\rangle$の成分は$a_kb_l$なので、そのブラの成分は$a_k^\ast b_l^\ast$です。内積は対応する成分の積の和なので、複素数の積の順序を入れ替えて$a_k^\ast c_k$と$b_l^\ast d_l$をまとめ、分配法則$\big(\sum_ks_k\big)\big(\sum_lt_l\big)=\sum_k\sum_ls_kt_l$を右から左に使うと：

$$
\sum_{k,l}a_k^\ast b_l^\ast\,c_kd_l=\sum_{k,l}\big(a_k^\ast c_k\big)\big(b_l^\ast d_l\big)=\Big(\sum_ka_k^\ast c_k\Big)\Big(\sum_lb_l^\ast d_l\Big)=\langle a|c\rangle\langle b|d\rangle
$$

（$k$と$l$の和が独立に分かれます。）

**数値例**：$|a\rangle=(1,i)^T$、$|b\rangle=(1,1)^T$、$|c\rangle=(1,1)^T$、$|d\rangle=(2,1)^T$ で、複素共役を取る位置を確かめます。右辺は

$$
\langle a|c\rangle=1^\ast\cdot1+i^\ast\cdot1=1-i,\qquad\langle b|d\rangle=1\cdot2+1\cdot1=3,\qquad\langle a|c\rangle\langle b|d\rangle=3-3i
$$

です。左辺は、$|a\rangle|b\rangle=(1,1,i,i)^T$（成分は $a_kb_l$）なので、ブラは各成分を複素共役にした行ベクトル $(1,1,-i,-i)$ で、$|c\rangle|d\rangle=(2,1,2,1)^T$ との内積は

$$
1\cdot2+1\cdot1+(-i)\cdot2+(-i)\cdot1=3-3i
$$

で、一致します。

<a id="p4-6"></a>

## 6. ノルムの2乗を計算する

(IV-1a) の右辺のベクトルを$|w\rangle:=\sum_yc_{x,y}|x\rangle|y\rangle$とおき、ノルムの2乗$\|w\|^2:=\langle w|w\rangle$を計算します。ブラは係数を複素共役にして$\langle w|=\sum_{y}c_{x,y}^\ast\,\langle x|\langle y|$です。2つの和は別々の文字$y,y'$で書きます：

$$
\langle w|w\rangle=\sum_y\sum_{y'}c_{x,y}^\ast\,c_{x,y'}\,\big(\langle x|\langle y|\big)\big(|x\rangle|y'\rangle\big)
$$

(IV-2) $(\langle a|\langle b|)(|c\rangle|d\rangle)=\langle a|c\rangle\langle b|d\rangle$ と正規直交性から$\big(\langle x|\langle y|\big)\big(|x\rangle|y'\rangle\big)=\langle x|x\rangle\langle y|y'\rangle=1\cdot\delta_{y,y'}$なので

$$
\|w\|^2=\sum_y\sum_{y'}c_{x,y}^\ast\,c_{x,y'}\,\delta_{y,y'}
$$

です。各$y$について、$y'$の和は$y'=y$の項だけが残るので：

$$
\big\|(P_x\otimes I)|\Phi\rangle\big\|^2=\sum_yc_{x,y}^\ast c_{x,y}=\sum_y|c_{x,y}|^2\tag{IV-3}
$$

<a id="p4-7"></a>

## 7. 結論

(IV-1) $P(x)=\sum_y|c_{x,y}|^2$ と、(IV-3) $\big\|(P_x\otimes I)|\Phi\rangle\big\|^2=\sum_y|c_{x,y}|^2$ の右辺が同じなので：

$$
\boxed{P(x)=\big\|(P_x\otimes I)|\Phi\rangle\big\|^2}\tag{IV-4}
$$

**取り出した成分のノルムの2乗が、入力レジスタの測定確率です。** 物理の仮定はボルン則（Part IV §2）だけで、それ以外は線形代数から導かれています。

**補足（射影の性質）**。(IV-1a) では、係数のうち入力が $x$ のものだけが残ります。したがって計算基底の順に並べた $M_x$ は実対角行列で、対角成分は $0$ または $1$ です。共役転置しても、各対角成分を二乗しても変わりません。

$$
M_x^\dagger=M_x,\qquad M_x^2=M_x,\qquad M_x^\dagger M_x=M_x.\tag{IV-5}
$$

列ベクトルの各成分を複素共役にして行に並べると、積 $M_x|\Phi\rangle$ のブラは $\langle\Phi|M_x^\dagger$ です。(IV-4) にノルムの定義と (IV-5) を順に使います。

$$
P(x)=\|M_x|\Phi\rangle\|^2=\langle\Phi|M_x^\dagger M_x|\Phi\rangle=\langle\Phi|M_x|\Phi\rangle.\tag{IV-6}
$$


---

<a id="p5"></a>

# Part V：$|\Psi\rangle$に当てはめる

(III-3) の線形性 $M\big(\sum_ic_i|v_i\rangle\big)=\sum_ic_i\,M|v_i\rangle$ で、$M_{x^\ast}$を(I-2) の$|\Psi\rangle$の和の各項に作用させます：

$$
M_{x^\ast}|\Psi\rangle=M_{x^\ast}\Big(\frac1{\sqrt N}\sum_{i=1}^N|x_i\rangle|f(x_i)\rangle\Big)=\frac1{\sqrt N}\sum_{i=1}^NM_{x^\ast}\big(|x_i\rangle|f(x_i)\rangle\big)
$$

各項に(III-2) $M_{x^\ast}\big(|x_i\rangle|f(x_i)\rangle\big)=\delta_{x^\ast,x_i}|x^\ast\rangle|f(x_i)\rangle$ を代入します：

$$
M_{x^\ast}|\Psi\rangle=\frac1{\sqrt N}\sum_{i=1}^N\delta_{x^\ast,x_i}\,|x^\ast\rangle|f(x_i)\rangle
$$

和を書き出すと、

$$
\frac1{\sqrt N}\Big(\delta_{x^\ast,x_1}|x^\ast\rangle|f(x_1)\rangle+\delta_{x^\ast,x_2}|x^\ast\rangle|f(x_2)\rangle+\cdots+\delta_{x^\ast,x_N}|x^\ast\rangle|f(x_N)\rangle\Big)
$$

です。$x_1,\dots,x_N$はすべて異なり、正解$x^\ast$はその中にちょうど1つあるので、$\delta_{x^\ast,x_i}=1$となる$i$はただ1つで、ほかの項はすべて零です。残る項では$x_i=x^\ast$なので$f(x_i)=f(x^\ast)$です：

$$
\boxed{M_{x^\ast}|\Psi\rangle=\frac1{\sqrt N}\,|x^\ast\rangle|f(x^\ast)\rangle}\tag{V-1}
$$

---

<a id="p6"></a>

# Part VI：ノルムの2乗を取る

(IV-4) から、$P(x^\ast)=\|M_{x^\ast}|\Psi\rangle\|^2$です。(V-1) のベクトルのブラは、係数$\frac1{\sqrt N}$を複素共役にしたもの（実数なのでそのまま）を使って$\frac1{\sqrt N}\langle x^\ast|\langle f(x^\ast)|$です：

$$
P(x^\ast)=\frac1{\sqrt N}\cdot\frac1{\sqrt N}\,\big(\langle x^\ast|\langle f(x^\ast)|\big)\big(|x^\ast\rangle|f(x^\ast)\rangle\big)
$$

(IV-2) $(\langle a|\langle b|)(|c\rangle|d\rangle)=\langle a|c\rangle\langle b|d\rangle$ から、括弧の部分は$\langle x^\ast|x^\ast\rangle\,\langle f(x^\ast)|f(x^\ast)\rangle$で、どちらも規格化された基底ベクトルなので$1\cdot1=1$です。したがって：

$$
\boxed{P(x^\ast)=\frac1N}\tag{VI-1}
$$

---

<a id="p7"></a>

# Part VII：一般の入力の場合

入力が均等な重ね合わせでなく

$$
\sum_{i=1}^N\alpha_i|x_i\rangle,\qquad\sum_{i=1}^N|\alpha_i|^2=1
$$

の場合、$U_f$を掛けた後の状態は、$U_f$が線形で$U_f|x_i\rangle|0\cdots0\rangle=|x_i\rangle|f(x_i)\rangle$なので

$$
U_f\Big[\Big(\sum_i\alpha_i|x_i\rangle\Big)\otimes|0\cdots0\rangle\Big]=\sum_i\alpha_i\,U_f|x_i\rangle|0\cdots0\rangle=\sum_i\alpha_i|x_i\rangle|f(x_i)\rangle\tag{VII-1}
$$

です。(VII-1) の右辺に $M_{x^\ast}$ を作用させます。(III-3) で係数を外に出し、(III-2) を代入すると、$x_i=x^\ast$ を満たす唯一の項が残ります。

$$
M_{x^\ast}\sum_i\alpha_i|x_i\rangle|f(x_i)\rangle=\sum_i\alpha_i\,\delta_{x^\ast,x_i}\,|x^\ast\rangle|f(x_i)\rangle=\alpha_{x^\ast}|x^\ast\rangle|f(x^\ast)\rangle\tag{VII-2}
$$

ここで $\alpha_{x^\ast}$ は $x_i=x^\ast$ を満たす $i$ の $\alpha_i$ を表します。(IV-4) に (VII-2) を入れます。ブラの係数は複素共役になり、(IV-2) で内積が分かれます。

$$
P(x^\ast)=\alpha_{x^\ast}^\ast\alpha_{x^\ast}\,\langle x^\ast|x^\ast\rangle\langle f(x^\ast)|f(x^\ast)\rangle=\alpha_{x^\ast}^\ast\alpha_{x^\ast}\cdot1\cdot1
$$

です。つまり：

$$
\boxed{P(x^\ast)=|\alpha_{x^\ast}|^2}\tag{VII-3}
$$

計算前の入力を計算基底で測っても、ボルン則から同じ確率になります。$U_f$ は異なる入力の項を混ぜず、各項の結果レジスタに規格化されたラベルを付けるからです。候補外の入力は展開に現れないので、その確率は $0$ です。均等な場合は $|\alpha_{x^\ast}|^2=|1/\sqrt N|^2=1/N$ となり、(VI-1) と一致します。

この一致は入力の**計算基底**での確率についてです。別の基底で測るときにも一致するか、結果レジスタと相関が生じるかは、零でない振幅にどんなラベルが付くかに関係します。

---

<a id="p8"></a>

# Part VIII：数値例：4候補・正解1個

<!-- part-toc:start -->

**この Part の内容**

- [1. 設定](#p8-1)
- [2. 列ベクトルで書く](#p8-2)
- [3. 射影演算子を行列で書く](#p8-3)
- [4. 状態に作用させる（Part Vの確認）](#p8-4)
- [5. ノルムの2乗（Part VIの確認）](#p8-5)
- [6. ほかの候補](#p8-6)

<!-- part-toc:end -->

<a id="p8-1"></a>

## 1. 設定

候補は$x\in\{00,01,10,11\}$（$N=4$、入力レジスタは2量子ビット）、正解は$x^\ast=11$、関数は正解に印を付ける

$$
f(x)=\begin{cases}1&(x=11)\\0&(x\ne11)\end{cases}\tag{VIII-1}
$$

とします（結果レジスタは1量子ビット）。(I-2) の状態は：

$$
|\Psi\rangle=\tfrac12\big(|00\rangle|0\rangle+|01\rangle|0\rangle+|10\rangle|0\rangle+|11\rangle|1\rangle\big)=\tfrac12\big(|000\rangle+|010\rangle+|100\rangle+|111\rangle\big)\tag{VIII-2}
$$

（最初の2文字が入力、最後の1文字が結果です。）

**記法と次元の宣言**：この例で使う空間・ベクトル・演算子の大きさを、先にまとめます。

| 対象 | 記号 | 空間・大きさ |
|---|---|---|
| 入力レジスタ | $q_A=2$ | $\mathcal H_A=\mathbb C^4$（$d_A=4$）、基底 $\lvert00\rangle,\lvert01\rangle,\lvert10\rangle,\lvert11\rangle$ |
| 結果レジスタ | $q_B=1$ | $\mathcal H_B=\mathbb C^2$（$d_B=2$）、基底 $\lvert0\rangle,\lvert1\rangle$ |
| 全体 | $\mathcal H_A\otimes\mathcal H_B$ | $\mathbb C^8$（$d_Ad_B=8$）、基底 $\lvert000\rangle,\dots,\lvert111\rangle$（2進数の順） |
| 状態 | $\lvert\Psi\rangle$ | $\mathbb C^8$ の列ベクトル（8成分） |
| 射影演算子 | $P_{11}=\lvert11\rangle\langle11\rvert$ | $4\times4$ の行列 |
| 恒等演算子 | $I_2$ | $2\times2$ の単位行列 |
| 測定の演算子 | $M_{11}=P_{11}\otimes I_2$ | $8\times8$ の行列 |

候補の個数は $N=4=d_A$ で、すべての基底が候補です。行列のテンソル積は $(P_{11}\otimes I_2)_{(k,l),(k',l')}=(P_{11})_{kk'}(I_2)_{ll'}$（Part III §2-d）で、行と列の添字 $(k,l)$ は $2k+l$ の順に並べます（$k$ が入力、$l$ が結果）。

<a id="p8-2"></a>

## 2. 列ベクトルで書く

$|\Psi\rangle$ は4つの基底ベクトルの和 $\frac12(|000\rangle+|010\rangle+|100\rangle+|111\rangle)$ なので、**それぞれを8成分の列ベクトルにして足す**だけです。

**基底ベクトルの列ベクトル**：3量子ビットの基底 $|abc\rangle$ は8個あり、ラベルを2進数と読んだ順（$000,001,\dots,111$）に、上から $1,2,\dots,8$ 番目と数えます（$|abc\rangle$ は $4a+2b+c+1$ 番目）。基底ベクトル $|abc\rangle$ は、**その番号の成分だけが $1$ で、ほかの7個が $0$** の列ベクトルです。たとえば $|100\rangle$ は $4\cdot1+0+0+1=5$ 番目なので $(0,0,0,0,1,0,0,0)^T$ です。これは、テンソル積の定義（Part III §2-c）で $|10\rangle\otimes|0\rangle$ を計算した結果とも一致します：

$$
|10\rangle|0\rangle=\begin{pmatrix}0\\0\\1\\0\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}=\begin{pmatrix}0\cdot\binom10\\0\cdot\binom10\\1\cdot\binom10\\0\cdot\binom10\end{pmatrix}=\begin{pmatrix}0\\0\\0\\0\\1\\0\\0\\0\end{pmatrix}
$$

**4つの項を足す**：同じ規則で、$|000\rangle$ は1番目、$|010\rangle$ は3番目、$|100\rangle$ は5番目、$|111\rangle$ は8番目だけが $1$ の列ベクトルです。足し算は成分ごとなので、

$$
|\Psi\rangle=\tfrac12\left[\begin{pmatrix}1\\0\\0\\0\\0\\0\\0\\0\end{pmatrix}+\begin{pmatrix}0\\0\\1\\0\\0\\0\\0\\0\end{pmatrix}+\begin{pmatrix}0\\0\\0\\0\\1\\0\\0\\0\end{pmatrix}+\begin{pmatrix}0\\0\\0\\0\\0\\0\\0\\1\end{pmatrix}\right]=\tfrac12\begin{pmatrix}1\\0\\1\\0\\1\\0\\0\\1\end{pmatrix}
$$

です。成分が $\frac12$ になるのは1, 3, 5, 8番目だけですが、これは「その位置が選ばれた」のではなく、**状態に含まれる4つの基底ベクトルの番号がそうなっているだけ**です（含まれない $|001\rangle,|011\rangle,|101\rangle,|110\rangle$ の位置、つまり2, 4, 6, 7番目は $0$）。

**確認**：成分の2乗の和は $4\cdot\frac14=1$ で、規格化されています。

<a id="p8-3"></a>

## 3. 射影演算子を行列で書く

（この節では、行列の行と列を **1 から**数えます。Part III §2 の組の添字 $(k,l)$ は 0 から数えました。）

**$P_{11}$**：Part IIの定義から、$P_{11}=|11\rangle\langle11|$は、ケット（列ベクトル）とブラ（行ベクトル）の積です。$|11\rangle=(0,0,0,1)^T$ のブラは、成分が実数なので、そのまま横にした$\langle11|=(0,0,0,1)$です。

$$
P_{11}=\begin{pmatrix}0\\0\\0\\1\end{pmatrix}\begin{pmatrix}0&0&0&1\end{pmatrix}=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&0\\0&0&0&1\end{pmatrix}
$$

第$(k,l)$成分は、ケットの第$k$成分とブラの第$l$成分の積で、$k=l=4$のときだけ$1\cdot1=1$、ほかはすべて$0$です。

**$M_{11}=P_{11}\otimes I_2$**：行列のテンソル積は、「$P_{11}$の各成分に、$I_2$の全体を掛けて、並べたブロック行列」です（Part III §2-d）。$P_{11}$は$4\times4$なので、$2\times2$のブロックが$4\times4$個並び、全体は$8\times8$です。第$(k,l)$ブロックは$(P_{11})_{kl}\cdot I_2$です。

$$
M_{11}=\begin{pmatrix}0\cdot I_2&0\cdot I_2&0\cdot I_2&0\cdot I_2\\0\cdot I_2&0\cdot I_2&0\cdot I_2&0\cdot I_2\\0\cdot I_2&0\cdot I_2&0\cdot I_2&0\cdot I_2\\0\cdot I_2&0\cdot I_2&0\cdot I_2&1\cdot I_2\end{pmatrix}
$$

零でないのは、第$(4,4)$ブロックの$1\cdot I_2=\begin{pmatrix}1&0\\0&1\end{pmatrix}$だけです。**第$k$ブロック行は、全体の第$2k-1$行と第$2k$行**にあたり、第$4$ブロック行は7行目と8行目、第$4$ブロック列は7列目と8列目です。したがって、$8\times8$の行列では、7行7列と8行8列の2か所だけが$1$です。

$$
M_{11}=\begin{pmatrix}0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0\\0&0&0&0&0&0&1&0\\0&0&0&0&0&0&0&1\end{pmatrix}
$$

7行7列と8行8列が$1$なのは、**入力レジスタが$11$である基底が、全体の7番目の$|110\rangle$と8番目の$|111\rangle$の2つだから**です（結果レジスタの値が$0$でも$1$でも、入力が$11$なら残す、という意味。$I_2$が「結果レジスタには何もしない」にあたります）。対角行列で、対角成分が$(0,0,0,0,0,0,1,1)$です。

![P11 ⊗ I2 の行列](figures/mp02_block_matrix.png)

*$P_{11}$（$4\times4$）の各成分に $I_2$ を掛けて並べると $M_{11}$（$8\times8$）になる。$P_{11}$ の $(4,4)$ 成分だけが $1$ なので、右下の $2\times2$ のブロックだけが $I_2$ で、ほかはすべて零。図を描くときに、$M_{11}=P_{11}\otimes I_2$ の対角が $(0,0,0,0,0,0,1,1)$ であることを確かめています。*

<a id="p8-4"></a>

## 4. 状態に作用させる（Part Vの確認）

同じ$M_{11}|\Psi\rangle$を、2通りで計算して、一致することを確かめます。

**(a) 行列の積で**：行列とベクトルの積の第$i$成分は、$\sum_jM_{ij}\Psi_j$（$M_{11}$の第$i$行と$|\Psi\rangle$の内積）です。$M_{11}$は対角行列なので、第$i$成分は$M_{ii}\Psi_i$だけになります。$|\Psi\rangle=\tfrac12(1,0,1,0,1,0,0,1)^T$ の各成分に、対角成分$(0,0,0,0,0,0,1,1)$を掛けると：

| 成分$i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $M_{ii}$ | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| $\Psi_i$ | $\frac12$ | 0 | $\frac12$ | 0 | $\frac12$ | 0 | 0 | $\frac12$ |
| $M_{ii}\Psi_i$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | $\frac12$ |

7番目は、$M_{77}=1$ですが$\Psi_7=0$なので$0$です。8番目だけが$1\cdot\frac12=\frac12$です。

$$
M_{11}|\Psi\rangle=\begin{pmatrix}0&0&0&0&0&0&0&\tfrac12\end{pmatrix}^T=\tfrac12|111\rangle
$$

**(b) 各項ごとに**（(III-3) の線形性と(III-2)で）：$|\Psi\rangle$の4つの項に、$M_{11}$を1つずつ作用させます。

$$
M_{11}|\Psi\rangle=\tfrac12\big(M_{11}|00\rangle|0\rangle+M_{11}|01\rangle|0\rangle+M_{11}|10\rangle|0\rangle+M_{11}|11\rangle|1\rangle\big)
$$

(III-2)の$M_{x^\ast}\big(|x_i\rangle|f(x_i)\rangle\big)=\delta_{x^\ast,x_i}|x^\ast\rangle|f(x_i)\rangle$で$x^\ast=11$とすると、各項は、

| 項 | $x_i$ | $\delta_{11,x_i}$ | 結果 |
|---|---|---|---|
| $M_{11}\lvert00\rangle\lvert0\rangle$ | $00$ | $0$ | $0$ |
| $M_{11}\lvert01\rangle\lvert0\rangle$ | $01$ | $0$ | $0$ |
| $M_{11}\lvert10\rangle\lvert0\rangle$ | $10$ | $0$ | $0$ |
| $M_{11}\lvert11\rangle\lvert1\rangle$ | $11$ | $1$ | $\lvert11\rangle\lvert1\rangle=\lvert111\rangle$ |

なので、最初の3項は零、最後の項だけが残ります。

$$
M_{11}|\Psi\rangle=\tfrac12|111\rangle
$$

(a)と(b)は一致しました。また、これは、(V-1) $\frac1{\sqrt N}|x^\ast\rangle|f(x^\ast)\rangle$で、$N=4$、$x^\ast=11$、$f(x^\ast)=1$としたものにもなっています（$\frac1{\sqrt4}=\frac12$、$|x^\ast\rangle|f(x^\ast)\rangle=|11\rangle|1\rangle=|111\rangle$）。

<a id="p8-5"></a>

## 5. ノルムの2乗（Part VIの確認）

$M_{11}|\Psi\rangle=\tfrac12|111\rangle$ のノルムの2乗を、2通りで計算します。

**(a) 成分で**：ベクトル$v=(0,\dots,0,\tfrac12)^T$のノルムの2乗は、成分の絶対値の2乗の和です。0でない成分は8番目の$\frac12$だけなので、

$$
\|v\|^2=\sum_i|v_i|^2=\Big(\tfrac12\Big)^2=\tfrac14
$$

**(b) 内積で**：Part VIと同じく、係数$\frac12$（実数）と基底ベクトルに分けて、

$$
P(11)=\big\|\tfrac12|111\rangle\big\|^2=\tfrac12\cdot\tfrac12\,\langle111|111\rangle=\tfrac14\cdot1=\tfrac14\tag{VIII-3}
$$

です（$\langle111|111\rangle=1$：規格化された基底ベクトルの内積）。(a)と(b)は一致し、(VI-1) の$\frac1N$で$N=4$としたものとも一致します。

<a id="p8-6"></a>

## 6. ほかの候補

(VIII-1) の正解は $11$ に固定し、ほかの入力が出る確率も求めます。入力が$x$の項だけを残す演算子$M_x=P_x\otimes I_2$は、この Part の §3 と同じ作り方で、「入力が$x$である2つの基底の位置が$1$、ほかが$0$」の対角行列です。$|\Psi\rangle$の8個の成分を、**入力が同じもの2個ずつ**（入力$00$は1・2番目、$01$は3・4番目、$10$は5・6番目、$11$は7・8番目）に区切って見ます。

$$
|\Psi\rangle=\tfrac12\big(\underbrace{1,\ 0}_{x=00},\ \underbrace{1,\ 0}_{x=01},\ \underbrace{1,\ 0}_{x=10},\ \underbrace{0,\ 1}_{x=11}\big)^T
$$

各ペアの2つの成分は、結果レジスタが$|0\rangle$か$|1\rangle$か、に対応します（ペアの1つ目が結果$|0\rangle$、2つ目が結果$|1\rangle$）。Part IV §3の(IV-1)$P(x)=\sum_y|c_{x,y}|^2$は、**そのペアの成分の絶対値の2乗の和**です。

| 入力$x$ | 該当する基底 | 係数（結果$y=0$、$y=1$） | 確率$P(x)=\sum_y\lvert c_{x,y}\rvert^2$ |
|---|---|---|---|
| $00$ | $\lvert000\rangle$、$\lvert001\rangle$ | $\tfrac12$、$0$ | $\frac14+0=\tfrac14$ |
| $01$ | $\lvert010\rangle$、$\lvert011\rangle$ | $\tfrac12$、$0$ | $\frac14+0=\tfrac14$ |
| $10$ | $\lvert100\rangle$、$\lvert101\rangle$ | $\tfrac12$、$0$ | $\frac14+0=\tfrac14$ |
| $11$ | $\lvert110\rangle$、$\lvert111\rangle$ | $0$、$\tfrac12$ | $0+\frac14=\tfrac14$ |

$M_x|\Psi\rangle$も、同じペアだけを残したベクトルです。

| 入力 $x$ | $M_{x}\lvert\Psi\rangle$ | ノルムの2乗 |
|---|---|---|
| $00$ | $\tfrac12\lvert000\rangle$（1番目だけ） | $\tfrac14$ |
| $01$ | $\tfrac12\lvert010\rangle$（3番目だけ） | $\tfrac14$ |
| $10$ | $\tfrac12\lvert100\rangle$（5番目だけ） | $\tfrac14$ |
| $11$ | $\tfrac12\lvert111\rangle$（8番目だけ） | $\tfrac14$ |

4つの候補の確率はすべて$\frac14$で、合計は$1$です。**関数の値をすべての候補について計算したにもかかわらず、正解の確率は、ランダムに1つ選ぶのと同じ$\frac14$のまま**です（Part VII）。

![状態の成分と確率](figures/mp03_amplitudes.png)

*左：$|\Psi\rangle$ の8成分（橙は入力が $11$ の基底）。中：$M_{11}|\Psi\rangle=\frac12|111\rangle$（入力が $11$ の成分だけが残る）。右：入力 $x$ の確率はどれも $\frac14=\frac1N$。図を描くときに、成分と確率を本文の式で確かめています。*

**ここまでの結論**　表題の (VI-1) は、均等に準備した候補のうち一つを、関数値の書き込み直後に入力の計算基底で読む確率です。測定後の状態についての仮定は使っていません。

ここからは、一度測った後の話です。得た値を条件にする場合は [Part IX](#p9) へ進みます。同じ測定を繰り返すだけで正解の機会が増えるかは、[Part IX §2](#p9-2) のあとに [付録F](#appF) で調べられます。

---

<a id="p9"></a>

# Part IX：射影測定と条件付き確率

<!-- part-toc:start -->

**この Part の内容**

- [1. 候補を足す場合と基底全体を足す場合](#p9-1)
- [2. 状態更新について何を仮定したか](#p9-2)
- [3. 二つのレジスタを順に測る](#p9-3)

<!-- part-toc:end -->

<a id="p9-1"></a>

## 1. 候補を足す場合と基底全体を足す場合

(VIII-3) の $1/4$ は、測る前に計算した確率です。ここでは実際に入力が $11$ だった試行だけを選び、続けて結果レジスタを測ります。その前に、何を一つの結果として数えるかを定めます。

この Part で $x$ は入力、$y$ は結果の計算基底のラベル全体を動きます。候補集合 $S$ は Part I と同じです。$X,Y$ は各測定で読む値です。入力が $x$ の成分を残す $M_x$ を基底 $|u\rangle|v\rangle$ に掛けると、(IV-1a) から $u=x$ のときだけ元のベクトルが残ります。二度選べば異なる入力を同時に残せません。全部の $x$ について足すと各基底が一度だけ残ります。行列は各基底への作用で決まるので、

$$
M_x M_{x'}=\delta_{xx'}M_x,\qquad
\sum_{x=0}^{d_A-1}M_x=I_{d_A d_B}.\tag{IX-1}
$$

(IV-5) の自己共役性と合わせて、このような直交射影の族を射影測定の結果に対応させます。(IV-6) の和では、内積の線形性で和を中に入れ、(IX-1) と規格化を使えます。

$$
\sum_x P(X=x)
=\langle\Phi|\Big(\sum_x M_x\Big)|\Phi\rangle
=\langle\Phi|\Phi\rangle=1.\tag{IX-2}
$$

一方、候補集合 $S$ だけについて和を取ると、$u\notin S$ の基底は零に移ります。たとえば $S=\{00,01,11\}$ なら、$|10\rangle|0\rangle$ に対する和の作用は零です。この和は恒等演算子ではありません。候補だけで準備した (I-2) に作用させると元に戻るので、その状態に限れば候補の確率だけで和が $1$ になります。任意の状態で結果を尽くすには、候補外をまとめた射影 $I-\sum_{x\in S}M_x$ も加えます。

<a id="p9-2"></a>

## 2. 状態更新について何を仮定したか

**物理的仮定（リューダースの射影仮説）**。入力だけを測ります。ここでは、装置が $x$ だけを表示するという条件に、次の状態更新の仮定を加えます。結果が $x$ なら、ほかの入力の成分を取り除き、同じ $x$ に属する各 $y$ の振幅の比を位相も含めて保ちます。つまり、測定後の状態ベクトルは $M_x|\Phi\rangle$ に比例すると仮定します。

(IV-4) から射影したベクトルのノルムは $\sqrt{P(X=x)}$ です。$P(X=x)>0$ のときに限り、このノルムで割れます。状態ベクトルに共通の位相 $e^{i\theta}$ を掛けても、任意の基底で各係数の絶対値は $|e^{i\theta}|=1$ 倍です。そこで、比例定数を正の実数に選びます。

$$
|\Phi_x\rangle=\frac{M_x|\Phi\rangle}{\sqrt{P(X=x)}}.\tag{IX-3}
$$

規格化は分母を決めます。射影した方向を採用すること自体はボルン則から出ません。確率が零なら分子も零で、向きは決まりません。以下、条件付き状態は正の確率の結果だけに使います。

状態を変える操作を挟まず、同じ測定をもう一度行います。2回目の結果を $x'$ とします。(IX-3) を代入し、(IX-1) で射影の積を置き換えると、

$$
M_{x'}|\Phi_x\rangle
=\frac{M_{x'}M_x|\Phi\rangle}{\sqrt{P(X=x)}}
=\delta_{x'x}\frac{M_x|\Phi\rangle}{\sqrt{P(X=x)}}
=\delta_{x'x}|\Phi_x\rangle .\tag{IX-3a}
$$

右辺のノルムの2乗は $x'=x$ で $1$、ほかでは $0$ です。このように、直後に同じ測定をすれば最初の結果が確率 $1$ で得られることを、ここでは**再現性**と呼びます。

<a id="p9-3"></a>

## 3. 二つのレジスタを順に測る

結果側の射影を $R_y=I_{d_A}\otimes|y\rangle\langle y|$ とします。$M_x$ は行 $x$、$R_y$ は列 $y$ だけを残すので順序によらず、(IV-0) から

$$
R_y M_x|\Phi\rangle=M_xR_y|\Phi\rangle=c_{x,y}|x\rangle|y\rangle.\tag{IX-4}
$$

(IX-3) に $R_y$ を掛け、(IX-4) と基底の規格化を使うと、

$$
P(Y=y\mid X=x)=\|R_y|\Phi_x\rangle\|^2
=\frac{|c_{x,y}|^2}{P(X=x)}.\tag{IX-5}
$$

両辺に $P(X=x)$ を掛けると、左辺は条件付き確率の定義から同時確率です。$P(X=x)=0$ なら (IV-1) は非負の和なので各 $c_{x,y}=0$、また同時事象は $\{X=x\}$ に含まれるので同時確率も零です。どちらの場合にも同時確率は $|c_{x,y}|^2$ です。順序を逆にすると分母だけが $\sum_u|c_{u,y}|^2$ に変わります。これが零の列にも条件付けません。

(VIII-2) の4項では、$X=11$ を得た試行で $Y=1$ となる確率は $(1/4)/(1/4)=1$ です。先に $Y=0$ を得た試行で $X=00$ となる確率は $(1/4)/(3/4)=1/3$ です。$Y=0$ に対応する射影は3項を残すので、規格化後の各振幅は $(1/2)/\sqrt{3/4}=1/\sqrt3$ です。

**分母にする試行はどれか**　同じ4項で、今度は入力が $11$ になる確率を見ます。各項の振幅は $1/2$ なので、(IX-4) で残る組の同時確率は $1/4$、ほかは零です。

![4候補の同時確率。入力11の行と結果1の列を強調](figures/mp29_joint_condition.png)

全試行では $X=11$ の行を足します。$Y=1$ を得た試行に限ると、(IX-5) で二つのレジスタの役割を入れ替え、同じ行と列の交わりを列の和で割ります。

$$
P(X=11)=0+\frac14=\frac14,\qquad
P(X=11\mid Y=1)=\frac{1/4}{1/4}=1 .\tag{IX-6}
$$

条件を満たす試行が全体の $1/4$ です。選んだ試行の中で必ず正解しても、最初の正解確率は $1/4$ のままです。列の和が零なら、その列では割り算をしません。

---

<a id="p10"></a>

# Part X：測定記録を捨てたときの密度行列

<!-- part-toc:start -->

**この Part の内容**

- [1. 確率を平均する](#p10-1)
- [2. 未測定と、測って記録を捨てた状態](#p10-2)
- [3. 干渉が見える基底](#p10-3)
- [4. 測定確率からどこまで行列を決められるか](#p10-4)

<!-- part-toc:end -->

<a id="p10-1"></a>

## 1. 確率を平均する

この Part では、有限次元の系を準備する方法を有限個考えます。方法 $j$ を確率 $w_j$ で選び、規格化された $|\psi_j\rangle$ に準備します。$w_j>0$、$\sum_jw_j=1$ とし、準備の記録 $j$ を次の測定に使いません。次の測定で単位ベクトル $|b\rangle$ に対応する結果の確率は、全確率の公式とボルン則から

$$
\begin{aligned}
p_b&=\sum_j w_j|\langle b|\psi_j\rangle|^2\\
&=\sum_j w_j\langle b|\psi_j\rangle\langle\psi_j|b\rangle\\
&=\langle b|\Big(\sum_j w_j|\psi_j\rangle\langle\psi_j|\Big)|b\rangle .
\end{aligned}\tag{X-1}
$$

2行目で複素共役をブラとケットの交換に書き換え、3行目で共通のブラとケットを外に出しました。括弧内の行列を密度行列 $\rho$ と呼びます。各項は自己共役で、任意の列 $v$ に対して $v^\dagger\rho v=\sum_jw_j|\langle\psi_j|v\rangle|^2\ge0$ です。

行列の対角成分の和をトレースと呼びます。正規直交基底 $|k\rangle$ で外積の対角成分を足すと、

$$
\operatorname{tr}(|u\rangle\langle v|)
=\sum_k\langle k|u\rangle\langle v|k\rangle
=\sum_k v_k^\ast u_k=\langle v|u\rangle .\tag{X-1a}
$$

各項に (X-1a) を使うと、規格化と重みの和から

$$
\operatorname{tr}\rho
=\sum_j w_j\langle\psi_j|\psi_j\rangle
=\sum_j w_j=1 .
$$

また、$|u\rangle=\rho|b\rangle$、$|v\rangle=|b\rangle$ と置くと (X-1) の確率をトレースで書けます。

$$
p_b=\langle b|\rho|b\rangle=\operatorname{tr}(\rho|b\rangle\langle b|).\tag{X-1b}
$$

<a id="p10-2"></a>

## 2. 未測定と、測って記録を捨てた状態

(IX-3) の測定をした後に $x$ を使わないとします。初期状態を $\rho=|\Phi\rangle\langle\Phi|$ と書きます。(X-1) の括弧に各結果の確率と条件付き状態を入れると、

$$
\begin{aligned}
\rho'&=\sum_{x:P(X=x)>0}P(X=x)|\Phi_x\rangle\langle\Phi_x|\\
&=\sum_{x:P(X=x)>0}M_x|\Phi\rangle\langle\Phi|M_x^\dagger
=\sum_x M_x\rho M_x .
\end{aligned}\tag{X-2}
$$

分母の平方根が二つ掛かって重みと消えます。最後は (IV-5) を使い、$M_x|\Phi\rangle=0$ となる零行列の項を補いました。初期状態をいくつかの方法で準備した場合も、各準備に適用して重み付きの和を取れば、分配法則で同じ式になります。

1量子ビットで $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ を用意します。計算基底の二つの射影は、左右から掛けるとそれぞれ左上または右下の成分だけを残します。

$$
\rho=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
\rho'=\frac12\begin{pmatrix}1&0\\0&1\end{pmatrix}.\tag{X-3}
$$

$\rho'$ の2列は独立です。一つの状態ベクトルの外積の各列はそのベクトルの数倍なので、$\rho'$ を一つの状態ベクトルの外積で表せません。このような状態を**混合状態**と呼びます。計算基底での確率はどちらも半々ですが、$|+\rangle$ への射影の確率は、$\rho|+\rangle=|+\rangle$ と $\rho'|+\rangle=|+\rangle/2$ から、それぞれ $1$ と $1/2$ です。

<a id="p10-3"></a>

## 3. 干渉が見える基底

この節では $\rho_{01}=\langle0|\rho|1\rangle$ とします。実数 $\theta$ に対し $|b_\theta\rangle=(|0\rangle+e^{i\theta}|1\rangle)/\sqrt2$ を用います。$\theta$ に $\pi$ を足したベクトルと内積を取ると $(1-1)/2=0$ なので、この二つを測定基底にできます。(X-1) の行列積を展開すると、

$$
p_{b_\theta}
=\frac{\rho_{00}+\rho_{11}+e^{i\theta}\rho_{01}+e^{-i\theta}\rho_{10}}2
=\frac12+\operatorname{Re}(e^{i\theta}\rho_{01}).\tag{X-4}
$$

対角和が $1$ で、最後の2項が複素共役だからです。たとえば $(|0\rangle+i|1\rangle)/\sqrt2$ では $\rho_{01}=-i/2$ です。

| $\theta$ | $e^{i\theta}\rho_{01}$ | 未測定の確率 | 計算基底で測って記録を捨てた後 |
|---|---|---|---|
| $0$ | $-i/2$ | $1/2$ | $1/2$ |
| $\pi/2$ | $1/2$ | $1$ | $1/2$ |
| $-\pi/2$ | $-1/2$ | $0$ | $1/2$ |

非対角成分が零でなくても、実部だけを読む $\theta=0$ では差が出ません。どの基底での非対角成分を、どの測定で読むかを指定する必要があります。

<a id="p10-4"></a>

## 4. 測定確率からどこまで行列を決められるか

今度は有限次元の系の密度行列を、いくつかの測定の確率から求めます。毎回同じ方法で新たに準備した系を使います。計算基底で測れば (X-1b) から対角成分 $\rho_{jj}$ が分かります。1次元ならこれで全部です。

2次元以上では、異なる二つの基底ラベル $j,k$ を選びます。この節では $|b_\theta\rangle$ をこの2本の重ね合わせとします。

$$
|b_\theta\rangle=\frac{|j\rangle+e^{i\theta}|k\rangle}{\sqrt2}.
$$

$|b_{\theta+\pi}\rangle$ と組にして元の2本と置き換えれば、ほかの基底ベクトルとは直交したままです。(X-4) と同じ展開を使います。3次元以上では、選んだ2本に対応する対角成分の和が $1$ 未満のこともあります。その2成分の寄与を引くと、

$$
\begin{aligned}
p_{b_\theta}-\frac{\rho_{jj}+\rho_{kk}}2
&=\frac{e^{i\theta}\rho_{jk}+e^{-i\theta}\rho_{kj}}2\\
&=\operatorname{Re}(e^{i\theta}\rho_{jk})
=\begin{cases}
\operatorname{Re}\rho_{jk}&(\theta=0),\\
-\operatorname{Im}\rho_{jk}&(\theta=\pi/2).
\end{cases}
\end{aligned}\tag{X-5}
$$

最後の負号は $i(a+ib)=-b+ia$ から来ます。これで $\rho_{jk}$ の実部と虚部が分かり、反対側の成分は $\rho_{kj}=\rho_{jk}^\ast$ です。すべての組について同じことをすれば、これらの測定確率を再現する密度行列は一つに決まります。ここで考えたのは確率そのもので、有限回の実験で得る相対度数にはばらつきがあります。

一方、準備の仕方までは決まりません。$|-\rangle=(|0\rangle-|1\rangle)/\sqrt2$ とします。$|+\rangle$ と $|-\rangle$ の外積は、足すと非対角成分だけが打ち消し合います。

$$
\frac{|+\rangle\langle+|+|-\rangle\langle-|}{2}
=\frac14\left[
\begin{pmatrix}1&1\\1&1\end{pmatrix}
+\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\right]
=\frac{I_2}{2}
=\frac{|0\rangle\langle0|+|1\rangle\langle1|}{2}.\tag{X-6}
$$

したがって、どちらの組を半々に選んでも、準備の記録を使わずに系だけを測ると (X-1b) が同じ確率を与えます。

---

<a id="p11"></a>

# Part XI：積状態、エンタングルメント、部分トレース

<!-- part-toc:start -->

**この Part の内容**

- [1. 片方だけの測定を再現する行列](#p11-1)
- [2. 積状態になるための必要十分条件](#p11-2)
- [3. 結果を読んでから忘れる場合](#p11-3)
- [4. 同じ結果を与える入力をまとめる](#p11-4)
- [5. 入力を準備した方向で測り直す](#p11-5)

<!-- part-toc:end -->

<a id="p11-1"></a>

## 1. 片方だけの測定を再現する行列

(IV-0) の係数を $d_A\times d_B$ 行列 $C=(c_{x,y})$ に並べます。入力側の単位ベクトル $|b\rangle$ の成分を $b_x$ とし、結果側は計算基底で考えます。振幅 $\langle b|\langle y|\Phi\rangle=\sum_x b_x^\ast c_{x,y}$ の絶対値の2乗を $y$ について足すと、

$$
\begin{aligned}
p_b&=\sum_y\Big(\sum_x b_x^\ast c_{x,y}\Big)
                  \Big(\sum_{x'}c_{x',y}^\ast b_{x'}\Big)\\
&=\sum_{x,x'}b_x^\ast\Big(\sum_y c_{x,y}c_{x',y}^\ast\Big)b_{x'}
=\langle b|CC^\dagger|b\rangle .
\end{aligned}\tag{XI-1}
$$

有限和を並べ替え、$(C^\dagger)_{y,x'}=c_{x',y}^\ast$ を使いました。括弧内は全体の密度行列 $\rho_{AB}$ の行 $(x,y)$、列 $(x',y)$ の成分を $y$ について足したものです。この操作を $B$ についての部分トレースと定義します。

$$
(\rho_A)_{x,x'}:=(\operatorname{Tr}_B\rho_{AB})_{x,x'}
=\sum_y\langle x,y|\rho_{AB}|x',y\rangle .\tag{XI-2}
$$

ここで $|x,y\rangle=|x\rangle|y\rangle$ です。混合状態にも (X-1) の重み付き和で (XI-2) を適用できます。$B$ の別の正規直交基底 $|z_j\rangle=\sum_y U_{yj}|y\rangle$ を使うと、成分 $(x,y),(x',y')$ に掛かる係数は $\sum_j U_{yj}^\ast U_{y'j}=(UU^\dagger)_{y',y}=\delta_{y',y}$ です。したがって和は変わりません。

<a id="p11-2"></a>

## 2. 積状態になるための必要十分条件

(VII-1) の状態に戻ります。この節では Part I と同じ候補集合 $S$ を使い、候補外にも $f$ を任意に延長します。候補 $x_i$ では $a_{x_i}=\alpha_i$、候補外では $a_x=0$ と書き、$T=\{x:a_x\ne0\}$ を振幅の台とします。規格化から $T$ は空ではありません。各行には $c_{x,y}=a_x\delta_{y,f(x)}$ が入ります。(XI-1) の内側の和には $y=f(x)=f(x')$ のときだけ寄与があるので、

$$
(\rho_A)_{x,x'}=a_xa_{x'}^\ast\,\delta_{f(x),f(x')}.\tag{XI-3}
$$

対角成分は $|a_x|^2$ です。異なる入力 $x,x'\in T$ では、同じラベルなら非対角成分が残り、違うラベルなら消えます。どちらかが $T$ の外ならラベルによらず零です。

**十分性**。$T$ 上で $f$ が一定値 $y_0$ を取れば、零の項を除いて共通因子をくくれます。

$$
|\Psi\rangle=\Big(\sum_{x\in T}a_x|x\rangle\Big)\otimes|y_0\rangle .\tag{XI-4}
$$

**必要性**。積状態 $|u\rangle\otimes|v\rangle$ なら $c_{x,y}=u_xv_y$ なので、零でない行はすべて同じ行ベクトルの数倍です。$T$ の2点で $f$ が違えば、零でない成分の列が異なるため、その2行は比例しません。よって積状態なら $T$ 上で $f$ は一定です。これは全体が純粋で、異なるラベルを直交する基底に記録するという設定での判定です。

たとえば $S=\{00,01,11\}$、$a_{00}=1/\sqrt2$、$a_{11}=i/\sqrt2$、ほかは零とします。$f(00)=f(11)=0$、$f(01)=1$ でも (XI-4) が成り立ちます。$f(11)$ だけを $1$ に変えると積状態でなくなり、$(\rho_A)_{00,11}$ は $-i/2$ から $0$ に変わります。候補の数も計算基底での入力確率も同じです。

<a id="p11-3"></a>

## 3. 結果を読んでから忘れる場合

結果レジスタを計算基底で測って記録を捨てると、(X-2) の $M_x$ を $R_y$ に換えた和になります。成分 $(x,v),(x',v')$ に掛かる係数は $\sum_y\delta_{v,y}\delta_{v',y}=\delta_{v,v'}$ です。(XI-2) が使うのは $v=v'$ の成分だけなので、入力の縮約密度行列は変わりません。結果を選んだ試行だけを見る (IX-5) とは標本の取り方が違います。

<a id="p11-4"></a>

## 4. 同じ結果を与える入力をまとめる

ここからは (VII-1) に限ります。(XI-3) で使った振幅 $a_x$ とその台 $T$ を使い、結果レジスタの値 $y$ ごとに入力を分けます。$T_y=\{x\in T:f(x)=y\}$ とします。結果側を計算基底で測る確率を $p_y$ と書きます。$R_y$ は $T_y$ の項だけを残し、異なる入力の基底は直交するので、

$$
R_y|\Psi\rangle=\Big(\sum_{x\in T_y}a_x|x\rangle\Big)\otimes|y\rangle,
\qquad p_y=\|R_y|\Psi\rangle\|^2=\sum_{x\in T_y}|a_x|^2.\tag{XI-5}
$$

空の $T_y$ では $p_y=0$ です。空でなければ、台の定義から各項が正なので $p_y>0$ です。後者だけについて、(IX-3) を結果レジスタに適用した後の入力の状態ベクトルを

$$
|u_y\rangle=\frac{1}{\sqrt{p_y}}\sum_{x\in T_y}a_x|x\rangle\qquad(p_y>0)\tag{XI-6}
$$

と書きます。ノルムの2乗は (XI-5) より $p_y/p_y=1$ です。異なる結果 $y,z$ では $T_y\cap T_z=\varnothing$ なので、$\langle u_y|u_z\rangle$ の和に同じ入力どうしの項がなく、内積は零です。

入力 $x\in T$ はちょうど一つの $T_y$ に入ります。従って (VII-1) を $y$ ごとにまとめ、(XI-6) の分母を戻すと、

$$
|\Psi\rangle
=\sum_{y:p_y>0}\Big(\sum_{x\in T_y}a_x|x\rangle\Big)\otimes|y\rangle
=\sum_{y:p_y>0}\sqrt{p_y}\,|u_y\rangle\otimes|y\rangle .\tag{XI-7}
$$

両レジスタでそれぞれ正規直交する組を用い、同じ添字の組を非負の係数で足すこの形を、純粋状態の**シュミット分解**と呼びます。この場合の正のシュミット係数は $\sqrt{p_y}$ です。一般の状態で、結果の計算基底がこの分解に使えるとは限りません。例えば $|+\rangle|+\rangle$ は積状態ですが、右のレジスタの計算基底の確率はどちらも $1/2$ です。二つの結果で左のベクトルはともに $|+\rangle$ となり、直交しません。

(XI-7) の外積を取ると、$y,z$ の項の結果側は $|y\rangle\langle z|$ です。(X-1a) でそのトレースは $\delta_{zy}$ です。(XI-2) に従ってこの部分のトレースを取ると、重みは $\sqrt{p_y}\sqrt{p_y}=p_y$ となり、

$$
\rho_A=\sum_{y:p_y>0}p_y|u_y\rangle\langle u_y|.\tag{XI-8}
$$

これは (XI-6) の条件付き状態を、結果を読まずに平均した式でもあります。

<a id="p11-5"></a>

## 5. 入力を準備した方向で測り直す

(VII-3) で変わらなかったのは入力を計算基底で測る確率でした。そこで、$U_f$ を掛ける前の入力を $|a\rangle=\sum_x a_x|x\rangle$ とし、今度は $|a\rangle$ への射影を測ります。準備した直後なら、この結果の確率は $|\langle a|a\rangle|^2=1$ です。

$U_f$ を掛けた後は、結果レジスタを使わずに入力だけを測ります。$p_y>0$ について (XI-6) の内積を取り、正規直交性と (XI-5) を使うと、

$$
\langle a|u_y\rangle
=\frac1{\sqrt{p_y}}\sum_{x\in T_y}a_x^\ast a_x
=\frac{p_y}{\sqrt{p_y}}=\sqrt{p_y}.
$$

従って (X-1b) と (XI-8) から

$$
\langle a|\rho_A|a\rangle
=\sum_{y:p_y>0}p_y|\langle a|u_y\rangle|^2
=\sum_y p_y^2 .\tag{XI-9}
$$

最後に確率零の項を足しました。この値を $1$ と比べます。$\sum_y p_y=1$ を二乗し、異なるラベルを小さい順に組にすると、

$$
1-\sum_y p_y^2
=\left(\sum_y p_y\right)^2-\sum_y p_y^2
=2\sum_{y<z}p_y p_z .\tag{XI-10}
$$

右辺が零になるのは、正の確率を持つラベルが一つのときに限ります。これは (XI-4) の積状態の条件です。(XI-8) を二乗すると $\langle u_y|u_z\rangle=\delta_{yz}$ で対角の項だけが残り、(X-1a) から $\operatorname{tr}(\rho_A^2)=\sum_y p_y^2$ です。密度行列の二乗のトレースを**純度**と呼びます。この設定では (XI-9) が $\rho_A$ の純度とも一致します。

**候補の外でだけ値が違う例**。入力は2量子ビット、結果は1量子ビットとし、$f(00)=f(01)=f(11)=1$、$f(10)=0$ とします。$S=\{00,01,11\}$ の3候補に同じ振幅を割り当てると、(XI-7) で $p_1=1$ なので

$$
|\Psi\rangle
=\frac{|00\rangle+|01\rangle+|11\rangle}{\sqrt3}\otimes|1\rangle .\tag{XI-11}
$$

全入力で見れば $f$ は定数ではありません。それでも $T=S$ 上では一定です。次に候補だけを変え、4入力をすべて使う場合と比べます。

| 入力の準備 | $(p_0,p_1)$ | 正のシュミット係数 | (XI-9) の確率 |
|---|---|---|---|
| 3候補の均等な重ね合わせ | $(0,1)$ | $1$ | $1$ |
| 全4入力の均等な重ね合わせ | $(1/4,3/4)$ | $1/2,\sqrt3/2$ | $(1/4)^2+(3/4)^2=5/8$ |

各行で $|a\rangle$ はその行で準備した入力です。Part VIII の関数は値の割り当てが異なりますが、4入力を1個と3個に分けるので、同じく確率は $5/8$ です。

**非対角成分が効く測り方**　(VIII-1) の $f$ に戻ります。今度は $00,01,10$ が同じ値 $0$ を取り、$11$ だけが $1$ を取ります。各振幅は $1/2$ なので、(XI-3) では関数値が一致する行と列の組だけに $(1/2)(1/2)=1/4$ が残ります。

![入力の密度行列。対角の4成分と、同じ関数値から残る非対角の6成分](figures/mp30_reduced_input.png)

計算基底では、(X-1b) で各基底ベクトルを左右から掛けると対角成分が一つずつ選ばれます。準備した方向では、左右の係数がどれも $1/2$ なので、全成分の和に $1/4$ が掛かります。行と列の添字は4入力全体を動きます。

$$
\begin{aligned}
|a\rangle&=\frac12\sum_x|x\rangle,\\
\langle a|\rho_A|a\rangle
&=\frac14\sum_{x,x'}(\rho_A)_{x,x'}
=\frac14\left(4\cdot\frac14+6\cdot\frac14\right)=\frac58 .
\end{aligned}\tag{XI-12}
$$

対角の4成分から $1/4$、ほかの6成分から $3/8$ が来ます。和は (XI-9) で得た $(3/4)^2+(1/4)^2$ と一致します。二つの測り方を一つの系に続けて行うときは、[付録G](#appG) で順序を比べます。

---

<a id="p12"></a>

# Part XII：POVM で決まる確率と、装置ごとに異なる状態更新

<!-- part-toc:start -->

**この Part の内容**

- [1. 結果を出す行列と効果](#p12-1)
  - [1-a. POVM から測定演算子を一組作る](#p12-1a)
- [2. 状態更新に残る情報](#p12-2)
- [3. 同じ POVM を持つ二つの装置](#p12-3)
- [4. 再現性を要求すると、状態はどこまで決まるか](#p12-4)
- [5. 同じ結果を再現する三つの装置](#p12-5)
- [6. 射影でない効果でも、同じ結果を再現できるか](#p12-6)
  - [6-a. 測定後のベクトルが入る場所](#p12-6a)
  - [6-b. 効果だけが与えられたときの存在条件](#p12-6b)
  - [6-c. 3次元で、同じ効果のまま再現性を変える](#p12-6c)
  - [6-d. 一つの表示につき行列が一つの場合](#p12-6d)

<!-- part-toc:end -->

<a id="p12-1"></a>

## 1. 結果を出す行列と効果

ここから Part XIV までは系を $\mathbb C^d$ とし、結果 $m$ と、同じ結果の中で区別しない記録 $\alpha$ の組は有限個とします。各組に $d\times d$ 行列 $K_{m\alpha}$ を対応させます。

**測定のモデル**。純粋状態 $|\psi\rangle$ に対し、細かい記録 $(m,\alpha)$ の確率を $\|K_{m\alpha}|\psi\rangle\|^2$、その確率が正なら規格化後のベクトルを条件付き状態とします。どの規格化された入力でも確率の和が $1$ になる条件を調べます。各ノルムを内積に直すと、和は次の形です。

$$
\sum_{m,\alpha}\|K_{m\alpha}|\psi\rangle\|^2
=\langle\psi|\Big(\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}\Big)|\psi\rangle .
$$

括弧内は自己共役です。右辺がすべての単位ベクトルで $1$ になるとします。計算基底を入れると対角成分はすべて $1$ です。(X-5) の展開は自己共役性だけで使えます。2本ずつ重ね合わせると左辺の差に当たる量は $1-(1+1)/2=0$ なので、すべての非対角成分の実部と虚部が零です。逆に括弧内が単位行列なら、右辺は規格化から $1$ です。従って、次の等式が必要十分な条件です。

$$
\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}=I_d.\tag{XII-1}
$$

ここで $m$ を一つ固定します。$\alpha$ を読まないので、排反な記録の確率を足します。

$$
p_m=\sum_\alpha\langle\psi|K_{m\alpha}^\dagger K_{m\alpha}|\psi\rangle
=\langle\psi|E_m|\psi\rangle,\qquad
E_m:=\sum_\alpha K_{m\alpha}^\dagger K_{m\alpha}.\tag{XII-2}
$$

各 $E_m$ は自己共役で、任意の $v$ に対し $v^\dagger E_m v=\sum_\alpha\|K_{m\alpha}v\|^2\ge0$ です。この性質を半正定値といいます。(XII-1) から $\sum_m E_m=I_d$ なので $\sum_m p_m=\langle\psi|\psi\rangle=1$ です。半正定値で和が恒等演算子となる族を有限結果の **POVM**（正作用素値測度）、その各要素を効果と呼びます。

<a id="p12-1a"></a>

### 1-a. POVM から測定演算子を一組作る

逆方向を確かめます。半正定値で和が $I_d$ の行列 $E_m$ が与えられたとき、(XII-2) を満たす測定演算子を作れるでしょうか。各結果につき1個の行列で実現するには、効果を一つずつ $E=K^\dagger K$ の形に書ければ十分です。そうすれば (XII-1) が自動的に成り立ちます。

**1. 第1成分を分ける**。$d=1$ なら $E=(a)$、$a\ge0$ に対して $K=(\sqrt a)$ です。$d\ge2$ では列ベクトルを $v=\begin{pmatrix}z\\y\end{pmatrix}$ と書き、$z\in\mathbb C$ と $y\in\mathbb C^{d-1}$ に分けます。自己共役性から、$E$ の右上は左下の列 $b$ の共役転置で、右下の $(d-1)\times(d-1)$ 行列 $B$ も自己共役です。$z=1$、$y=0$ の列で調べると、第1対角成分 $a$ は非負です。

$$
E=\begin{pmatrix}a&b^\dagger\\b&B\end{pmatrix},\qquad
v^\dagger Ev=a|z|^2+z^\ast b^\dagger y+y^\dagger b z+y^\dagger By\ge0 .\tag{XII-2a}
$$

**2. $a>0$ のとき**。最初の3項を絶対値の2乗にまとめます。$|b^\dagger y|^2=y^\dagger b b^\dagger y$ なので、平方を作るために足した分を引くと

$$
v^\dagger Ev=
\left|\sqrt a\,z+\frac{b^\dagger y}{\sqrt a}\right|^2
+y^\dagger\left(B-\frac{bb^\dagger}{a}\right)y .\tag{XII-2b}
$$

任意の $y$ について $z=-b^\dagger y/a$ と選べば第1項は零です。(XII-2a) から第2項は非負なので、自己共役行列 $B-bb^\dagger/a$ は半正定値です。次元が一つ小さい行列で因数分解ができると仮定し、$L^\dagger L=B-bb^\dagger/a$ を満たす $(d-1)\times(d-1)$ 行列 $L$ を取ります。

列 $v$ を、(XII-2b) の絶対値の中身と $Ly$ を縦に並べた列に送る行列を $K$ とします。下の $0$ は $d-1$ 成分の列です。ブロックごとに積を取れば

$$
K=\begin{pmatrix}\sqrt a&b^\dagger/\sqrt a\\0&L\end{pmatrix},\qquad
K^\dagger K=\begin{pmatrix}
a&b^\dagger\\b&bb^\dagger/a+L^\dagger L
\end{pmatrix}=E .\tag{XII-2c}
$$

**3. $a=0$ のとき**。ここで $a$ で割ることはできません。もし $b\ne0$ なら $y=b$、$z=-t$（$t>0$ は実数）とします。(XII-2a) の二次形式は $-2t\|b\|^2+b^\dagger Bb$ となり、$t$ を十分大きくすると負になります。したがって $b=0$ です。$z=0$ で調べれば $B$ は半正定値です。$L^\dagger L=B$ として、第1行と第1列をすべて零にした $K=\begin{pmatrix}0&0\\0&L\end{pmatrix}$ を取れば $K^\dagger K=E$ です。これで次元についての帰納法が完了しました。

対角成分だけで判定できない例もあります。$E=\begin{pmatrix}0&-i\\i&1\end{pmatrix}$ は二つの対角成分がともに非負ですが、$v=\begin{pmatrix}i\\1\end{pmatrix}$ とすると $Ev=\begin{pmatrix}-i\\0\end{pmatrix}$ で $v^\dagger Ev=-1$ です。この行列は効果になりません。

**複素成分のある2結果の例**。この例では $m=+1,-1$、$0\le\eta\le1$ とします。次の $E_m$ では $a=1/2$、$b=mi\eta/2$、$B=(1/2)$ です。(XII-2b) の右下の成分が $1/2-\eta^2/2$ になるので、(XII-2c) の手順で

$$
E_m=\frac12\begin{pmatrix}1&-mi\eta\\mi\eta&1\end{pmatrix},\qquad
K_m=\frac1{\sqrt2}\begin{pmatrix}1&-mi\eta\\0&\sqrt{1-\eta^2}\end{pmatrix} .\tag{XII-2d}
$$

$K_m^\dagger K_m$ の右下は $(\eta^2+1-\eta^2)/2=1/2$ で、他の成分も $E_m$ と一致します。これで各 $E_m$ の半正定値性も確認できました。二つを足すと非対角成分が消えて $I_2$ です。$\eta=0$ ではどの入力でも両結果の確率は $1/2$、$\eta=1$ では第2行が零になります。後者で $|0\rangle$ を入れるとどちらの結果でも $K_m|0\rangle=|0\rangle/\sqrt2$ です。こうして確率を実現する方法を一つ得ました。

<a id="p12-2"></a>

## 2. 状態更新に残る情報

純粋入力に対して、結果 $m$ を得た中での記録 $\alpha$ の割合は、細かい確率を $p_m>0$ で割ったものです。(X-2) と同じく、各外積の規格化因子が細かい確率と消えます。混合入力 $\rho=\sum_j w_j|\psi_j\rangle\langle\psi_j|$ なら、準備 $j$ も細かい記録に含めて足します。分母には全準備を通じた $p_m$ を使います。分子は

$$
\sum_{j,\alpha}w_j K_{m\alpha}|\psi_j\rangle\langle\psi_j|K_{m\alpha}^\dagger
=\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger
=:\mathcal I_m(\rho).\tag{XII-3}
$$

左辺の各項のトレースは (X-1a) から $w_j\|K_{m\alpha}|\psi_j\rangle\|^2$ です。また同じ公式で、$\operatorname{tr}(|\psi_j\rangle\langle\psi_j|E_m)=\langle\psi_j|E_m|\psi_j\rangle$ です。(XII-2) で両者の和を比べると、

$$
p_m=\operatorname{tr}\mathcal I_m(\rho)=\operatorname{tr}(\rho E_m),\qquad
\rho_m=\frac{\mathcal I_m(\rho)}{p_m}\quad(p_m>0).\tag{XII-4}
$$

確率は零でも定まります。そのとき (XII-3) の各ベクトルは正の重みの準備で零なので分子も零です。結果ごとに規格化前の行列を与える写像の族を、ここでは測定インストゥルメントと呼びます。

<a id="p12-3"></a>

## 3. 同じ POVM を持つ二つの装置

1量子ビットで $Q_m=|m\rangle\langle m|$（$m=0,1$）、$X|0\rangle=|1\rangle$、$X|1\rangle=|0\rangle$ とします。装置 A は $K_m=Q_m$、装置 B は記録した直後にビットを反転して $L_m=XQ_m$ とします。どちらも結果ごとに行列は一つです。$X$ は基底の置換なので $X^\dagger X=I$ です。

$$
L_m^\dagger L_m=Q_m X^\dagger X Q_m=Q_m^2=Q_m=K_m^\dagger K_m.\tag{XII-5}
$$

(XII-4) から**すべての入力**で最初の結果分布が一致します。入力 $|+\rangle$ で結果 $0$ に条件付けると、両方とも確率 $1/2$ で、$Q_0|+\rangle=|0\rangle/\sqrt2$、$XQ_0|+\rangle=|1\rangle/\sqrt2$ です。規格化後の状態は直交します。直後に計算基底で $0$ を読む確率は A で $1$、B で $0$ です。したがって射影からなる POVM であっても、(IX-3) の更新は確率だけから推論できません。

<a id="p12-4"></a>

## 4. 再現性を要求すると、状態はどこまで決まるか

(XII-5) の装置 B では、同じ装置をもう一度使うと表示が変わります。そこで、最初の結果が必ず再現される装置だけに絞ります。測定の間に系は変化せず、2回目にも同じ測定の規則を使えるとします。

この節では $E_m$ がどれも直交射影で、(IX-1) と同じ積と和の関係を満たすとします。測定演算子 $K_{m\alpha}$ 自体が射影であるとは仮定しません。2回目に $m$ 以外の結果を得る効果は、残りの効果を足した $I_d-E_m$ です。

純粋な入力 $|\psi\rangle$ に対し、最初の結果が $m$ で、次の結果が異なる**同時確率**を求めます。$p_m>0$ なら (XII-4) で条件付き確率に $p_m$ を掛け、(XII-3) を代入します。

$$
\begin{aligned}
P(\text{最初が }m,\ \text{次が }m\text{ 以外})
&=p_m\operatorname{tr}\big(\rho_m(I_d-E_m)\big)\\
&=\sum_\alpha\operatorname{tr}\big(
K_{m\alpha}|\psi\rangle\langle\psi|K_{m\alpha}^\dagger(I_d-E_m)\big)\\
&=\sum_\alpha\langle\psi|K_{m\alpha}^\dagger(I_d-E_m)K_{m\alpha}|\psi\rangle\\
&=\sum_\alpha\|(I_d-E_m)K_{m\alpha}|\psi\rangle\|^2 .
\end{aligned}\tag{XII-6}
$$

3行目では (X-1a) を使いました。最後は、$E_m^\dagger=E_m$ と $E_m^2=E_m$ から $(I_d-E_m)^\dagger(I_d-E_m)=I_d-2E_m+E_m^2=I_d-E_m$ となるためです。$p_m=0$ なら同時確率は零です。(XII-2) の非負の和が零なので、各 $K_{m\alpha}|\psi\rangle$ も零です。従って、条件付き状態を経由せずに (XII-6) の両端の一致が分かります。

再現性があれば、(XII-6) の最後の和はどの入力でも零です。各項が非負なので一つずつ零です。特に入力を計算基底の各ベクトルにすれば、行列 $(I_d-E_m)K_{m\alpha}$ のすべての列が零です。逆にこの行列が零なら、結果が変わる同時確率はどの純粋入力でも零で、混合入力でもその重み付き和は零です。よって

$$
\text{全入力で再現性がある}
\quad\Longleftrightarrow\quad
E_mK_{m\alpha}=K_{m\alpha}\quad(\text{すべての }m,\alpha).\tag{XII-7}
$$

つまり、出力は $E_m$ がそのまま残す部分空間の中にあります。そこで、残る方向がいくつあるかを調べます。

**1次元の場合**。$E_m=|u\rangle\langle u|$、$\langle u|u\rangle=1$ とします。準備 $j$ の各ベクトルに (XII-7) を使うと、

$$
K_{m\alpha}|\psi_j\rangle
=|u\rangle\langle u|K_{m\alpha}|\psi_j\rangle .
$$

右辺は $|u\rangle$ の定数倍です。従って (XII-3) で外積を足しても、$\mathcal I_m(\rho)$ は $|u\rangle\langle u|$ の非負の実数倍です。(X-1a) でこの射影のトレースは $1$ なので、(XII-4) から倍率は $p_m$ です。

$$
\mathcal I_m(\rho)=p_m|u\rangle\langle u|,\qquad
\rho_m=|u\rangle\langle u|\quad(p_m>0).\tag{XII-8}
$$

ここで一意に決まったのは条件付きの密度行列です。次に、同じ結果に複数の独立な方向が残る場合を調べます。

<a id="p12-5"></a>

## 5. 同じ結果を再現する三つの装置

今度は $A,B$ を各1量子ビットのレジスタとし、$A$ の値 $x=0,1$ を表示します。$P_x=|x\rangle\langle x|$、$M_x=P_x\otimes I_2$ とします。$M_x$ が残す部分空間は $|x,0\rangle,|x,1\rangle$ を基底とする2次元です。このように一つの結果に複数の独立な方向が対応することを縮退といいます。

$B$ に作用させる行列として、$Z|0\rangle=|0\rangle$、$Z|1\rangle=-|1\rangle$ と定めます。(IX-4) の $R_y=I_2\otimes|y\rangle\langle y|$ も使います。次の三つの手順で、結果 $x$ に対応する測定演算子を比べます。

| 手順 | 結果 $x$ に対応する行列 | 表示されない記録 |
|---|---|---|
| $A$ に (IX-3) を適用する | $M_x$ | なし |
| その後で $B$ の位相を反転する | $(I_2\otimes Z)M_x$ | なし |
| $B$ の計算基底の値も記録し、その値を捨てる | $R_0M_x,\ R_1M_x$ | $y$ |

1行目の効果は $M_x^\dagger M_x=M_x$ です。2行目では $I_2\otimes Z$ が基底の符号だけを変えるので、その共役転置との積は $I_4$ です。3行目では (IX-1) と同じ基底上の計算から $R_y^\dagger R_y=R_y$、$R_0+R_1=I_4$ です。従って残る二つの効果も

$$
\begin{aligned}
M_x^\dagger(I_2\otimes Z)^\dagger(I_2\otimes Z)M_x
&=M_x I_4 M_x=M_x,\\
\sum_{y=0}^1 M_x^\dagger R_y^\dagger R_y M_x
&=M_x(R_0+R_1)M_x=M_x .
\end{aligned}\tag{XII-9}
$$

三つの手順は、どの入力についても $x$ の確率が一致します。どの行列も、入力の各基底を零にするか $|x,0\rangle,|x,1\rangle$ のいずれかに符号を付けて移します。左からもう一度 $M_x$ を掛けても変わらず、(XII-7) によってどの手順も再現性を満たします。

違いを調べるため、入力を $|+\rangle|+\rangle$ にします。$P_x|+\rangle=|x\rangle/\sqrt2$、$Z|+\rangle=|-\rangle$ なので、規格化前のベクトルは上から順に

$$
\begin{aligned}
M_x|+\rangle|+\rangle&=\frac{|x\rangle|+\rangle}{\sqrt2},\\
(I_2\otimes Z)M_x|+\rangle|+\rangle&=\frac{|x\rangle|-\rangle}{\sqrt2},\\
R_yM_x|+\rangle|+\rangle
&=\frac{|x\rangle|y\rangle\langle y|+\rangle}{\sqrt2}
=\frac{|x\rangle|y\rangle}{2}\quad(y=0,1).
\end{aligned}\tag{XII-10}
$$

最初の2行ではノルムの2乗は各 $1/2$、3行目では $y$ ごとに $1/4$ で、足すと $1/2$ です。3行目で $x$ だけを知ったときは、(XII-3) に従って二つの**外積**を足し、(XII-4) に従って確率 $1/2$ で割ります。和の中の射影を足すと、$A$ が $x$ の基底だけが残るので (IX-1) の $M_x$ です。

$$
\rho_x
=\frac{\frac14\sum_{y=0}^1|x,y\rangle\langle x,y|}{1/2}
=P_x\otimes\frac{I_2}{2}.\tag{XII-11}
$$

$B$ を $|+\rangle,|-\rangle$ の基底で測ります。$|+\rangle$ への射影の確率は、最初の2行では $|\langle+|+\rangle|^2=1$ と $|\langle+|-\rangle|^2=0$ です。3行目では、(XII-11) の $B$ の密度行列を (X-1b) に入れて $\langle+|I_2/2|+\rangle=1/2$ です。

| 手順 | $x$ の確率 | $x$ を得た後の全体系の状態 | $A$ を測り直して $x$ を得る確率 | $B$ を測って $+$ を得る確率 |
|---|---|---|---|---|
| 射影のみ | $1/2$ | $P_x\otimes\lvert+\rangle\langle+\rvert$ | $1$ | $1$ |
| 位相反転 | $1/2$ | $P_x\otimes\lvert-\rangle\langle-\rvert$ | $1$ | $0$ |
| $y$ を記録して捨てる | $1/2$ | $P_x\otimes I_2/2$ | $1$ | $1/2$ |

表の最後の2列は、$x$ に条件付けた後でどちらか一方の測定を選ぶ場合です。位相反転の手順は $y$ の値を一切記録しません。それでも相対位相が変わります。これで、縮退があると、同じ射影からなる POVM と再現性を指定しても、(IX-3) の相対振幅の保存までは導けないことが分かります。

**照合先**。IBM Quantum の教材 *General formulation of quantum information* の [Projective measurements](https://github.com/Qiskit/documentation/blob/2db4b69bc63ae937e9649973b9d9d46b92c17262/learning/courses/general-formulation-of-quantum-information/general-measurements/formulations-of-measurements.ipynb) で射影したベクトルの規格化を、[From a Kraus representation](https://github.com/Qiskit/documentation/blob/2db4b69bc63ae937e9649973b9d9d46b92c17262/learning/courses/general-formulation-of-quantum-information/general-measurements/naimark-theorem.ipynb) でユニタリを追加しても結果の確率が変わらないことを確認しました。(XII-6)〜(XII-11) は本節までの式から導きました。

<a id="p12-6"></a>

## 6. 射影でない効果でも、同じ結果を再現できるか

§4 では効果が射影であることを仮定しました。今度は (XII-1)〜(XII-4) の一般の測定に戻ります。再現したいのは表示 $m$ です。その内部の記録 $\alpha$ まで同じになることは求めません。2回目も同じ装置を初期状態から使い、間に系を変化させないとします。

<a id="p12-6a"></a>

### 6-a. 測定後のベクトルが入る場所

最初が $m$、次が別の結果になる同時確率を調べます。(XII-6) の最後の等号は、$I_d-E_m$ が射影のときに使えた等式です。一般にはそのまま二乗できません。そこで、違う表示 $n$ とその内部の記録 $\beta$ を一つずつ考えます。初回の細かい記録の確率を $p_{m\alpha}=\|K_{m\alpha}|\psi\rangle\|^2$ とします。正なら、同時確率は

$$
p_{m\alpha}
\left\|K_{n\beta}\frac{K_{m\alpha}|\psi\rangle}{\sqrt{p_{m\alpha}}}\right\|^2
=\|K_{n\beta}K_{m\alpha}|\psi\rangle\|^2 .
$$

$p_{m\alpha}=0$ なら、その枝の同時確率は零で、右辺も零です。したがって両方の場合を含めて

$$
P(\text{最初が }m,\ \text{次が }m\text{ 以外})
=\sum_\alpha\sum_{n\ne m}\sum_\beta
\|K_{n\beta}K_{m\alpha}|\psi\rangle\|^2 .\tag{XII-12}
$$

どの入力でもこれが零なら、各項が非負なので、$n\ne m$ で $K_{n\beta}K_{m\alpha}=0$ です。各計算基底ベクトルに作用させればすべての列が零だと分かります。(XII-1) と (XII-2) から

$$
(I_d-E_m)K_{m\alpha}
=\sum_{n\ne m}\sum_\beta K_{n\beta}^\dagger(K_{n\beta}K_{m\alpha})=0 .
$$

逆に、この左辺が零なら、$v=K_{m\alpha}|\psi\rangle$ に対して $\sum_{n\ne m}\sum_\beta\|K_{n\beta}v\|^2=v^\dagger(I_d-E_m)v=0$ です。$\alpha$ について足せば (XII-12) は零で、混合入力でも同時確率の加重平均が零です。こうして、**(XII-7) の条件 $E_mK_{m\alpha}=K_{m\alpha}$ は、効果が射影とは限らない場合にも必要十分**だと分かりました。

<a id="p12-6b"></a>

### 6-b. 効果だけが与えられたときの存在条件

特定の装置の判定から、装置を選べる場合に移ります。$E_m\ne0$ なら (XII-2) から少なくとも一つの $K_{m\alpha}$ に零でない列があります。再現性があれば、(XII-7) によりその列を規格化した $|u_m\rangle$ は $E_m|u_m\rangle=|u_m\rangle$ を満たします。この方向を準備すれば次の表示は確率 $1$ で $m$ になります。

逆に、零でない効果ごとにこのような単位ベクトルがあるとします。(XII-2a)〜(XII-2c) の構成で $K_m^\dagger K_m=E_m$ となる行列を一つ取り、計算基底 $|j\rangle$（$j=0,\ldots,d-1$）を使って、出力を $|u_m\rangle$ の方向にそろえます。

$$
L_{mj}=|u_m\rangle\langle j|K_m,\qquad
\sum_j L_{mj}^\dagger L_{mj}
=K_m^\dagger\Big(\sum_j |j\rangle\langle j|\Big)K_m
=E_m .\tag{XII-13}
$$

各 $L_{mj}^\dagger L_{mj}$ では、中央の $\langle u_m|u_m\rangle$ が $1$ です。和の最後の等号では計算基底の完全性と $K_m^\dagger K_m=E_m$ を使いました。さらに $E_m L_{mj}=L_{mj}$ です。$E_m=0$ の場合はすべての $L_{mj}$ を零にします。すべての効果の和が $I_d$ なので (XII-1) も満たします。これで

$$
\boxed{\begin{gathered}
\text{与えられた POVM で表示を再現する装置が存在する}\\
\Longleftrightarrow\
\text{各 }E_m\ne0\text{ に対し、}E_m|u_m\rangle=|u_m\rangle
\text{ を満たす単位ベクトルがある}
\end{gathered}}\tag{XII-14}
$$

と分かりました。たとえば $E_0=E_1=I_d/2$ は POVM ですが、$E_m|u\rangle=|u\rangle$ を満たすのは零ベクトルだけです。どの状態を用意しても次の表示は半々になるので、更新を選んでも再現できません。

<a id="p12-6c"></a>

### 6-c. 3次元で、同じ効果のまま再現性を変える

計算基底を $|0\rangle,|1\rangle,|2\rangle$ とし、$0\le p\le1$、$p_0=p$、$p_1=1-p$ と置きます。この小節の $p_m$ は入力を $|2\rangle$ にしたときの表示確率です。$m=0,1$ に対し

$$
E_m=|m\rangle\langle m|+p_m|2\rangle\langle2|,\qquad
E_m^2=|m\rangle\langle m|+p_m^2|2\rangle\langle2| .\tag{XII-15}
$$

各行列は非負の対角成分を持つ対角行列なので、二次形式は成分の絶対値の2乗の非負な重み付き和です。和は $I_3$ です。$0<p<1$ では $p_m^2\ne p_m$ なので射影ではありません。それでも $E_m|m\rangle=|m\rangle$ で (XII-14) を満たします。

同じ効果に対して、次の二組を比べます。装置 A は表示ごとに一つ、装置 B は表示ごとに二つの行列を使います。

$$
\begin{aligned}
G_m&=|m\rangle\langle m|+\sqrt{p_m}\,|2\rangle\langle2|,\\
L_{m0}&=|m\rangle\langle m|,\qquad
L_{m1}=\sqrt{p_m}\,|m\rangle\langle2|.
\end{aligned}\tag{XII-16}
$$

装置 A では $\langle m|2\rangle=0$ で交差項が消え、$G_m^\dagger G_m=E_m$ です。装置 B では $L_{m0}^\dagger L_{m0}=|m\rangle\langle m|$、$L_{m1}^\dagger L_{m1}=p_m|2\rangle\langle2|$ なので、足すと同じ $E_m$ です。これは (XII-13) で $K_m=G_m$、$|u_m\rangle=|m\rangle$ とし、使わない行を省いた構成です。

入力 $|2\rangle$ で $p_m>0$ の表示 $m$ を得たとします。装置 A では $G_m|2\rangle=\sqrt{p_m}|2\rangle$ なので、規格化すれば $|2\rangle$ に戻ります。装置 B では $L_{m0}|2\rangle=0$、$L_{m1}|2\rangle=\sqrt{p_m}|m\rangle$ なので、規格化後は $|m\rangle$ です。

| $\lvert2\rangle$ を準備 | 最初が $m$ | 次も $m$ となる条件付き確率 | 2回とも $m$ の同時確率 |
|---|---|---|---|
| 装置 A | $p_m$ | $p_m$ | $p_m^2$ |
| 装置 B | $p_m$ | $1$ | $p_m$ |

$p=1/2$ なら2回の表示が一致する確率は、装置 A で $1/4+1/4=1/2$、装置 B で $1/2+1/2=1$ です。装置 B は任意の入力についても、表示 $m$ の後の出力がすべて $|m\rangle$ の方向なので、(XII-7) を満たします。$p=0,1$ では (XII-15) は射影になり、装置 A も全入力で再現性を持ちます。この表の条件付き確率は $p_m>0$ の場合に限ります。$p_m=0$ なら2回とも $m$ となる同時確率はどちらも零です。

<a id="p12-6d"></a>

### 6-d. 一つの表示につき行列が一つの場合

有限次元でこの制限を加えると、再現性から効果が射影であることまで従います。一つの表示 $m$ を固定し、測定演算子を $K$、効果を $E=K^\dagger K$、積を逆にした行列を $F=KK^\dagger$ とします。再現性 (XII-7) は $EK=K$ です。これを使って $E$ と $F$ が一致することを示します。

$d\times d$ 行列 $X,Y$ のトレースを成分で書けば、有限和と数の積の順序を替えて

$$
\operatorname{tr}(XY)=\sum_{i,j=1}^d X_{ij}Y_{ji}
=\sum_{j,i=1}^d Y_{ji}X_{ij}=\operatorname{tr}(YX).\tag{XII-17}
$$

したがって $\operatorname{tr}E=\operatorname{tr}F$ です。また $E^2=K^\dagger(KK^\dagger K)$ に (XII-17) を使うと $\operatorname{tr}E^2=\operatorname{tr}F^2$ です。$E,F$ は自己共役です。$E-F$ の各成分の絶対値の2乗を足したものは、各列の二乗ノルムの和です。$EK=K$ の右から $K^\dagger$ を掛けると $EF=F$ で、共役転置を取れば $FE=F$ です。したがって

$$
\begin{aligned}
\sum_{i,j}|(E-F)_{ij}|^2
&=\operatorname{tr}\big((E-F)^\dagger(E-F)\big)\\
&=\operatorname{tr}(E^2-EF-FE+F^2)\\
&=2\operatorname{tr}(F^2-F)
=-2\operatorname{tr}\big(K(I_d-E)K^\dagger\big).
\end{aligned}\tag{XII-18}
$$

最後は $F^2=K(K^\dagger K)K^\dagger=KEK^\dagger$ です。$I_d-E$ はほかの効果の和なので半正定値です。したがって $K(I_d-E)K^\dagger$ の各対角成分は、対応する基底ベクトルを $|j\rangle$、$v=K^\dagger|j\rangle$ として $v^\dagger(I_d-E)v\ge0$ です。(XII-18) の右辺は非正、左辺は非負なので両辺は零です。各成分の差が零となり、$E=F$ です。よって $E^2=EF=F=E$ です。

逆に、どの効果も射影なら $K_m=E_m$ という選び方で $K_m^\dagger K_m=E_m$ と $E_mK_m=K_m$ をともに満たします。**再現性を持つ装置が存在すること**と、指定された装置が再現性を持つことは別の問いです。(XII-5) の装置 B は効果が射影でも再現性を持ちません。また (XII-16) の装置 B で一つの $L_{m\alpha}$ を $K$ に選ぶと、一般に $K^\dagger K$ は効果の一部分にしかなりません。再現性を保ったまま (XII-18) を適用できないのはこのためです。

---

<a id="p13"></a>

# Part XIII：環境を測る場合と記録を捨てる場合

<!-- part-toc:start -->

**この Part の内容**

- [1. 環境の記録を成分として取り出す](#p13-1)
- [2. 残す記録で和の範囲が変わる](#p13-2)

<!-- part-toc:end -->

<a id="p13-1"></a>

## 1. 環境の記録を成分として取り出す

系と環境の初期状態を $|\psi\rangle\otimes|0_E\rangle$ とします。環境は入力に依存しない単位ベクトルに準備し、相互作用を全体のユニタリ行列 $U$ で表すと仮定します。環境の正規直交基底を $|m,\alpha\rangle_E$ と書きます。$m$ が装置の表示、$\alpha$ が表示されない記録です。各 $m$ に属する基底の個数は異なってもかまいません。

$U$ の出力を環境の基底で展開します。基底のブラを掛けると正規直交性で一つの係数ベクトルだけが残ります。入力から係数ベクトルへの写像は線形なので、

$$
\begin{aligned}
K_{m\alpha}|\psi\rangle
&:=(I_d\otimes{}_E\langle m,\alpha|)\,U(|\psi\rangle\otimes|0_E\rangle),\\
|\Omega\rangle&:=U(|\psi\rangle\otimes|0_E\rangle)
=\sum_{m,\alpha}K_{m\alpha}|\psi\rangle\otimes|m,\alpha\rangle_E .
\end{aligned}\tag{XIII-1}
$$

任意の入力 $u,v$ の出力の内積を取ります。$U$ は内積を保ち、環境の初期ノルムは $1$ です。展開した二重和では異なる記録の内積が零になるので、

$$
\langle u|v\rangle
=\sum_{m,\alpha}\langle u|K_{m\alpha}^\dagger K_{m\alpha}|v\rangle.\tag{XIII-2}
$$

$u,v$ を計算基底のすべての組に選ぶと、すべての行列成分について (XII-1) が成り立ちます。

<a id="p13-2"></a>

## 2. 残す記録で和の範囲が変わる

環境の $m$ に属する基底への射影を足したものを一つの効果とし、環境に (IX-3) の更新を仮定します。(XIII-1) から該当する項だけが残ります。互いに直交する項のノルムの2乗の和は (XII-2) の $p_m$ です。残ったベクトルの外積を取り、(XI-2) で環境を消すと、環境側の $|\alpha\rangle\langle\alpha'|$ に相当する部分のトレースは $\delta_{\alpha,\alpha'}$ です。したがって入力 $\rho=|\psi\rangle\langle\psi|$ について

$$
\operatorname{Tr}_E\!\left[
\sum_{\alpha,\alpha'}K_{m\alpha}\rho K_{m\alpha'}^\dagger
\otimes |m,\alpha\rangle_E{}_E\langle m,\alpha'|
\right]
=\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger.\tag{XIII-3}
$$

右辺は (XII-3) です。結果 $m$ に条件付けるときだけ、$p_m>0$ を確かめて $p_m$ で割ります。入力が混合なら、各準備に対する等式を重み付きで足します。

| 手元に残す記録 | 系の状態 |
|---|---|
| 結果 $m$ が分かる | $\mathcal I_m(\rho)/p_m$（$p_m>0$） |
| 測ったが記録を全部捨てる | $\sum_m\mathcal I_m(\rho)$ |
| 環境を測らず系だけを見る | $\operatorname{Tr}_E[U(\rho\otimes\lvert0_E\rangle\langle0_E\rvert)U^\dagger]$ |

最後の行では (XIII-3) の計算で $m,m'$ も動きます。トレースが $\delta_{m,m'}\delta_{\alpha,\alpha'}$ を与えるので2行目に一致します。これは系だけの統計についての等式です。たとえば全体が $(|00\rangle+|11\rangle)/\sqrt2$ なら、環境を計算基底で測って記録を捨てると $|00\rangle\langle11|$ の係数は $1/2$ から $0$ になります。全体を再び操作できるときは区別できます。

---

<a id="p14"></a>

# Part XIV：測定演算子をユニタリな回路に拡張する

<!-- part-toc:start -->

**この Part の内容**

- [1. 入力の内積が保たれる部分](#p14-1)
- [2. 二つの正規直交系を延長する](#p14-2)
- [3. 1量子ビットの環境で確かめる](#p14-3)
- [4. 二つの記録用量子ビットで再現性の例を確かめる](#p14-4)

<!-- part-toc:end -->

<a id="p14-1"></a>

## 1. 入力の内積が保たれる部分

今度は (XII-1) を満たす行列から出発します。記録 $(m,\alpha)$ の総数を $r\ge1$ とし、環境 $\mathbb C^r$ の正規直交基底に一つずつ記録を対応させます。$\mathbb C^d$ から $\mathbb C^d\otimes\mathbb C^r$ への線形写像を

$$
V|v\rangle:=\sum_{m,\alpha}K_{m\alpha}|v\rangle\otimes|m,\alpha\rangle_E\tag{XIV-1}
$$

と定めます。(IV-2) で内積が二つに分かれ、記録が同じ項だけが残ります。次に (XII-1) を使うと、

$$
\langle Vu|Vv\rangle
=\langle u|\Big(\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}\Big)|v\rangle
=\langle u|v\rangle.\tag{XIV-2}
$$

このような写像を等長写像と呼びます。$r>1$ なら $V$ は $dr$ 行 $d$ 列です。環境を指定の初期状態以外で用意した入力への作用も決めて、全体のユニタリを作ります。

<a id="p14-2"></a>

## 2. 二つの正規直交系を延長する

系の計算基底を $|k\rangle$（この節では $k=1,\ldots,d$）、環境の初期単位ベクトルを $|0_E\rangle$ とします。$|a_k\rangle=|k\rangle|0_E\rangle$ は (IV-2) で、$|b_k\rangle=V|k\rangle$ は (XIV-2) で正規直交です。

それぞれに次の手続きを行います。今の組を $|u_1\rangle,\ldots,|u_p\rangle$ とし、全体の計算基底を1本ずつ $|x\rangle$ として取り出します。すでにある方向の成分を引きます。

$$
|y\rangle=|x\rangle-\sum_{i=1}^p\langle u_i|x\rangle|u_i\rangle,\quad
\langle u_j|y\rangle
=\langle u_j|x\rangle-\sum_i\langle u_i|x\rangle\delta_{ji}=0.\tag{XIV-3}
$$

零なら $|x\rangle$ はすでに組の線形結合です。零でなければ $|y\rangle/\|y\|$ を加えます。(XIV-3) を $|x\rangle$ について解けば、どちらの場合も処理した $|x\rangle$ は組の線形結合です。これがグラム・シュミットの直交化です。全基底を処理した後の組は全空間を張ります。

最後の組を列に並べた行列を $W$ とします。正規直交性から $W^\dagger W=I$、したがって任意の $Wc$ に対し $WW^\dagger Wc=Wc$ です。組は全空間を張るので $WW^\dagger=I_{dr}$ です。左辺の対角成分を足すと全成分の絶対値の2乗の和で、列ごとに足すと各列の寄与は $1$ です。右辺の対角和が $dr$ なので列はちょうど $dr$ 本です。$r=1$ なら加える本数は $dr-d=0$ です。

両方の組をこうして延ばし、添字を $1,\ldots,dr$ にそろえます。

$$
U:=\sum_{j=1}^{dr}|b_j\rangle\langle a_j|,\qquad
U|a_k\rangle=\sum_j|b_j\rangle\delta_{jk}=|b_k\rangle.\tag{XIV-4}
$$

積 $U^\dagger U$ では $\langle b_j|b_k\rangle=\delta_{jk}$ により $\sum_j|a_j\rangle\langle a_j|=I_{dr}$ が残ります。$UU^\dagger$ では $\langle a_j|a_k\rangle=\delta_{jk}$ により $\sum_j|b_j\rangle\langle b_j|=I_{dr}$ が残ります。よって $U$ はユニタリです。$k\le d$ での (XIV-4) を入力の各成分に使えば

$$
U(|v\rangle\otimes|0_E\rangle)=V|v\rangle.\tag{XIV-5}
$$

追加した基底の選び方は (XIV-5) に影響しません。測定演算子が指定するのはこの初期環境での作用です。

ここで得たのは有限次元のユニタリ行列です。たとえば記録が3種類なら、環境を2量子ビットにして残りの1種類に零行列を割り当てられます。一般に $2^q\ge r$ となるように環境の量子ビット数 $q$ を選び、余分な $2^q-r$ 個の行列を零にすると、(XII-1) の和は変わらず、余分な結果の確率は零です。拡張の存在から、少数のゲートで実装できることまでは分かりません。

<a id="p14-3"></a>

## 3. 1量子ビットの環境で確かめる

(XII-5) の装置 A なら $V|0\rangle=|00\rangle$、$V|1\rangle=|11\rangle$ です。環境を右に置き、$|01\rangle$ を $|01\rangle$ に、$|11\rangle$ を $|10\rangle$ に移すよう補うと、系を制御、環境を標的とする CNOT になります。装置 B ならその後に $X\otimes I$ を掛けます。入力 $|+\rangle|0\rangle$ からは、それぞれ

$$
\frac{|00\rangle+|11\rangle}{\sqrt2},\qquad
\frac{|10\rangle+|01\rangle}{\sqrt2}
$$

を得ます。環境が $0$ の項は左で $|00\rangle/\sqrt2$、右で $|10\rangle/\sqrt2$ です。環境を読む確率と、読んだ後の系の違いをここでも確認できます。

<a id="p14-4"></a>

## 4. 二つの記録用量子ビットで再現性の例を確かめる

(XII-9) の三つの手順を同じ大きさの回路で比べます。系の $A,B$ の右に記録用の2量子ビットを置き、初めは両方を $0$ にします。以下、$u,v$ は $0$ または $1$ で、左から $A,B$、表示する記録、表示しない記録の順です。

まず $A$ を制御とする CNOT で、表示する記録を $u$ にします。その後で何もしない場合、$B$ に $Z$ を掛ける場合、$B$ を制御として残りの記録を反転する場合を比べます。$Z|v\rangle=(-1)^v|v\rangle$ と CNOT の基底上の作用から、入力 $|u,v\rangle|0,0\rangle$ はそれぞれ

$$
\begin{array}{ll}
\text{射影のみ}& |u,v\rangle|u,0\rangle,\\
\text{位相反転}& (-1)^v|u,v\rangle|u,0\rangle,\\
\text{二つの値を記録}& |u,v\rangle|u,v\rangle
\end{array}\tag{XIV-6}
$$

に移ります。表示する記録を $x$ に絞ると $u=x$ の項だけが残ります。3行目では、$v$ の異なる2項の外積を取ったとき、最後の記録の内積が零です。(XIII-3) で記録を消すと、その交差項が消えます。1行目と2行目では最後の記録が共通なので、内積は $1$ です。

$|+\rangle|+\rangle$ なら各 $|u,v\rangle$ の係数は $1/2$ です。表示が $x$ の2項を足すと、1行目は $|x\rangle|+\rangle/\sqrt2$、2行目は $|x\rangle|-\rangle/\sqrt2$ に共通の記録 $|x,0\rangle$ が付いたものです。3行目では最後の記録を捨て、表示 $x$ の確率 $1/2$ で割れば (XII-11) が得られます。1行目と3行目で違うのは、表示しない記録から $B$ の値を区別できるかどうかです。

**有限次元での区切り**　ここまでで、確率を決める効果と、次の測定を左右する状態更新を、環境を含めた一つの回路で比べられました。有限次元の計算を振り返るには [まとめ](#summary) に進めます。

(IX-1)、(IX-2) では、測定結果に対応する射影演算子の和が恒等演算子であることと、状態の規格化から、確率の和が $1$ になりました。結果が $0,1,2,\ldots$ と続くときも、確率を足していけば $1$ に届くでしょうか。まず有限個の方向への射影を足し、残りの大きさを調べます。

---

<a id="p15"></a>

# Part XV：発展編　正規直交系の完全性と空間の完備性

<!-- part-toc:start -->

**この Part の内容**

- [1. 連続関数の内積と直交化](#p15-1)
- [2. 単項式を直交化する](#p15-2)
- [3. 直交射影が誤差を最小にする理由](#p15-3)
- [4. ワイエルシュトラスの近似定理](#p15-4)
- [5. 多項式から作った組の完全性](#p15-5)
- [6. 連続関数の空間から抜け出すコーシー列](#p15-6)

<!-- part-toc:end -->

**発展編　無限次元の測定**　Part XV では、選んだ方向を増やして、どんな連続関数にも近づけるかを調べます。次に、その近似に使う関数の列が、連続関数の空間から抜け出す例を見ます。Part XVI ではコーシー列の極限を含む空間を作り、最後に [基底の測定と位置の測定](#p16-15c) に戻ります。

**測定確率と近似の誤差**　4候補の計算 (VIII-2) に戻り、入力が $00,01,10$ の三つの成分だけを残してみます。対応する射影の和を $Q=M_{00}+M_{01}+M_{10}$ と書きます。(IX-1) より、全体の単位行列 $I$ に対して $I-Q=M_{11}$ です。

$$
|\Psi\rangle-Q|\Psi\rangle=M_{11}|\Psi\rangle=\tfrac12|111\rangle .
$$

左辺は、規格化し直さずに三つの成分を残したときの誤差です。右辺は、入力が $11$ のときの成分です。両辺のノルムを2乗すると、(IV-4) と (VIII-3) から

$$
\big\||\Psi\rangle-Q|\Psi\rangle\big\|^2=P(11)=\frac14 .
$$

残した成分と残りは直交するので、$\|Q|\Psi\rangle\|^2=1-1/4=3/4$ です。近似の誤差を2乗したものが、選ばなかった結果の確率に一致しました。

**結果が無限個なら**　有限個の直交する方向を順に加えたとき、残りの長さは必ず零に近づくでしょうか。この問いに答えるために、選んだ方向の組が空間全体をどこまで表せるかを調べます。

| 記号 | 測定の計算での意味 | 発展編で読み替える箇所 |
|---|---|---|
| $N$ | 入力の候補数 | [Part XV §3](#p15-3)・[XVI §15](#p16-15) での打ち切り次数 |
| $q$ | $q_A,q_B$ は量子ビット数 | [Part XV §4](#p15-4) での区間の等分数 |
| $M$ | $M_x$ は測定演算子 | [Part XV §4](#p15-4) での関数の絶対値の上界 |
| $P_k$ | [Part XVI §15-c](#p16-15c) での射影演算子 | [Part XVI §16](#p16-16) でのルジャンドル多項式 |

<a id="p15-1"></a>

## 1. 連続関数の内積と直交化

別に指定する場合を除き、この Part では $t\in[-1,1]$ で、積分はリーマン積分です。端点で重みが発散する例では、端点の手前までの積分の極限を使います。ここから $N$ は展開を打ち切る次数です。

**無限次元の場合**。Part XIV の全空間の次元 $dr$ をここでは $n$ と書きます。初めに $p$ 本あれば、$n-p$ 本を加えて正規直交基底にできました。空間を張った後は、$|x\rangle=\sum_i c_i|u_i\rangle$ に $\langle u_j|$ を掛けると $c_j=\langle u_j|x\rangle$ となり、(XIV-3) の残りは零です。

関数の空間のように、有限個のベクトルでは張れない空間（無限次元の空間）では、$|y\rangle\neq0$ の回が限りなく続くことがあります。たとえば、区間 $[-1,1]$ の上の実数値の連続関数に、積分で内積を入れます（関数の変数は、入力のベクトル $|x\rangle$ と区別するため、$t$ と書きます）。

$$
\langle f,g\rangle=\int_{-1}^1f(t)\,g(t)\,dt\tag{XV-1}
$$

実数値なので、複素共役は要りません。連続関数に限るのは、$\langle f,f\rangle=0$ が $f=0$ のときだけになるようにするためです（1点だけで $0$ でない関数は、積分が $0$ になります）。

連続関数なら、$f\neq0$ のとき $\langle f,f\rangle>0$ であることを示します。内積の定義で $g=f$ とすると、積分の中身は $f(t)\,f(t)=f(t)^2$ です。

$$
\langle f,f\rangle=\int_{-1}^1f(t)^2\,dt
$$

$f(t)^2$ は、点 $t$ での $f$ の値を2乗した数で、$t$ ごとに1つ決まります。$\langle f,f\rangle$ は、その数を区間全体で積分した1つの数です。以下で導入する数は、各点の値 $f(t)^2$ を調べるためのもので、$\langle f,f\rangle$ そのものではありません。$\langle f,f\rangle$ は、最後に、それらの数を使って下から押さえます。

比較のため $\mathbb C^n$ のベクトル $|y\rangle$ を考えます。成分を $y_0,\ldots,y_{n-1}$ とすると、行と列の積の定義から

$$
\langle y|y\rangle=\sum_{k=0}^{n-1}|y_k|^2
$$

各項は $0$ 以上で、$y_k\neq0$ となる項が1つあれば、和は正です。関数では、ベクトル $|y\rangle$ にあたるのが関数 $f$ で、成分の添字 $k$ が点 $t$ に、各項 $|y_k|^2$ が $f(t)^2$ に、和が積分に代わります。ただし、1点には幅がないので、連続でない関数では、$f(t)\neq0$ となる点があっても、積分が正になるとは限りません。そのため、$f(t)^2$ がある正の数より大きくなる、幅のある区間が要ります。連続性は、$f(t)\neq0$ となる点のまわりに、そのような区間があることを示すのに使います。

方針は、そのような区間を1つ見つけ、積分のうち、その区間の部分は正、残りの部分は $0$ 以上であることを使うことです。

$f\neq0$ なので、$f(t_0)\neq0$ となる点 $t_0$ が区間 $[-1,1]$ にあります。$f(t_0)^2$ は正なので、その半分を $c$ とします。

$$
c=\frac{f(t_0)^2}2>0
$$

$f(t_0)^2$ より小さい正の数なら何でもよいのですが、半分にすると、下の $f(t_0)^2-c$ がちょうど $c$ になります。

$f$ が連続なので、$f(t)^2$ も連続です。連続であることの定義（どんな正の数を与えても、$t_0$ との距離がある正の数より小さい $t$ では、$f(t)^2$ と $f(t_0)^2$ の差の絶対値が、与えた数より小さくなること）を、与える数を $c$ として使います。すると、ある正の数 $\delta$ があり、次の不等式が成り立ちます。

$$
\big|f(t)^2-f(t_0)^2\big|<c\qquad(|t-t_0|<\delta)
$$

差の絶対値が $c$ より小さいことは、差が $-c$ と $c$ の間にあることです。$f(t)^2$ が $f(t_0)^2$ より大きい場合も、小さい場合も含みます。

$$
-c<f(t)^2-f(t_0)^2<c\qquad(|t-t_0|<\delta)
$$

示したいのは $f(t)^2$ が $c$ より大きいことなので、$f(t)^2$ を下から押さえる左の不等式を使います。両辺に $f(t_0)^2$ を足し、$c$ の定義から $f(t_0)^2=2c$ を代入します。

$$
f(t)^2>f(t_0)^2-c=2c-c=c\qquad(|t-t_0|<\delta)
$$

この範囲の中から、区間 $[a,b]$ を、$a=\max(-1,\,t_0-\delta/2)$、$b=\min(1,\,t_0+\delta/2)$ ととります。$t_0$ を含み、$[-1,1]$ に収まり、$t_0$ が端の $\pm1$ でも、反対側（内側）には正の長さが残るので $a<b$ です。長さを $\ell=b-a>0$ とします。区間の点は $t_0$ との距離が $\delta/2$ 以下で、$\delta$ より小さいので、上の不等式が区間全体で成り立ちます。

$$
f(t)^2>c\qquad(a\le t\le b)
$$

積分を、区間 $[a,b]$ の部分と、その外の部分に分けます。

$$
\langle f,f\rangle=\int_{-1}^af(t)^2\,dt+\int_a^bf(t)^2\,dt+\int_b^1f(t)^2\,dt
$$

右辺の3つの積分を、左から第1項、第2項、第3項と呼びます（$a=-1$ なら第1項が、$b=1$ なら第3項が $0$ です）。

第2項では、区間の各点で $f(t)^2$ が $c$ より大きいので、$f(t)^2$ を $c$ に置き換えた積分は、もとの積分を超えません。積分どうしの比較は、各点で一方が他方以上なら積分も以上、という性質で行うので、$\ge$ の形になります（正であることは、最後に $\ell c>0$ から出します）。$c$ の積分は、高さ $c$、幅 $\ell$ の長方形の面積です。

$$
\int_a^bf(t)^2\,dt\ge\int_a^bc\,dt=\ell c
$$

第1項と第3項では、$f(t)^2$ は実数の2乗なので、どの $t$ でも $0$ 以上です（$0$ になる点があってもかまいません）。$f(t)^2$ を $0$ に置き換えた積分は、もとの積分を超えないので、第1項と第3項は $0$ 以上です。

$$
\int_{-1}^af(t)^2\,dt\ge0,\qquad\int_b^1f(t)^2\,dt\ge0
$$

第1項から第3項の不等式を足すと、左辺の和は区間全体の積分 $\langle f,f\rangle$ です。正であることは、第2項の $\ell c$ から来ます。$\ell>0$ と $c>0$ なので、$\ell c>0$ です。

$$
\langle f,f\rangle\ge0+\ell c+0=\ell c>0
$$

これで、連続関数 $f\neq0$ について $\langle f,f\rangle>0$ が示せました。

数値例で確かめます。$f(t)=t-0.2$、$t_0=0.8$ とします。$f(t_0)^2$ と $c$ は、次の値です。

$$
f(t_0)^2=(0.8-0.2)^2=0.36,\qquad c=\frac{0.36}2=0.18
$$

連続性から存在が分かる $\delta$ を、この例では具体的に $\delta=0.12$ ととれることを確かめます。$|t-0.8|<0.12$ なら $0.68<t<0.92$ で、$f(t)=t-0.2$ は $0.48$ と $0.72$ の間にあります。どちらも正なので、2乗しても大小は変わらず、$f(t)^2$ は次の範囲にあります。

$$
0.2304<f(t)^2<0.5184\qquad(|t-0.8|<0.12)
$$

$f(t_0)^2=0.36$ を引くと、差は次の範囲にあり、絶対値は $c=0.18$ より小さくなります。

$$
-0.1296<f(t)^2-0.36<0.1584\qquad(|t-0.8|<0.12)
$$

差は $-c=-0.18$ より大きいので、証明と同じく、左の不等式から $f(t)^2$ は $c$ より大きくなります。

$$
f(t)^2>f(t_0)^2-c=0.36-0.18=0.18=c\qquad(|t-0.8|<0.12)
$$

区間の端は、$\delta/2=0.06$ を使って、次のとおりです。$0.8\mp0.06$ はどちらも $[-1,1]$ の中なので、$\pm1$ では切られません。

$$
a=\max(-1,\,0.8-0.06)=0.74,\qquad b=\min(1,\,0.8+0.06)=0.86,\qquad\ell=0.12
$$

両側とも切られないので、$\ell$ は $\delta$ と等しくなります（切られると、$\ell<\delta$ です）。$[0.74,0.86]$ は $0.68<t<0.92$ に含まれるので、区間全体で $f(t)^2>0.18$ です。

3つの積分を計算します。$(t-0.2)^2$ の原始関数は $\frac{(t-0.2)^3}3$ なので、各積分は、その上端と下端での値の差です。第1項は、次の値です。

$$
\int_{-1}^{0.74}(t-0.2)^2\,dt=\frac{0.54^3-(-1.2)^3}3=\frac{0.157464+1.728}3=0.628488
$$

第2項は、次の値で、$\ell c=0.12\times0.18=0.0216$ 以上です。

$$
\int_{0.74}^{0.86}(t-0.2)^2\,dt=\frac{0.66^3-0.54^3}3=\frac{0.287496-0.157464}3=0.043344
$$

第3項は、次の値で、$0$ 以上です。

$$
\int_{0.86}^{1}(t-0.2)^2\,dt=\frac{0.8^3-0.66^3}3=\frac{0.512-0.287496}3\approx0.074835
$$

第1項から第3項を足して、証明の最後の式 $\langle f,f\rangle\ge0+\ell c+0$ と並べます。

$$
\langle f,f\rangle\approx0.628488+0.043344+0.074835=0.746667\ge0+0.0216+0=0.0216>0
$$

![連続関数のノルムの2乗が正になる理由](figures/mp21_continuous_norm_positive.png)

*上の数値例（$f(t)=t-0.2$、$t_0=0.8$、$\delta=0.12$）の図です。薄い青の面積が $\langle f,f\rangle\approx0.746667$ です。斜線の長方形（高さ $c=0.18$、幅 $\ell=0.12$）の面積 $\ell c=0.0216$ は、第2項（区間 $[a,b]$ で横軸と曲線の間の面積）$0.043344$ を超えません。区間の外（第1項と第3項）では $f(t)^2\ge0$ で、$t=0.2$ では $0$ になります。*

この空間のベクトルは関数なので、ケットを付けずに書きます。この空間で、グラム・シュミットの直交化を行います。

(XIV-3) では、$\mathbb C^n$ で、正規直交な組 $|u_1\rangle,\dots,|u_p\rangle$（$p\ge1$）とベクトル $|x\rangle$ から、次の $|y\rangle$ を作りました。

$$
|y\rangle:=|x\rangle-\sum_{i=1}^p\langle u_i|x\rangle\,|u_i\rangle\qquad\text{(XIV-3) の再掲}
$$

$|y\rangle$ は、組のすべてのベクトルと直交します。$|y\rangle\neq0$ なら、$|y\rangle$ を規格化した次のベクトルを、組に加えます。

$$
|u_{p+1}\rangle:=\frac{|y\rangle}{\sqrt{\langle y|y\rangle}}
$$

$|y\rangle=0$ なら、何も加えません。この操作を、グラム・シュミットの直交化の1回の操作と呼びました。

1回の操作について導いた結果は、2つです。1つ目は、操作のあとの組が正規直交であることです。操作のあとの組の本数を $p'$ と書くと（$|y\rangle\neq0$ なら $p'=p+1$、$|y\rangle=0$ なら $p'=p$）、次の式が成り立ちます（$\delta_{ji}$ はクロネッカーのデルタで、上の証明の $\delta$ とは別です）。

$$
\langle u_j|u_i\rangle=\delta_{ji}\qquad(i,j=1,\dots,p')
$$

2つ目は、$|x\rangle$ が操作のあとの組の線形結合になることです。(XIV-3) を移項して、$|y\rangle\neq0$ のときと $|y\rangle=0$ のときに分けて、次の式を得ます。

$$
|x\rangle=\sum_{i=1}^p\langle u_i|x\rangle\,|u_i\rangle+\sqrt{\langle y|y\rangle}\,|u_{p+1}\rangle\qquad(|y\rangle\neq0)
$$

$$
|x\rangle=\sum_{i=1}^p\langle u_i|x\rangle\,|u_i\rangle\qquad(|y\rangle=0)
$$

その導出で使った内積の性質は、次の3つです。1つ目は、2つ目のベクトルについて線形であることです。$\alpha,\beta$ は複素数で、$|\alpha\psi_1+\beta\psi_2\rangle$ は $\alpha|\psi_1\rangle+\beta|\psi_2\rangle$ のことです。

$$
\langle\phi|\alpha\psi_1+\beta\psi_2\rangle=\alpha\langle\phi|\psi_1\rangle+\beta\langle\phi|\psi_2\rangle
$$

2つ目は、2つのベクトルを入れ替えると複素共役になることです。

$$
\langle\psi|\phi\rangle=\langle\phi|\psi\rangle^\ast
$$

1つ目のベクトルの係数についても、この2つから分かります。1つ目の性質の式の両辺の複素共役をとります。

$$
\langle\phi|\alpha\psi_1+\beta\psi_2\rangle^\ast=\alpha^\ast\langle\phi|\psi_1\rangle^\ast+\beta^\ast\langle\phi|\psi_2\rangle^\ast
$$

2つ目の性質で、両辺の内積をすべて入れ替えると、1つ目のベクトルの係数は複素共役になります。

$$
\langle\alpha\psi_1+\beta\psi_2|\phi\rangle=\alpha^\ast\langle\psi_1|\phi\rangle+\beta^\ast\langle\psi_2|\phi\rangle
$$

3つ目は、零ベクトルでないベクトルのノルムの2乗が正であることです（$\mathbb C^n$ では、成分の式から確かめました）。

$$
\langle\phi|\phi\rangle>0\qquad(|\phi\rangle\neq0)
$$

実数値の関数の積分の内積では、1つ目と2つ目は、次の形で成り立ちます（$f,g,g_1,g_2$ は区間 $[-1,1]$ の実数値の連続関数で、$\alpha,\beta$ は実数です）。1つ目は、$f(t)$ を括弧の中に掛けてから、積分の線形性で分けます。

$$
\begin{aligned}
\langle f,\alpha g_1+\beta g_2\rangle&=\int_{-1}^1f(t)\big(\alpha g_1(t)+\beta g_2(t)\big)\,dt=\int_{-1}^1\big(\alpha f(t)g_1(t)+\beta f(t)g_2(t)\big)\,dt\\
&=\alpha\int_{-1}^1f(t)g_1(t)\,dt+\beta\int_{-1}^1f(t)g_2(t)\,dt=\alpha\langle f,g_1\rangle+\beta\langle f,g_2\rangle
\end{aligned}
$$

2つ目は、各点で $f(t)g(t)=g(t)f(t)$ であることから出ます。

$$
\langle g,f\rangle=\int_{-1}^1g(t)f(t)\,dt=\int_{-1}^1f(t)g(t)\,dt=\langle f,g\rangle
$$

実数値なので、入れ替えても値は変わらず、複素共役は要りません。1つ目の関数の係数については、$\mathbb C^n$ と同じように、1つ目の性質の式の内積を、2つ目の性質ですべて入れ替えます。係数は複素共役にならず、そのまま出ます。

$$
\langle\alpha g_1+\beta g_2,f\rangle=\alpha\langle g_1,f\rangle+\beta\langle g_2,f\rangle
$$

3つ目は、上で示した、連続関数 $f\neq0$ なら $\langle f,f\rangle>0$ であることです。

1回の操作では、内積のほかに、ベクトルの和とスカラー倍を使います。ここでは、スカラーは実数です。区間 $[-1,1]$ の実数値の連続関数の全体を、$C([-1,1];\mathbb R)$ と書きます。$C$ は、連続を表す英語 continuous の頭文字です。$[-1,1]$ は、変数 $t$ が動く範囲（定義域）で、$\mathbb R$ は、関数の値が入る集合です。関数の和とスカラー倍は、各点の値の和と、各点の値に $\alpha$ を掛けたもので定めます（$f,g\in C([-1,1];\mathbb R)$、$\alpha\in\mathbb R$ です）。

$$
(f+g)(t):=f(t)+g(t),\qquad(\alpha f)(t):=\alpha f(t)\qquad(-1\le t\le1)
$$

連続関数の和とスカラー倍は、連続関数です。零ベクトルにあたるのは、どの点でも値が $0$ の関数で、$0$ と書きます。ベクトルの和とスカラー倍には、次の8つの規則があります（$\mathbb C^n$ では、スカラーは複素数で、規則は成分ごとの複素数の計算から成り立ちます。ここでは、$f,g,h\in C([-1,1];\mathbb R)$、$\alpha,\beta\in\mathbb R$ です）。

$$
\begin{aligned}
&f+g=g+f,\qquad(f+g)+h=f+(g+h),\qquad f+0=f,\qquad f+(-1)f=0,\\
&\alpha(f+g)=\alpha f+\alpha g,\qquad(\alpha+\beta)f=\alpha f+\beta f,\qquad\alpha(\beta f)=(\alpha\beta)f,\qquad1f=f
\end{aligned}
$$

各点 $t$ では、両辺の値はどれも実数の計算なので、実数の規則から、どの点でも両辺の値が等しくなります。たとえば、1つ目の分配法則は、次のとおりです。

$$
\big(\alpha(f+g)\big)(t)=\alpha\big(f(t)+g(t)\big)=\alpha f(t)+\alpha g(t)=(\alpha f+\alpha g)(t)
$$

和とスカラー倍ができて、この8つの規則が成り立つ集合を、ベクトル空間と呼び、その元をベクトルと呼びます。$C([-1,1];\mathbb R)$ は、スカラーが実数のベクトル空間で、1つ1つの関数が、そのベクトルです。成分を並べて書けなくても、ベクトルです。

1回の操作の導出で使ったのは、この和とスカラー倍の規則と、内積の3つの性質だけです。操作で作る関数（$|y\rangle$ にあたる関数と、それを規格化した関数）も、連続関数の和とスカラー倍なので、$C([-1,1];\mathbb R)$ に入ります。したがって、1回の操作の2つの結果は、$C([-1,1];\mathbb R)$ でも成り立ちます。

1回の操作の前提は、2つです。1つ目は、操作の前の組 $u_1,\dots,u_p$（関数なので、ケットを付けずに書きます）が1本以上（$p\ge1$）で、正規直交であること、つまり次の式が成り立つことです。

$$
\langle u_j,u_i\rangle=\delta_{ji}\qquad(i,j=1,\dots,p)
$$

2つ目は、$|x\rangle$ にあたる関数 $x$ が、$C([-1,1];\mathbb R)$ に入ることです。1回の操作の1つ目の結果から、操作のあとの組も、$p$ を $p'$ に代えて同じ式を満たします（$p'$ は操作のあとの組の本数で、$y\neq0$ なら $p'=p+1$、$y=0$ なら $p'=p$ です）。したがって $p'\ge p\ge1$ で、操作のあとの組を、そのまま次の回の操作の前の組にできます。次の回の $x$ も $C([-1,1];\mathbb R)$ から選べば、次の回の操作の前提を満たします。

前提の2つ目のとおり、各回の $x$ は、$C([-1,1];\mathbb R)$ の関数なら、どれを選んでも操作できます。ただし、ここで作りたいのは、$y\neq0$ の回が限りなく続く例です。そこで、$y=0$ になるのがどんな $x$ のときかを調べます。

ここからは関数で残りを表します。(XIV-3) と同じ引き算を関数の内積で書けば、

$$
y=x-\sum_{i=1}^p\langle u_i,x\rangle\,u_i.\tag{XV-2}
$$

$x$ が操作の前の組の線形結合 $x=\sum_{i=1}^pc_iu_i$（$c_i\in\mathbb R$）のときを考えます。$u_j$（$j=1,\dots,p$）との内積は、内積の1つ目の性質（2つ目の関数についての線形性）で和の各項に分かれ、前提の1つ目の式 $\langle u_j,u_i\rangle=\delta_{ji}$ で $i=j$ の項だけが残ります。

$$
\langle u_j,x\rangle=\sum_{i=1}^pc_i\langle u_j,u_i\rangle=\sum_{i=1}^pc_i\,\delta_{ji}=c_j
$$

これを $y$ の式に入れると、$y$ は $0$ になり、組に何も加わりません。

$$
y=x-\sum_{i=1}^p\langle u_i,x\rangle\,u_i=\sum_{i=1}^pc_iu_i-\sum_{i=1}^pc_iu_i=0
$$

逆に、$y=0$ なら、$y$ の式の右辺が $0$ なので、$x=\sum_{i=1}^p\langle u_i,x\rangle\,u_i$ で、$x$ は前の組の線形結合です。したがって、$y\neq0$ になるのは、$x$ が前の組の線形結合で書けないときです。そこで、各回の $x$ には、その回の前の組の線形結合で書けない関数を選びます。

<a id="p15-2"></a>

## 2. 単項式を直交化する

$|x\rangle$ にする関数には、$t$ のべきを、次数の低い順に使います。それらを順に $\chi_0,\chi_1,\chi_2,\dots$ と書きます。

$$
\chi_k(t)=t^k\qquad(k=0,1,2,\dots;\ -1\le t\le1)\tag{XV-3}
$$

最初の3つは、次の関数です。

$$
\chi_0(t)=1,\qquad\chi_1(t)=t,\qquad\chi_2(t)=t^2
$$

**単項式の連続性**　$\chi_0$ は定数関数です。$k\ge1$ では、$t,u\in[-1,1]$ に対して

$$
t^k-u^k=(t-u)\sum_{j=0}^{k-1}t^{k-1-j}u^j .
$$

右辺の括弧を開くと、$t^k$ と $-u^k$ の間の項は隣どうしで打ち消し合います。和の各項の絶対値は $1$ 以下なので、$|\chi_k(t)-\chi_k(u)|\le k|t-u|$ です。任意の $\varepsilon>0$ に対して $|t-u|<\varepsilon/k$ とすれば、関数値の差の絶対値は $\varepsilon$ 未満になります。端点でも同じ評価が使えます。したがって、どの $\chi_k$ も $C([-1,1];\mathbb R)$ に入り、前提の2つ目を満たします。

**関連資料**　[連続性と微分可能性（Part III §1）](../01_基礎・ベクトル解析/functions_linear_maps_derivatives_integrals.md#p3-1)

![χ0、χ1、χ2 のグラフ](figures/mp22_power_functions.png)

*$\chi_0,\chi_1,\chi_2$ のグラフです。どの関数も、区間の各点 $t$ に値を1つずつ対応させます。たとえば $t=0.5$（点線）での値は、$\chi_0(0.5)=1$、$\chi_1(0.5)=0.5$、$\chi_2(0.5)=0.25$ です。*

1回の操作は、1本以上の正規直交な組から始めると決めました（操作の前の組の本数を $p$ と書くと、$p\ge1$）。最初の $\chi_0$ のときは、組がまだないので、1回の操作は使わず、$\chi_0$ を規格化して初めの組にします。$\chi_0$ のノルムの2乗は、次のとおりです。

$$
\langle\chi_0,\chi_0\rangle=\int_{-1}^11\cdot1\,dt=2
$$

$\chi_0$ を $\sqrt2$ で割って規格化した関数を、$e_0$ とします。

$$
e_0(t)=\frac{\chi_0(t)}{\sqrt2}=\frac1{\sqrt2}
$$

$e_0$ のノルムの2乗は、次のとおり $1$ です。

$$
\langle e_0,e_0\rangle=\int_{-1}^1\frac12\,dt=1
$$

したがって、$e_0$ の1本は正規直交な組で、1回の操作の前提（$p\ge1$）を満たします。

そのあとは、$k=1,2,\dots$ の順に、組と $\chi_k$ で1回の操作を行います。$\chi_k$ の回の前の組が $e_0,\dots,e_{k-1}$ の $k$ 本のときを考えます（$e_0$ は上で規格化した関数で、$i\ge1$ の $e_i$ は、$\chi_i$ の回でその回の $y$ を規格化して加えた関数です）。$|y\rangle$ の定義は、次の式でした。

$$
|y\rangle:=|x\rangle-\sum_{i=1}^p\langle u_i|x\rangle\,|u_i\rangle\qquad\text{(XIV-3) の再掲}
$$

$|y\rangle$ を $y$ に、$|x\rangle$ を $\chi_k$ に、$|u_i\rangle$ を $e_{i-1}$ に、$p$ を $k$ に、$\langle u_i|x\rangle$ を $\langle e_{i-1},\chi_k\rangle$ に置き換えます。

$$
y=\chi_k-\sum_{i=1}^{k}\langle e_{i-1},\chi_k\rangle\,e_{i-1}
$$

和の中の $i-1$ を、改めて添字 $i$ と書くと、$i$ は $0$ から $k-1$ まで動きます。

$$
y=\chi_k-\sum_{i=0}^{k-1}\langle e_i,\chi_k\rangle\,e_i
$$

この $y$ が $0$ でないことを、$k$ について順に示します。$\chi_k$ の回の前の組 $e_0,\dots,e_{k-1}$ が、どれも $k-1$ 次以下の多項式であるとします。$k=1$ では、組は $e_0$ だけで、$e_0$ は定数（$0$ 次の多項式）なので、成り立っています。

和の部分を $r$ と書きます。

$$
r=\sum_{i=0}^{k-1}\langle e_i,\chi_k\rangle\,e_i
$$

$r$ は、$k-1$ 次以下の多項式のスカラー倍の和なので、$k-1$ 次以下の多項式です。したがって、$y$ は次の形の多項式です。

$$
y(t)=t^k-r(t)
$$

$y$ を $k$ 回微分します。$t^j$（$j\ge1$）を1回微分すると $j\,t^{j-1}$ になり、次数が1つ下がります。定数（$j=0$）は、1回の微分で $0$ になります。$t^k$ は、$k$ 回微分すると定数 $k!$ になります。$j\le k-1$ の $t^j$ は、$j$ 回の微分で定数になり、その次の微分で $0$ になるので、$k$ 回微分すると $0$ です。

$$
\frac{d^k}{dt^k}t^k=k(k-1)\cdots1=k!,\qquad\frac{d^k}{dt^k}t^j=0\quad(j=0,1,\dots,k-1)
$$

したがって、$r$ の $k$ 回微分は $0$ で、$y$ の $k$ 回微分は次のとおりです。

$$
\frac{d^k}{dt^k}y(t)=k!-0=k!
$$

もし $y=0$（区間のどの点でも値が $0$）なら、$-1<t<1$ のどの点でも、$y$ の $k$ 回微分も $0$ です。ところが、上の式では $k!\neq0$ なので、$y\neq0$ です。$y$ は多項式なので、$\chi_k$ と同じく $C([-1,1];\mathbb R)$ に入り、内積の3つ目の性質（零ベクトルでないベクトルのノルムの2乗は正）から、$\langle y,y\rangle>0$ です。

$y$ を $\sqrt{\langle y,y\rangle}$ で割って規格化した関数を $e_k$ として、組に加えます。$y$ は $t^k$ の係数が $1$ の $k$ 次の多項式なので、$e_k$ も $k$ 次の多項式です。したがって、次の $\chi_{k+1}$ の回の前の組 $e_0,\dots,e_k$ は、どれも $k$ 次以下の多項式で、同じ議論ができます。こうして、どの回でも $y\neq0$ になり、組は限りなく伸びます。

証明はここまでです。ここからは、具体的な値を当てはめて確かめます。$k=1,2$ の回を、上の証明と同じ手順（$r$ の係数、$y=t^k-r$、$k$ 回微分、$\langle y,y\rangle$、規格化）で計算し、$y$ が $0$ にならないことを実際の式で見ます。求めた $e_1$ は、このあとの関数を座標で書く例で使い、$e_1,e_2$ は、よく知られた多項式との比較で使います。$k=0$ の $e_0$ は、上で求めた $e_0(t)=1/\sqrt2$ です。

**$k=1$ の回**：前の組は $e_0$ だけなので、$r$ は $i=0$ の項だけです。

$$
r=\langle e_0,\chi_1\rangle\,e_0
$$

係数は、$e_0$ と $\chi_1$ の内積です。$\chi_1(t)=t$ は奇関数なので、$-1$ から $1$ までの積分は $0$ です。

$$
\langle e_0,\chi_1\rangle=\frac1{\sqrt2}\int_{-1}^1t\,dt=0
$$

したがって $r=0$ で、$y(t)=t$ です。1回微分すると $1=1!$ で、上の証明のとおりです。ノルムの2乗は、次のとおりです。

$$
\langle y,y\rangle=\int_{-1}^1t^2\,dt=\Big[\frac{t^3}3\Big]_{-1}^1=\frac23
$$

$\sqrt{2/3}$ で割って規格化し、組に加えます。

$$
e_1(t)=\frac{t}{\sqrt{2/3}}=\sqrt{\frac32}\,t
$$

$e_1$ のノルムの2乗は、次のとおり $1$ です。

$$
\langle e_1,e_1\rangle=\frac32\int_{-1}^1t^2\,dt=\frac32\cdot\frac23=1
$$

**$k=2$ の回**：前の組は $e_0,e_1$ なので、$r$ は $i=0,1$ の2つの項の和です。

$$
r=\langle e_0,\chi_2\rangle\,e_0+\langle e_1,\chi_2\rangle\,e_1
$$

係数を1つずつ計算します。$e_0(t)\chi_2(t)=t^2/\sqrt2$ なので、1つ目の係数は次のとおりです。

$$
\langle e_0,\chi_2\rangle=\frac1{\sqrt2}\int_{-1}^1t^2\,dt=\frac1{\sqrt2}\cdot\frac23=\frac{\sqrt2}3
$$

$e_1(t)\chi_2(t)=\sqrt{3/2}\,t^3$ で、$t^3$ は奇関数なので、2つ目の係数は $0$ です。

$$
\langle e_1,\chi_2\rangle=\sqrt{\frac32}\int_{-1}^1t^3\,dt=0
$$

したがって、$r$ は定数で、$y$ は次のとおりです。

$$
r(t)=\frac{\sqrt2}3\cdot\frac1{\sqrt2}+0=\frac13,\qquad y(t)=t^2-\frac13
$$

2回微分すると $2=2!$ で、上の証明のとおりです。ノルムの2乗は、$y(t)^2$ を展開して、項ごとに積分します（$\int_{-1}^1t^4\,dt=\frac25$、$\int_{-1}^1t^2\,dt=\frac23$、$\int_{-1}^1dt=2$）。

$$
\langle y,y\rangle=\int_{-1}^1\Big(t^4-\frac23t^2+\frac19\Big)dt=\frac25-\frac23\cdot\frac23+\frac19\cdot2=\frac{18}{45}-\frac{20}{45}+\frac{10}{45}=\frac8{45}
$$

$\sqrt{8/45}$ で割って規格化し、組に加えます。$\sqrt{45/8}\cdot\frac13=\sqrt{\frac{45}{72}}=\sqrt{\frac58}$ なので、次のとおりです。

$$
e_2(t)=\sqrt{\frac{45}8}\Big(t^2-\frac13\Big)=\sqrt{\frac58}\,\big(3t^2-1\big)
$$

求めた $e_0,e_1$ を使って、関数をスカラーの組（座標）で書く例を見ます。基底を選ぶと、関数を座標で書けます。ここでは、1次以下の多項式、つまり $a+bt$（$a,b\in\mathbb R$）の形の関数だけを考えます。その全体を $V$ と書きます。$V$ の関数の和とスカラー倍も $V$ に入るので、$V$ は $C([-1,1];\mathbb R)$ の部分空間で、それ自体がベクトル空間です。$V$ の関数は、$\chi_0(t)=1$、$\chi_1(t)=t$ の線形結合です。たとえば、関数 $f(t)=3+4t$ は、次のように書けます。

$$
f=3\chi_0+4\chi_1
$$

$\chi_0,\chi_1$ を $V$ の基底としたときの $f$ の座標は、$(3,4)$ です。同じ $f$ を、正規直交な $e_0,e_1$ で書きます。上で求めた $e_0=\chi_0/\sqrt2$、$e_1=\sqrt{3/2}\,\chi_1$ から、$\chi_0=\sqrt2\,e_0$、$\chi_1=\sqrt{2/3}\,e_1$ なので、これを代入します。

$$
f=3\sqrt2\,e_0+4\sqrt{\tfrac23}\,e_1
$$

$e_0,e_1$ も $V$ の基底で、それを基底としたときの座標は、$(3\sqrt2,\,4\sqrt{2/3})$ です。正規直交な基底では、座標は内積で求まります。$f=c_0e_0+c_1e_1$（$c_0,c_1\in\mathbb R$）と $e_j$（$j=0,1$）の内積をとると、内積の1つ目の性質と、$\langle e_j,e_i\rangle=\delta_{ji}$ から、次のとおりです。

$$
\langle e_j,f\rangle=c_0\langle e_j,e_0\rangle+c_1\langle e_j,e_1\rangle=c_j
$$

実際に、内積は次のとおりで、上の座標と同じ値です。

$$
\langle e_0,f\rangle=\frac1{\sqrt2}\int_{-1}^1(3+4t)\,dt=\frac6{\sqrt2}=3\sqrt2,\qquad\langle e_1,f\rangle=\sqrt{\frac32}\int_{-1}^1(3t+4t^2)\,dt=\sqrt{\frac32}\cdot\frac83=4\sqrt{\frac23}
$$

基底を変えると、座標は変わりますが、$f$ そのもの（ベクトル）は同じです。$\mathbb C^n$ のベクトルの成分が、基底ごとに変わるのと同じです。

<a id="p15-3"></a>

## 3. 直交射影が誤差を最小にする理由

$V$ の関数は、$e_0,e_1$ の2つの項の和で書けました。$C([-1,1];\mathbb R)$ の関数を、上で作った $e_0,e_1,e_2,\dots$ で同じように書こうとすると、有限個の和では足りません。理由は次のとおりです。

まず、有限個の和で書ける関数は、多項式に限られます。$0$ 以上の整数 $N$ を1つ決めて（この項目の残りでは、$N$ を、和に使う $e_k$ の番号の上限として使います。本書の初めの、候補の個数 $N$ とは別です）、$e_0,\dots,e_N$ の和 $c_0e_0+\dots+c_Ne_N$（$c_0,\dots,c_N\in\mathbb R$）を考えます。上で示したとおり $e_k$ は $k$ 次の多項式なので、この和は、$N$ 次以下の多項式のスカラー倍の和で、$N$ 次以下の多項式です。

ところが、$C([-1,1];\mathbb R)$ には、多項式でない関数があります。たとえば $|t|$ は連続です（区間の2点 $t,t'$ について $\big||t'|-|t|\big|\le|t'-t|$ なので、$t'$ が $t$ に近づくと、$|t'|$ は $|t|$ に近づきます）。一方、$|t|$ は $t=0$ で微分できないので、多項式ではありません（多項式はどの点でも微分できます）。したがって、$|t|$ は、$N$ をいくつにとっても、$e_0,\dots,e_N$ の和では書けません。

有限個で足りなければ、無限個の項の和を考えることになります。その準備として、項を $e_0,\dots,e_N$ までに限り、係数を内積で決めた和を作って、その性質を調べます。$f\in C([-1,1];\mathbb R)$ と、$0$ 以上の整数 $N$ に対して、グラム・シュミットの直交化の和 $r$（前の組の各 $e_i$ への成分の和）と同じ形の和を、$s_N$ と書きます。

$$
s_N=\sum_{k=0}^N\langle e_k,f\rangle\,e_k\tag{XV-4}
$$

$f-s_N$ は、直交化の $y$（$\chi_k$ から $r$ を引いた残り）と同じく、$e_0,\dots,e_N$ のどれとも直交します。$e_j$（$j=0,\dots,N$）との内積をとると、内積の1つ目の性質と、正規直交であること $\langle e_j,e_k\rangle=\delta_{jk}$（$j=k$ なら $1$、$j\neq k$ なら $0$）から、次のとおりです。

$$
\langle e_j,f-s_N\rangle=\langle e_j,f\rangle-\sum_{k=0}^N\langle e_k,f\rangle\,\langle e_j,e_k\rangle=\langle e_j,f\rangle-\langle e_j,f\rangle=0
$$

つまり、$s_N$ は、$f$ から $e_0,\dots,e_N$ の向きの成分をすべて取り出した和です。$f$ が $V$ の関数なら、上の座標の例のとおり、$s_1=f$ です。

この直交性と、$e_0,\dots,e_N$ が正規直交であることから、$f$ の分け方について、次のことが言えます。

> $f$ を、$e_0,\dots,e_N$ の線形結合で書ける関数 $v$ と、$e_0,\dots,e_N$ のどれとも直交する（各 $e_j$ との内積が $0$ の）関数 $z$ の和 $f=v+z$ に分ける分け方は、ちょうど一通りあり、それは $v=s_N$、$z=f-s_N$ である。

この分け方を、$f$ の**直交分解**と呼びます。

まず、$v=s_N$、$z=f-s_N$ が条件を満たすことは、上で見ました。$s_N$ は $e_0,\dots,e_N$ の線形結合で、$f-s_N$ は $\langle e_j,f-s_N\rangle=0$（$j=0,\dots,N$）を満たします。和は $s_N+(f-s_N)=f$ です。

次に、分け方がほかにないことを示します。条件を満たす分け方 $f=v+z$ が、どれでもよいので1つあったとします。$v$ は線形結合なので、$v=\sum_{k=0}^Nc_ke_k$（$c_k\in\mathbb R$）と書けます。$f=v+z$ の両辺と $e_j$（$j=0,\dots,N$）の内積をとります。内積の1つ目の性質（2つ目の関数について線形）で右辺を分け、$\langle e_j,e_k\rangle=\delta_{jk}$ と、$z$ の条件 $\langle e_j,z\rangle=0$ を使うと、次のとおりです。

$$
\langle e_j,f\rangle=\sum_{k=0}^Nc_k\,\langle e_j,e_k\rangle+\langle e_j,z\rangle=c_j+0=c_j
$$

これが $j=0,\dots,N$ のすべてで成り立つので、$v$ の係数は $c_j=\langle e_j,f\rangle$ に決まり、$v=s_N$ です。$z$ も $z=f-v=f-s_N$ に決まります。

$f$ との内積を係数にした和 $s_N$ は、残りが $e_0,\dots,e_N$ のどれとも直交するように $f$ を分ける、ただ一つの選び方だということです。直交化で $\chi_k$ を、前の組の成分の和 $r$ と残りの $y$ に分けたのも、同じ直交分解です（上の主張で、$f$ を $\chi_k$ に、$N$ を $k-1$ に替えると、$v=r$、$z=y$ です）。ただし、直交化では残りの $y$ を新しい向きとして組に加えました。ここでは成分の和 $s_N$ のほうを、このあと、$f$ に近い和として調べます。

$|t|$ のように、$f$ が $e_0,\dots,e_N$ の和でちょうど書けないときは、残りの $f-s_N$ は $0$ になりません。そのとき、$s_N$ が $f$ にどれだけ近いか、また、係数を別に選んだ和と比べて近いのかを調べます。そのために、2つの関数がどれだけ近いかを測る量を決めます。$C([-1,1];\mathbb R)$ の2つの関数について、差のノルムの2乗を、2つの関数の**離れ具合**と呼びます。$\mathbb C^n$ では、2つのベクトルの差のノルムの2乗は、成分の差の絶対値の2乗の和でした。この項目の内積は積分なので、離れ具合は、各点での値の差の2乗を、区間全体で積分したものになります。

離れ具合は $0$ 以上の実数で、$0$ になるのは2つの関数が同じときだけです（差が零でない連続関数なら、内積の3つ目の性質から、そのノルムの2乗は正です）。離れ具合が小さいほど、2つの関数は近いと考えます。ここでの「近い」は、差の2乗の積分が小さいという意味です。幅の狭い突起のように、1点で値の差が大きくても、その幅が狭ければ、積分は小さくなります。

比べる相手は、$e_0,\dots,e_N$ の線形結合で書ける関数です。そのような関数を $g$ と書きます。

$$
g=\sum_{k=0}^Nd_k\,e_k\qquad(d_k\in\mathbb R)\tag{XV-5}
$$

$s_N=\sum_{k=0}^N\langle e_k,f\rangle\,e_k$ は、$g$ の係数 $d_k$ を $\langle e_k,f\rangle$ にしたものです。$f$ と $g$ の離れ具合は、次のとおりです。

$$
\langle f-g,f-g\rangle=\int_{-1}^1(f-g)^2\,dt
$$

$f-s_N$ の直交性から、$s_N$ について2つのこと（$f$ との離れ具合が $\langle f,f\rangle$ と係数 $\langle e_k,f\rangle$ から求まること、$e_0,\dots,e_N$ の線形結合のなかで $s_N$ が $f$ に最も近いこと）が分かります。そのために、まず $f-g$ を、$s_N$ との差で書き直します。直交分解 $f=s_N+(f-s_N)$ の両辺から $g$ を引きます。

$$
f-g=s_N+(f-s_N)-g
$$

右辺の項を並べ替えて、$f-s_N$ と $s_N-g$ の和にまとめます。

$$
f-g=(f-s_N)+(s_N-g)
$$

このあと、$f-g$ の2乗を、$s_N$ を引いた2つの関数 $f-s_N$ と $g-s_N$ の差の2乗として展開します。$f-s_N$ は $e_0,\dots,e_N$ と直交し、$g-s_N$ は $e_0,\dots,e_N$ の線形結合なので、展開の中央の項を直交性で消せるからです。そのために、2つ目の括弧から $-1$ をくくり出して、$s_N-g=-(g-s_N)$ と書きます。

$$
f-g=(f-s_N)-(g-s_N)
$$

右辺の2つの括弧は、$f$ と $g$ から、それぞれ $s_N$ を引いた関数です。これを、$\tilde f,\tilde g$ と書きます（チルダは、$s_N$ を引いた関数の印です。この2つの記号は、離れ具合 $\langle f-g,f-g\rangle$ が $\langle f-s_N,f-s_N\rangle$ と $\langle g-s_N,g-s_N\rangle$ の和に分かれることを導くまでの間だけ使います）。

$$
\tilde f=f-s_N,\qquad\tilde g=g-s_N
$$

この記号で書くと、$f-g$ は $\tilde f$ と $\tilde g$ の差です。

$$
f-g=\tilde f-\tilde g
$$

$\tilde f$ は、直交分解の残り $f-s_N$ なので、$e_0,\dots,e_N$ のどれとも直交します。$\tilde g$ は、$g$ と $s_N$ の式から、係数の差を係数にした $e_0,\dots,e_N$ の線形結合です（この2つのことを、あとで展開の中央の項を求めるときに使います）。

$$
\tilde g=\sum_{k=0}^Nd_k\,e_k-\sum_{k=0}^N\langle e_k,f\rangle\,e_k=\sum_{k=0}^N\big(d_k-\langle e_k,f\rangle\big)e_k
$$

$f-g=\tilde f-\tilde g$ を離れ具合の積分に入れ、積分の中の $(\tilde f-\tilde g)^2$ を展開します。

$$
\langle f-g,f-g\rangle=\int_{-1}^1\big(\tilde f-\tilde g\big)^2\,dt=\int_{-1}^1\big(\tilde f^2-2\tilde f\,\tilde g+\tilde g^2\big)\,dt
$$

積分を3つに分けると、3つの積分は、それぞれ内積で書けます。

$$
\langle f-g,f-g\rangle=\int_{-1}^1\tilde f^2\,dt-2\int_{-1}^1\tilde f\,\tilde g\,dt+\int_{-1}^1\tilde g^2\,dt=\langle\tilde f,\tilde f\rangle-2\langle\tilde f,\tilde g\rangle+\langle\tilde g,\tilde g\rangle
$$

中央の項の内積 $\langle\tilde f,\tilde g\rangle$ を求めます。$\tilde g$ の式を入れて、内積の1つ目の性質（2つ目の関数の和とスカラー倍に分けられる）で和に分けます。

$$
\langle\tilde f,\tilde g\rangle=\sum_{k=0}^N\big(d_k-\langle e_k,f\rangle\big)\langle\tilde f,e_k\rangle
$$

各項の内積を、2つ目の性質（入れ替えても値は同じ）で $\langle e_k,\tilde f\rangle=\langle e_k,f-s_N\rangle$ に替えます。これは $f-s_N$ の直交性から $0$ なので、和の各項が $0$ です。

$$
\langle\tilde f,\tilde g\rangle=\sum_{k=0}^N\big(d_k-\langle e_k,f\rangle\big)\langle e_k,f-s_N\rangle=0
$$

中央の項が $0$ なので、次の式が成り立ちます。

$$
\langle f-g,f-g\rangle=\langle\tilde f,\tilde f\rangle+\langle\tilde g,\tilde g\rangle
$$

$\tilde f,\tilde g$ をもとの式に戻すと、$f$ と $g$ の離れ具合は、$f$ と $s_N$ の離れ具合と、$g$ と $s_N$ の離れ具合の和に分かれます（$\tilde f,\tilde g$ を使うのは、ここまでです）。

$$
\langle f-g,f-g\rangle=\langle f-s_N,f-s_N\rangle+\langle g-s_N,g-s_N\rangle
$$

この式を使って、まず、$e_0,\dots,e_N$ の線形結合のなかで $s_N$ が $f$ に最も近いことを示します。右辺の第2項は、$g$ と $s_N$ の離れ具合です。離れ具合は $0$ 以上で、$0$ になるのは2つの関数が同じときだけなので、第2項は $0$ 以上で、$0$ になるのは $g=s_N$ のときだけです。したがって、次の不等式が成り立ち、等号は $g=s_N$ のときだけです。

$$
\langle f-g,f-g\rangle\ge\langle f-s_N,f-s_N\rangle\tag{XV-6}
$$

$e_0,\dots,e_N$ の線形結合のなかで、$f$ に最も近いのは $s_N$ です。

残るもう1つは、その最も近い $s_N$ と $f$ の離れ具合 $\langle f-s_N,f-s_N\rangle$ を、$\langle f,f\rangle$ と係数 $\langle e_k,f\rangle$ で書くことです。積分の中の $(f-s_N)^2$ を展開します。

$$
\langle f-s_N,f-s_N\rangle=\int_{-1}^1(f-s_N)^2\,dt=\int_{-1}^1\big(f^2-2f\,s_N+s_N^2\big)\,dt
$$

積分を3つに分けると、3つの積分は、それぞれ内積で書けます。

$$
\langle f-s_N,f-s_N\rangle=\int_{-1}^1f^2\,dt-2\int_{-1}^1f\,s_N\,dt+\int_{-1}^1s_N^2\,dt=\langle f,f\rangle-2\langle f,s_N\rangle+\langle s_N,s_N\rangle
$$

右辺の $\langle f,s_N\rangle$ と $\langle s_N,s_N\rangle$ を、係数で書きます。$\langle f,s_N\rangle$ は、$s_N=\sum_{k=0}^N\langle e_k,f\rangle\,e_k$ を入れて、内積の1つ目の性質（2つ目の関数の和とスカラー倍に分けられる）で和に分け、2つ目の性質（入れ替えても値は同じ）で各項の $\langle f,e_k\rangle$ を $\langle e_k,f\rangle$ に替えます。

$$
\langle f,s_N\rangle=\sum_{k=0}^N\langle e_k,f\rangle\,\langle f,e_k\rangle=\sum_{k=0}^N\langle e_k,f\rangle\,\langle e_k,f\rangle=\sum_{k=0}^N\langle e_k,f\rangle^2
$$

$\langle s_N,s_N\rangle$ の計算には、各 $e_k$（$k=0,\dots,N$）と $s_N$ の内積を使うので、先にそれを求めます。$f-s_N$ の直交性 $\langle e_k,f-s_N\rangle=0$ の左辺を、1つ目の性質で分けると、次の式になります。

$$
\langle e_k,f\rangle-\langle e_k,s_N\rangle=0
$$

移項すると、$e_k$ と $s_N$ の内積は、$e_k$ と $f$ の内積に等しくなります。

$$
\langle e_k,s_N\rangle=\langle e_k,f\rangle\qquad(k=0,\dots,N)
$$

$\langle s_N,s_N\rangle$ は、2つ目の $s_N$ を $\langle f,s_N\rangle$ と同じように和に分け、各項の $\langle s_N,e_k\rangle$ を、2つ目の性質で $\langle e_k,s_N\rangle$ に替えてから、いま求めた $\langle e_k,s_N\rangle=\langle e_k,f\rangle$ を入れます。

$$
\langle s_N,s_N\rangle=\sum_{k=0}^N\langle e_k,f\rangle\,\langle s_N,e_k\rangle=\sum_{k=0}^N\langle e_k,f\rangle\,\langle e_k,s_N\rangle=\sum_{k=0}^N\langle e_k,f\rangle^2
$$

この2つを入れます。

$$
\langle f-s_N,f-s_N\rangle=\langle f,f\rangle-2\sum_{k=0}^N\langle e_k,f\rangle^2+\sum_{k=0}^N\langle e_k,f\rangle^2=\langle f,f\rangle-\sum_{k=0}^N\langle e_k,f\rangle^2\tag{XV-7}
$$

$f$ と $s_N$ の離れ具合は、$\langle f,f\rangle$ と係数から求まります。

この式を求めたのは、$f$ と $s_N$ の離れ具合を、$(f-s_N)^2$ を積分せずに、$\langle f,f\rangle$ と係数 $\langle e_k,f\rangle$ だけで求めるためです。このあとの $|t|$ の例では、この式で離れ具合を計算します。また、この式から、次の2つのことが分かります。

1つ目に、$N$ を1つ増やしても、離れ具合は増えません。$N$ を $N+1$ に替えた式では、右辺の和に $\langle e_{N+1},f\rangle^2$ の項が1つ加わります。残りの $\langle f,f\rangle-\sum_{k=0}^N\langle e_k,f\rangle^2$ は、$N$ のときの離れ具合なので、次のとおりです。

$$
\langle f-s_{N+1},f-s_{N+1}\rangle=\langle f-s_N,f-s_N\rangle-\langle e_{N+1},f\rangle^2\le\langle f-s_N,f-s_N\rangle
$$

最後の不等号は、引いた $\langle e_{N+1},f\rangle^2$ が $0$ 以上であることからです。

2つ目に、係数の2乗の和は、$\langle f,f\rangle$ を超えません。$f$ と $s_N$ の離れ具合は、係数で次のように書けました。

$$
\langle f-s_N,f-s_N\rangle=\langle f,f\rangle-\sum_{k=0}^N\langle e_k,f\rangle^2
$$

左辺の離れ具合は $0$ 以上なので、右辺も $0$ 以上です。右辺の $\sum_{k=0}^N\langle e_k,f\rangle^2$ を移項すると、次の式になります（**ベッセルの不等式**と呼ばれます）。

$$
\sum_{k=0}^N\langle e_k,f\rangle^2\le\langle f,f\rangle
$$

このあと、$N$ を限りなく大きくしたときに、$s_N$ が $f$ に近づくか（離れ具合が $0$ に近づくか）を調べます。$f$ と $s_N$ の離れ具合は、係数で次のように書けました。

$$
\langle f-s_N,f-s_N\rangle=\langle f,f\rangle-\sum_{k=0}^N\langle e_k,f\rangle^2
$$

右辺は、$\langle f,f\rangle$ から係数の2乗の和 $\sum_{k=0}^N\langle e_k,f\rangle^2$ を引いたものです。したがって、$s_N$ が $f$ に近づくか（左辺が $0$ に近づくか）という問いは、係数の2乗の和が $\langle f,f\rangle$ に近づくか、という問いと同じです。

$f(t)=|t|$ で、$k=0,1,2$ の係数を計算します。使う関数は、$e_0(t)=1/\sqrt2$、$e_1(t)=\sqrt{3/2}\,t$、$e_2(t)=\sqrt{5/8}\,(3t^2-1)$ です。$|t|$ は偶関数で、$e_1$ は奇関数なので、積 $|t|\,e_1(t)$ は奇関数で、$\langle e_1,f\rangle=0$ です。偶関数の $-1$ から $1$ までの積分は、$0$ から $1$ までの積分の2倍です。$0\le t\le1$ では $|t|=t$ なので、残りの2つの係数は次のとおりです。

$$
\langle e_0,f\rangle=\frac1{\sqrt2}\cdot2\int_0^1t\,dt=\frac1{\sqrt2},\qquad\langle e_2,f\rangle=\sqrt{\frac58}\cdot2\int_0^1(3t^3-t)\,dt=\sqrt{\frac58}\cdot2\Big(\frac34-\frac12\Big)=\frac12\sqrt{\frac58}
$$

$s_N$ は、$k=0$ から $N$ までの項をすべて足した和として、次のように定めました。

$$
s_N=\sum_{k=0}^N\langle e_k,f\rangle\,e_k
$$

$N=0,1,2$ では、和は次のとおりです。

$$
s_0=\langle e_0,f\rangle\,e_0,\qquad s_1=\langle e_0,f\rangle\,e_0+\langle e_1,f\rangle\,e_1,\qquad s_2=\langle e_0,f\rangle\,e_0+\langle e_1,f\rangle\,e_1+\langle e_2,f\rangle\,e_2
$$

$\langle e_1,f\rangle=0$ なので、$s_1$ と $s_2$ の $\langle e_1,f\rangle\,e_1$ の項は $0$ です。

$$
s_1=\langle e_0,f\rangle\,e_0=s_0,\qquad s_2=\langle e_0,f\rangle\,e_0+\langle e_2,f\rangle\,e_2
$$

$s_1$ は $s_0$ と同じ関数なので、以下では $s_0$ と $s_2$ を計算します。上で求めた係数 $\langle e_0,f\rangle$、$\langle e_2,f\rangle$ と、関数 $e_0(t)$、$e_2(t)$ を入れます。$s_2(t)$ では、続けて $\sqrt{5/8}$ どうしの積を $5/8$ にし、括弧を開いて定数項をまとめます。

$$
s_0(t)=\frac1{\sqrt2}\cdot\frac1{\sqrt2}=\frac12,\qquad s_2(t)=\frac12+\frac12\sqrt{\frac58}\cdot\sqrt{\frac58}\,\big(3t^2-1\big)=\frac12+\frac5{16}\big(3t^2-1\big)=\frac3{16}+\frac{15}{16}t^2
$$

離れ具合は、係数で書いた次の式で求めます。

$$
\langle f-s_N,f-s_N\rangle=\langle f,f\rangle-\sum_{k=0}^N\langle e_k,f\rangle^2
$$

この式に、$\langle f,f\rangle=\int_{-1}^1t^2\,dt=\frac23$ と、係数の2乗 $\langle e_0,f\rangle^2=\frac12$、$\langle e_1,f\rangle^2=0$、$\langle e_2,f\rangle^2=\frac14\cdot\frac58=\frac5{32}$ を代入します。$N=2$ では、和は $k=0,1,2$ の3項です。

$$
\langle f-s_0,f-s_0\rangle=\frac23-\frac12=\frac16,\qquad\langle f-s_2,f-s_2\rangle=\frac23-\Big(\frac12+0+\frac5{32}\Big)=\frac16-\frac5{32}=\frac{16}{96}-\frac{15}{96}=\frac1{96}
$$

**4次と10次の誤差を求める**　高い次数では、直交化した関数を一つずつ書かずに、差が直交するという条件から $s_N$ を直接求められます。(XV-2) では、それまでに作った関数の線形結合を引き、残りを零でない数で割ります。逆に、割った数を掛けてから引いた分を戻せば、元の単項式も表せます。そこで $e_0,\ldots,e_N$ と $1,t,\ldots,t^N$ は同じ空間を張ります。

$f(t)=|t|$ は偶関数です。$s_N(t)$ を $s_N(-t)$ に替えても、積分で $t$ を $-t$ に置き換えれば離れ具合は同じです。(XV-6) の等号を満たす関数は一つなので $s_N(t)=s_N(-t)$ です。$N=2m$ として、偶数次の項だけを使い $s_{2m}(t)=\sum_{j=0}^m a_jt^{2j}$ と書きます。

残り $f-s_{2m}$ は $t^{2i}$ と直交します。$\langle t^{2i},s_{2m}\rangle=\langle t^{2i},f\rangle$ の両辺を、偶関数の積分として $[0,1]$ での積分の2倍にすると、

$$
\sum_{j=0}^m\frac{2a_j}{2i+2j+1}
=2\int_0^1 t^{2i+1}\,dt
=\frac1{i+1}\qquad(i=0,\ldots,m).
$$

たとえば $m=2$ で最初の式は $2a_0+2a_1/3+2a_2/5=1$ です。残りの2式からこの式の $1/3$ 倍、$1/5$ 倍をそれぞれ引き、$a_0$ を消すと、

$$
\frac8{45}a_1+\frac{16}{105}a_2=\frac16,\qquad
\frac{16}{105}a_1+\frac{32}{225}a_2=\frac2{15}.
$$

第2式から第1式の $6/7$ 倍を引き、$a_2$ から順に戻すと $(a_0,a_1,a_2)=(15,210,-105)/128$ です。離れ具合を求めるには、残りが $s_{2m}$ とも直交することを使います。

$$
\begin{aligned}
\langle f-s_{2m},f-s_{2m}\rangle
&=\langle f-s_{2m},f\rangle\\
&=\frac23-\sum_{j=0}^m\frac{a_j}{j+1}.
\end{aligned}
$$

最後の行では、連立方程式の右辺で求めた $\langle t^{2j},f\rangle=1/(j+1)$ を使いました。4次なら $2/3-(15+105-35)/128=1/384$ です。10次でも同じ消去を6本の式に行うと、分母をそろえた係数は

$$
262144\,(a_0,a_1,a_2,a_3,a_4,a_5)
=(14553,945945,-3153150,6432426,-6235515,2263261).
$$

これらを代入すると $\sum_{j=0}^5a_j/(j+1)=1048135/1572864$ なので、差は $(1048576-1048135)/1572864=147/524288$ です。

**関連資料**　[絶対値関数の近似を描くコード（mp23）](figures/make_measurement_projection_figures.py)

| $N$ | $0$ | $2$ | $4$ | $10$ |
|---|---|---|---|---|
| $\langle f-s_N,f-s_N\rangle$ | $\frac16\approx0.167$ | $\frac1{96}\approx0.0104$ | $\frac1{384}\approx0.0026$ | $\frac{147}{524288}\approx0.00028$ |

![|t| と、e_0,…,e_N の和 s_N](figures/mp23_abs_expansion.png)

*$f(t)=|t|$（黒）と、$s_0=\frac12$（灰の破線）、$s_2=\frac3{16}+\frac{15}{16}t^2$（青）、$s_4$（橙）、$s_{10}$（緑）です。$N=0,2,4,10$ の順に、表の離れ具合（差の2乗の積分）は小さくなります。各点での差は、この順に小さくなるとは限りません（$t=1/4$ では、$s_4$ のほうが $s_2$ より $|t|$ から離れています）。$s_N$ は多項式なので、$t=0$ の折れ目は再現できず、$s_{10}(0)\approx0.056$ です。*

この例で分かったことをまとめます。$f(t)=|t|$ では、表のとおり、離れ具合は $N=0,2,4,10$ の順に、$\frac16$ から $\frac{147}{524288}$ まで小さくなりました。これは、$N$ を1つ増やしても離れ具合は増えないこと（離れ具合を係数で書いた式から示しました）と合っています。同じ式で、離れ具合が小さくなることは、係数の2乗の和と $\langle f,f\rangle=\frac23$ との差が小さくなることです。

ただし、計算したのは、有限個の $N$ での値だけです。$N$ を限りなく大きくしたときに、離れ具合が $0$ に近づくかどうかは、これらの値からは決まりません。この問いは、このあと調べます。

$|t|$ の例はここまでです。次に、$e_0,\dots,e_N$ の線形結合のなかで、$f$ との離れ具合が最も小さいのは $s_N$ である、という結果を、データの当てはめの方法と比べます。

**最小二乗法との比較：**

$s_N$ が $f$ に最も近いことは、データの当てはめに使われる**最小二乗法**と同じ形をしています。最小二乗法のうち、線形結合で近似するもの（線形最小二乗法）は、有限個のデータの値を並べたベクトルを、あらかじめ選んだ何本かのベクトルの線形結合で近似する方法で、差の各成分の2乗の和が最小になるように係数を選びます。成分が実数のベクトルでは、差の各成分の2乗の和は差のノルムの2乗なので、この和は、離れ具合 $\int_{-1}^1(f-g)^2\,dt$ で、積分を成分についての和に替えたものです。

$s_N$ が最も近いことと、$f$ と $s_N$ の離れ具合を係数で書く式の証明で使った操作は、どれも内積の3つの性質（2つ目の関数の和とスカラー倍に分けられること、入れ替えても値が同じこと、自分自身との内積が $0$ 以上で、$0$ になるのは零のときだけであること）で言い換えられます。2乗を展開して3つの積分に分ける段は、1つ目と2つ目の性質で $\langle f-g,f-g\rangle$ を3つの内積に分けることにあたります。成分の積の和で書いた内積も、同じ3つの性質を持つので、同じ証明が通ります。

線形最小二乗法では、近似に使うベクトルは正規直交とは限りません。ここでは、組が正規直交な場合について、$f$ を $e_0,\dots,e_N$ の線形結合で近似することとの対応を書きます。最も近い $s_N$ は、$f$ を直交分解したときの、線形結合の部分です。

| 線形最小二乗法 | $e_0,\dots,e_N$ による $f$ の近似 |
|---|---|
| データのベクトル | $f$ |
| 近似に使う正規直交なベクトルの組 | $e_0,\dots,e_N$ |
| 係数を自由に選んだ線形結合 | $g$ |
| 2乗の和を最小にする線形結合（当てはめた値） | $s_N$ |
| 最良の係数 | $\langle e_k,f\rangle$ |
| 残差（データと当てはめた値の差） | $f-s_N$ |
| 残差平方和（最小になった2乗の和） | $\langle f-s_N,f-s_N\rangle=\langle f,f\rangle-\sum_{k=0}^N\langle e_k,f\rangle^2$ |

残差が組のどのベクトルとも直交するという条件から、係数を決める連立方程式を、最小二乗法の**正規方程式**と呼びます。直交分解が一通りであることを示したときに、この連立方程式にあたる計算をしています。線形結合 $v=\sum_{k=0}^Nc_ke_k$ と残り $z=f-v$ について、$f=v+z$ と $e_j$ の内積をとり、$z$ の条件 $\langle e_j,z\rangle=0$ を使った式で、$\langle e_j,e_k\rangle=\delta_{jk}$ を使う前の形は、次のとおりです。

$$
\langle e_j,f\rangle=\sum_{k=0}^Nc_k\,\langle e_j,e_k\rangle\qquad(j=0,\dots,N)
$$

組が正規直交なら、$\langle e_j,e_k\rangle=\delta_{jk}$ から、解は $c_j=\langle e_j,f\rangle$ で、表の最良の係数です。正規直交でない一次独立な組では、組のベクトルどうしの内積が $\delta_{jk}$ にならないので、この連立方程式を解いて係数を求めます。

また、$f$ と $g$ の離れ具合は、残差平方和に $\langle g-s_N,g-s_N\rangle$ を足したものなので、$\langle g-s_N,g-s_N\rangle$ は、最良でない係数を選んだときに、2乗の和がどれだけ増えるかを表します。

**同じ関数を三角関数で近似する**　フーリエ級数でも、正規直交な組を選び、内積で係数を決めます。ここだけ区間を $[-\pi,\pi]$ に替え、$f(t)=|t|$ を次の3本が張る空間に射影します。

$$
u_0(t)=\frac1{\sqrt{2\pi}},\qquad
u_1(t)=\frac{\cos t}{\sqrt\pi},\qquad
u_2(t)=\frac{\sin t}{\sqrt\pi}.
$$

$u_2$ と他の2本との積は奇関数です。$u_0$ と $u_1$ の積の積分も、$\sin\pi=\sin(-\pi)=0$ なので零です。定数 $1$ の積分は $2\pi$、$\cos^2 t$ と $\sin^2 t$ の積分は、倍角の公式で $(1\pm\cos 2t)/2$ と書くとそれぞれ $\pi$ です。これで3本の正規直交性が確かめられました。

定数の項は区間での平均 $2\int_0^\pi t\,dt/(2\pi)=\pi/2$ です。正弦の項は奇関数の積分で消えます。余弦の項では、部分積分から

$$
\int_0^\pi t\cos t\,dt
=[t\sin t]_0^\pi-\int_0^\pi\sin t\,dt
=[\cos t]_0^\pi=-2 .
$$

したがって $\langle u_1,f\rangle u_1(t)=(2/\pi)(-2)\cos t$ です。3本を合わせた射影は

$$
\sum_{j=0}^2\langle u_j,f\rangle u_j(t)=\frac{\pi}{2}-\frac4\pi\cos t .
$$

ここで求めたのは有限個の項による近似です。三角関数の項を増やしたときにどの意味で収束するかは、別に調べる必要があります。

テイラー展開では、展開する点での微分の値から係数を求めます。$|t|$ は $t=0$ で左右の微分係数が異なるので、そこを中心とするテイラー展開を持ちません。内積で係数を決める方法なら、この折れ目を含む区間でも近似を作れます。

**関連資料**　[フーリエ級数と直交展開（Part IX §7）](../01_基礎・ベクトル解析/functions_linear_maps_derivatives_integrals.md#p9-7)

係数を決めて関数やデータを展開する方法は、ほかにも多くあります。主なものを、係数の決め方と組の作り方で並べると、次の図のようになります。各手法の性質と用途は、知られている事実として示し、ここでは導出しません。

![係数の決め方で並べた、主な展開の見取り図](figures/mp25_expansion_map.png)

*横は係数の決め方（A は展開する点での微分の値、B は正規直交な組との内積、C は連立方程式や最適化）、縦は組の作り方です。各箱の中段は組や区間などの特徴、下段は主な用途です。太枠は、この節で比べる五つの方法です。JPEG 2000 が使うウェーブレットは双直交で、係数を求める組と、関数を組み立てる組が別なので、B の正規直交な組の場合とは異なります。*

図の B の列では、(XV-4) と同じく正規直交な組との内積で係数を決めます。どの内積を使うかも指定する必要があります。たとえば複素数を使うとき、内積は第1引数に共役が付く約束でした。単位ベクトル $u$ の方向を $iu$ で表し直しても、その方向への射影は変わりません。

$$
\langle iu,f\rangle(iu)=(-i)\langle u,f\rangle(iu)=\langle u,f\rangle u .
$$

たとえば (XV-1) の第1引数を複素共役にして $u=1/\sqrt2$、$f=1$ とすると、$\langle iu,f\rangle=-i\sqrt2$ なので、これに $iu$ を掛けると $1$ です。第1引数を線形と取り違えると $i^2=-1$ が掛かって $-1$ になります。また、$c=\langle u,f\rangle$ として $\langle cu,cu\rangle=c^\ast c\langle u,u\rangle=|c|^2$ なので、(XV-7) の各項の2乗は複素数では絶対値の2乗になります。

主成分分析は、平均を引いたデータを、組との内積で係数を決めて展開する点は同じですが、そのうえで組そのものをデータから選びます。

本書の $e_0,e_1,\dots$ による展開に、話を戻します。$N$ を限りなく大きくしたとき、$s_N$ が $f$ に近づくかどうかは、直交化が終わらないこと（どの回も $y\neq0$）とは別の問題です。例として、入力を偶数次の $\chi_0,\chi_2,\chi_4,\dots$ だけにします。$\chi_0$ の回は、上と同じく $e_0(t)=1/\sqrt2$ です。$k\ge2$ の偶数 $k$ の回では、$y=t^k-r$ で、$r$ は前の組のスカラー倍の和です。上の証明と同じ議論で、各回に組に加わる関数は、入力と同じ次数の多項式なので、前の組は $k-2$ 次以下の多項式です。したがって、$y$ の $k$ 回微分は $k!$ で、どの回も $y\neq0$ になり、組は限りなく伸びます。

ところが、この組の関数は、どれも偶数次の項だけの多項式で、偶関数です（偶関数の組から作る $r$ は偶関数で、$y=t^k-r$ も偶関数です）。そのため、奇関数の $\chi_1(t)=t$ との内積はどれも $0$ で、$\chi_1$ をこの組の何本目までで展開しても、和は $0$ です。$\chi_1$ との離れ具合は、展開に使う本数によらず次の値で、$0$ に近づきません。

$$
\langle\chi_1-0,\chi_1-0\rangle=\int_{-1}^1t^2\,dt=\frac23
$$

偶数次だけの組の例のように、組の本数が限りなく増えても、組から作る和がどの $f$ にも近づくとは限りません。そこで、どの $f$ にも近づくという条件を、式で定めます。$e_0,e_1,\dots$ に限らない、$C([-1,1];\mathbb R)$ の関数からなる正規直交な組 $\varphi_0,\varphi_1,\varphi_2,\dots$ を考えます。$f\in C([-1,1];\mathbb R)$ に対して、$s_N$ と同じように、組の最初の $N+1$ 本と $f$ との内積を係数にして足した和を、$p_N$ と書きます。

$$
p_N=\sum_{k=0}^N\langle\varphi_k,f\rangle\,\varphi_k\tag{XV-7a}
$$

$C([-1,1];\mathbb R)$ のどの関数 $f$ についても、次の式が成り立つとき、組 $\varphi_0,\varphi_1,\varphi_2,\dots$ は**完全**であるといいます。

$$
\lim_{N\to\infty}\langle f-p_N,f-p_N\rangle=0\tag{XV-7b}
$$

$\lim_{N\to\infty}$ は、$N$ を限りなく大きくしたときに近づく値を表します。離れ具合 $\langle f-p_N,f-p_N\rangle$ は $0$ 以上です。また、$s_N$ の離れ具合を係数で書いた計算で、$e_k$ を $\varphi_k$ に替えると（使ったのは、組が正規直交であることと内積の性質だけです）、次の式になります。

$$
\langle f-p_{N+1},f-p_{N+1}\rangle=\langle f-p_N,f-p_N\rangle-\langle\varphi_{N+1},f\rangle^2\tag{XV-7c}
$$

引く項は $0$ 以上なので、離れ具合は、$N$ を1つ増やしても増えません。そのため、完全性の式は、どの $f$ についても、どんな正の数 $\varepsilon$ に対しても、（$f$ と $\varepsilon$ ごとに選んでよい）ある $N$ で離れ具合が $\varepsilon$ より小さくなることと同じです（増えないので、一度 $\varepsilon$ より小さくなれば、それより大きい $N$ でも小さいままです）。組を $e_0,e_1,\dots$ にとると、$p_N$ は $s_N$ です。

偶数次だけから作った組は、完全ではありません。$f=\chi_1$ では、組の関数との内積はどれも $0$ なので、どの $N$ でも $p_N=0$ です。そのため、離れ具合は $N$ によらず、上で求めた値です。

$$
\langle\chi_1-p_N,\chi_1-p_N\rangle=\langle\chi_1,\chi_1\rangle=\frac23\tag{XV-8}
$$

(XV-8) の右辺は $N$ によらず $2/3$ のままなので、(XV-7b) を満たしません。

**重みを変えると、直交する相手も変わるか**。ここだけ内積を変えて、(XV-8) の例を調べます。$f,g$ は $[-1,1]$ 上の連続な実数値関数とします。まず、同じ閉区間上で連続な重み $\rho$ が内部で正なら、

$$
\langle f,g\rangle_\rho:=\int_{-1}^1f(t)g(t)\rho(t)\,dt \tag{XV-8a}
$$

も内積です。積が連続なのでリーマン積分が存在します。対称性は積の交換、線形性は積分の線形性から従います。$f\ne0$ なら、閉区間のどこかで値が零でありません。その点が端点でも、連続性から内部に $f(t_0)\ne0$ となる点 $t_0$ が取れます。$f(t_0)^2\rho(t_0)>0$ なので、(XV-1) の直後と同じく小区間上でその値の半分を下回らず、積分は正です。

重みの非負性だけでは足りません。$\rho(t)=\max(t,0)$ と $f(t)=\max(-t,0)$ では、$f(-1)=1$ ですが、$t\le0$ で重みが零、$t\ge0$ で $f$ が零です。したがって $f^2\rho$ は全区間で零です。これは重みが負の側の区間全体を無視するためです。

**チェビシェフの重み**。$\rho(t)=1/\sqrt{1-t^2}$ は端点で発散するので、先ほどの連続な重みの議論を直接使えません。そこで両端の手前で積分を止め、それぞれの端点に近づけたときの極限を取ります。これを広義積分といいます。$0<\alpha<\beta<\pi$ とし、$t=\cos\theta$ と置きます。$dt=-\sin\theta\,d\theta$、$\sqrt{1-\cos^2\theta}=\sin\theta>0$ なので、置換積分で負号と積分の向きが打ち消し合います。

$$
\int_{\cos\beta}^{\cos\alpha}\frac{f(t)g(t)}{\sqrt{1-t^2}}\,dt
=\int_\alpha^\beta f(\cos\theta)g(\cos\theta)\,d\theta .
$$

右辺の積分の中身は両端を含めて連続です。積分の上端を変えた関数は連続なので、$\alpha$ を $0$ に、$\beta$ を $\pi$ に独立に近づけられます。こうして (XV-8a) の積分を広義積分と読むと、

$$
\langle f,g\rangle_\rho=\int_0^\pi f(\cos\theta)g(\cos\theta)\,d\theta .\tag{XV-8b}
$$

$\cos\theta$ は $[-1,1]$ のすべての値を取ります。したがって $f\ne0$ なら右辺で $f(\cos\theta)$ も恒等的に零ではなく、(XV-1) と同じ根拠で正定値性が成り立ちます。

$k=0,1,\ldots$ とし、$T_k(\cos\theta)=\cos(k\theta)$ で第一種チェビシェフ多項式を定めます。$[0,\pi]$ で余弦は単調に減るので、一つの $t$ に対応する $\theta$ は一つです。実際に多項式になる理由は、余弦の加法定理で $\cos((k+1)\theta)$ と $\cos((k-1)\theta)$ を足すと分かります。

$$
T_0(t)=1,\quad T_1(t)=t,\quad
T_{k+1}(t)=2tT_k(t)-T_{k-1}(t)\qquad(k\ge1).
$$

初めの2本から掛け算と引き算だけで次の多項式が作れます。さらに加法定理で $2\cos(j\theta)\cos(k\theta)=\cos((j-k)\theta)+\cos((j+k)\theta)$ です。整数 $l\ne0$ なら $\int_0^\pi\cos(l\theta)\,d\theta=[\sin(l\theta)/l]_0^\pi=0$、$l=0$ なら $\pi$ です。したがって (XV-8b) から

$$
\langle T_j,T_k\rangle_\rho=
\begin{cases}
0 & j\ne k,\\
\pi & j=k=0,\\
\pi/2 & j=k\ge1 .
\end{cases}\tag{XV-8c}
$$

各 $T_k$ をそのノルムで割れば正規直交です。この重みは偶関数なので、偶数次だけを選べば、やはり $t$ はどの項とも直交します。その二乗誤差は (XV-8) の $2/3$ から (XV-8c) の $\pi/2$ に変わります。

**同じ関数を定数で近似する例**。$t^2$ に最も近い定数を $c$ とします。残り $t^2-c$ が定数関数 $1$ と直交するとき、(XV-6) の根拠である直交分解により二乗誤差が最小です。$\langle1,t^2-c\rangle=0$ を解くと、$c$ は $\langle1,t^2\rangle$ を $\langle1,1\rangle$ で割った値です。重みを変えたときは $T_2(t)=2t^2-1$ と (XV-8c) を使います。

$$
c=\frac{\int_{-1}^1t^2\,dt}{\int_{-1}^1dt}=\frac{2/3}{2}=\frac13,\qquad
c_\rho=\frac{\langle T_0,(T_0+T_2)/2\rangle_\rho}{\langle T_0,T_0\rangle_\rho}
=\frac{\pi/2}{\pi}=\frac12 .\tag{XV-8d}
$$

(XV-8d) から、$t^2-1/3$ は $1$ と重みなしでは直交しますが、重み付きでは内積が $\pi/2-\pi/3=\pi/6$ です。同じ部分空間への射影でも、内積を変更すれば最良の近似が変わります。以後は (XV-1) に戻ります。

<a id="p15-4"></a>

## 4. ワイエルシュトラスの近似定理

$\chi_0,\chi_1,\chi_2,\dots$ のすべてから作った組については、次のことが言えます。

> $\chi_0,\chi_1,\chi_2,\dots$ のすべてから作った $e_0,e_1,e_2,\dots$ は、完全である。

示す方針は、次のとおりです。$\varepsilon>0$ を与えて、$f$ との差がどの点でも $\varepsilon$ 以下の多項式 $w$ をとります。$w$ の次数が $D$ 以下となる $0$ 以上の整数 $D$ をとると、$N\ge D$ のすべての $N$ で、$w$ は $e_0,\dots,e_N$ の線形結合になるので（このことも、証明の中で確かめます）、$s_N$ が $f$ に最も近いことから、$\langle f-s_N,f-s_N\rangle\le\langle f-w,f-w\rangle\le2\varepsilon^2$ と抑えます。そのような $w$ があることは、次の**ワイエルシュトラスの近似定理**が保証します。先に、この定理を証明します。

> $C([-1,1];\mathbb R)$ の関数 $f$ と $\varepsilon>0$ に対して、区間のすべての $t$ で $|f(t)-w(t)|\le\varepsilon$ となる多項式 $w$ がある。

**この証明の中だけで使う記号**：次の記号は、Part XV §4 の終わりまでの意味です。$q$ と $M$ は、本書の初めでは量子ビットの数と測定の演算子ですが、この証明の中では下の意味です。それぞれの式での定義は、使う場所で述べます。

- $\tau$：$[0,1]$ の点（変数）。$\tilde f$：$[0,1]$ に移した関数。$\tilde w$：$[0,1]$ での近似多項式。
- $J$：$[0,1]$ に含まれる閉区間。$J^-,J^+$：その左右の部分。$J_0,J_1,\dots$：区間の列。$\ell$：区間の幅。$\tau_*$：区間の列に共通な点。
- $\nu$：$[0,1]$ を等分する個数（正の整数）。$M$：$|\tilde f|$ の上界（正の数）。
- $q$ は区間の等分数で、バーンスタイン多項式の次数の上限を与える $2$ 以上の整数です。$b_{q,k}$ はその重み、$B_q$ はバーンスタイン多項式です。

**近似定理の証明の方針**：区間を $[0,1]$ に移し、関数の値を $q+1$ 個の点 $0,\frac1q,\frac2q,\dots,1$ で拾って、重みをつけて足した多項式（バーンスタイン多項式）を作ります。$q$ を大きくすると、この多項式が関数に近づくことを示します。その評価に、$[0,1]$ の上の連続関数の2つの性質（一様連続性と有界性）を使うので、先にそれらを示します。

**区間を $[0,1]$ に移す**。$f\in C([-1,1];\mathbb R)$ に対して変数を次のように取り替えます。

$$
\tilde f(\tau)=f(2\tau-1)\qquad(0\le\tau\le1).\tag{XV-9}
$$

$\tau$ が $0$ から $1$ まで動くと、$t=2\tau-1$ は $-1$ から $1$ まで動きます。$\tilde f$ は $[0,1]$ で連続です。$[0,1]$ の点 $\tau_0$ と、正の数を1つ与えます。$f$ の点 $2\tau_0-1$ での連続性から、その数に対する $\delta>0$ をとります。$|\tau-\tau_0|<\delta/2$ なら、$|(2\tau-1)-(2\tau_0-1)|=2|\tau-\tau_0|<\delta$ なので、$|\tilde f(\tau)-\tilde f(\tau_0)|=|f(2\tau-1)-f(2\tau_0-1)|$ は与えた数より小さくなるからです。

与えた正の数を $\varepsilon'$ と書くと、上の段落で示したのは、$[0,1]$ の $\tau$ について、次のことです。

$$
|\tau-\tau_0|<\frac{\delta}{2}\ \Longrightarrow\ |\tilde f(\tau)-\tilde f(\tau_0)|<\varepsilon'
$$

$\varepsilon'$ はどんな正の数でもよく、そのたびに、この式が成り立つ正の数 $\frac{\delta}{2}$ がとれます。これは、$\tilde f$ が点 $\tau_0$ で連続であることの定義（$\langle f,f\rangle>0$ の証明で使った定義を、関数 $\tilde f$ と点 $\tau_0$ に当てはめたもの）です。$\tau_0$ は $[0,1]$ のどの点でもよいので、上の段落の初めに述べたとおり、$\tilde f$ は $[0,1]$ で連続です。

$[0,1]$ のすべての $\tau$ で $|\tilde f(\tau)-\tilde w(\tau)|\le\varepsilon$ となる多項式 $\tilde w$ が見つかったとします。$w(t)=\tilde w\big(\frac{t+1}2\big)$ とおくと、$w$ は $t$ の多項式です。$[-1,1]$ の $t$ に対して $\tau=\frac{t+1}2$ とおくと、$\tau$ は $[0,1]$ に入り、$2\tau-1=t$ なので $f(t)=\tilde f(\tau)$、$w(t)=\tilde w(\tau)$ です。したがって、次のとおりです。

$$
|f(t)-w(t)|=|\tilde f(\tau)-\tilde w(\tau)|\le\varepsilon
$$

以下、$\tilde f$ についてこの $\tilde w$ を見つけます。

**一様連続性**：$\tilde f$ が点 $\tau_0$ で連続であることの定義（上で、$\langle f,f\rangle>0$ の証明に使ったもの）は、どんな $\varepsilon'>0$ に対しても、ある $\delta>0$ があり、$|\tau-\tau_0|<\delta$ を満たす $[0,1]$ の $\tau$ では $|\tilde f(\tau)-\tilde f(\tau_0)|<\varepsilon'$ となることでした。これは点 $\tau_0$ ごとの性質で、$\delta$ は $\tau_0$ によって変わってよいものです。$[0,1]$ の上の連続関数 $\tilde f$ では、次のように、$\delta$ を点によらずにとれます。これを**一様連続性**といいます。

> どんな $\varepsilon'>0$ に対しても、ある $\delta>0$ があり、$[0,1]$ の2点 $\tau,\tau'$ が $|\tau-\tau'|<\delta$ を満たせば、$|\tilde f(\tau)-\tilde f(\tau')|<\varepsilon'$ となる。

これを、背理法で示します。ある $\varepsilon'>0$ に対して、どの $\delta>0$ をとっても、$|\tau-\tau'|<\delta$ かつ $|\tilde f(\tau)-\tilde f(\tau')|\ge\varepsilon'$ となる2点 $\tau,\tau'$ があるとします。$[0,1]$ に含まれる閉区間 $J$ が、どの $\delta>0$ に対しても、そのような2点を $J$ の中に持つとき、$J$ を**悪い区間**と呼びます。仮定から、$[0,1]$ は悪い区間です。

悪い区間 $J=[\tau_1,\tau_2]$ の幅を $\ell=\tau_2-\tau_1$ とし、$J$ を、重なりのある2つの閉区間 $J^-=[\tau_1,\,\tau_1+\frac34\ell]$、$J^+=[\tau_1+\frac14\ell,\,\tau_2]$ に分けます。重なりを持たせるのは、距離が $\frac14\ell$ より小さい2点が、$J^-$ と $J^+$ に分かれて入ることがないようにするためです。

![区間の分け方と、距離の近い2点が入る区間](figures/mp26_overlap_intervals.png)

*上の段は、$J$ を $J^-$（青）と $J^+$（橙）に分けた様子で、緑の部分 $[\tau_1+\frac14\ell,\tau_1+\frac34\ell]$ が重なりです。中段と下段は、距離が $\frac14\ell$ より小さい2点 $\tau\le\tau'$ の例です。中段は $\tau'\le\tau_1+\frac34\ell$ の場合で、2点とも $J^-$ に入ります。下段は $\tau'>\tau_1+\frac34\ell$ の場合で、$\tau>\tau_1+\frac12\ell$ となり、2点とも $J^+$ に入ります。この2つの場合は、すぐ下の場合分けで使います。*

$J^-,J^+$ の少なくとも一方は悪い区間であることを示します。両方とも悪い区間でないとして、矛盾を導きます。悪い区間の定義は、「どの $\delta>0$ に対しても、距離が $\delta$ より小さく、$\tilde f$ の値の差が $\varepsilon'$ 以上の2点を、区間の中に持つ」でした。$J^-$ が悪い区間でないことは、この否定で、「ある正の数に対しては、距離がその数より小さく、$\tilde f$ の値の差が $\varepsilon'$ 以上の2点を、$J^-$ の中に持たない」ということです。この正の数を $\delta^-$ と書きます（$J^-$ と、背理法の仮定で固定した $\varepsilon'$ に対してとった数で、肩の $-$ は $J^-$ の数であることを示す印です）。$J^+$ についても、同じく、悪い区間でないことから正の数がとれるので、それを $\delta^+$ と書きます。

$J$ は悪い区間なので、$\tilde f$ の値の差が $\varepsilon'$ 以上の2点を持ちます。そのため、$J$ は1点だけの区間ではなく、幅 $\ell$ は正です。$\delta=\min(\delta^-,\delta^+,\frac14\ell)$ とおくと、$\delta>0$ です。悪い区間の定義をこの $\delta$ に使うと、$J$ の中に、$\tau\le \tau'$、$\tau'-\tau<\delta$、$|\tilde f(\tau)-\tilde f(\tau')|\ge\varepsilon'$ を満たす2点があります。

- $\tau'\le \tau_1+\frac34\ell$ なら、$\tau_1\le \tau\le \tau'$ なので、2点はどちらも $J^-$ に入ります。$\tau'-\tau<\delta\le\delta^-$ なので、$\delta^-$ の性質に反します。
- $\tau'>\tau_1+\frac34\ell$ なら、$\tau>\tau'-\frac14\ell>\tau_1+\frac12\ell$ なので、2点はどちらも $J^+$ に入ります。$\tau'-\tau<\delta\le\delta^+$ なので、$\delta^+$ の性質に反します。

そこで、$J_0=[0,1]$ から始めて、$J_j$ の $J^-,J^+$ のうち悪い区間の方（両方とも悪い区間なら $J^-$）を $J_{j+1}$ とします。$J_{j+1}$ の幅は $J_j$ の幅の $\frac34$ なので、$J_j$ の幅は $\big(\frac34\big)^j$ です。ここで、実数の次の性質（**区間縮小法の原理**）を、証明せずに使います。これは、実数の連続性と呼ばれる、実数の基本的な性質から導かれます。

> 空でない有界な閉区間の列 $J_0\supset J_1\supset J_2\supset\cdots$ には、すべての $J_j$ に入る点がある。

この主張で使う記号と言葉を、順に述べます。$A\supset B$ は、$B$ が $A$ の部分集合であること（$B\subseteq A$、つまり $B$ の要素がすべて $A$ の要素でもあること）を表します。したがって、$J_0\supset J_1\supset J_2\supset\cdots$ は、どの $j$ でも $J_{j+1}$ が $J_j$ に含まれる列、つまり入れ子になった区間の列です。

区間は、不等式を満たす実数 $t$ の全体として表します。書き方は、部分空間の例で使った $\{\,x\mid y\,\}$（$y$ を満たす $x$ の全体）です。実数 $a\le b$ に対して、両端の点を含む区間を**閉区間**といいます。実数 $a<b$ に対して、両端の点を含まない区間を**開区間**といいます。

$$
[a,b]=\{\,t\in\mathbb R\mid a\le t\le b\,\},\qquad (a,b)=\{\,t\in\mathbb R\mid a<t<b\,\}
$$

片側に限りなく伸びる区間もあります。$\infty$ は「限りなく大きい」ことを表す記号で、実数ではないので、区間には含まれません。そのため、$\infty$ の側は丸かっこで書きます。

$$
[a,\infty)=\{\,t\in\mathbb R\mid t\ge a\,\},\qquad (-\infty,b]=\{\,t\in\mathbb R\mid t\le b\,\}
$$

集合が**空でない**とは、少なくとも1つの要素を持つことです。要素を1つも持たない集合を、**空集合**といいます。閉区間 $[a,b]$ は、$a\le b$ なので $a$ を要素に持ち、空ではありません（$a=b$ なら、1点 $a$ だけの区間です）。開区間 $(a,b)$ は、$a<b$ なので、真ん中の点 $\frac{a+b}2$ を要素に持ち、空ではありません（$a<b$ の両辺に $a$ を足して $2$ で割ると $a<\frac{a+b}2$、$b$ を足して $2$ で割ると $\frac{a+b}2<b$ です）。

実数の集合 $S$ が**有界**であるとは、ある実数 $R$ があり、$S$ のすべての要素 $t$ で $|t|\le R$ となることです。

閉区間 $[a,b]$ について、$R=\max(|a|,|b|)$ とおきます。$R$ は $|a|$ と $|b|$ の大きい方なので、$|a|\le R$、$|b|\le R$ です。また、どの実数 $x$ でも $-|x|\le x\le |x|$ です。これらと $a\le t\le b$ から、$[a,b]$ の要素 $t$ について、次が成り立ちます。

$$
-R\le -|a|\le a\le t\le b\le |b|\le R
$$

$-R\le t\le R$ は $|t|\le R$ と同じことです。したがって、閉区間 $[a,b]$ は有界です。開区間 $(a,b)$ の要素 $t$ も $a\le t\le b$ を満たすので、同じ $R$ で $|t|\le R$ となり、開区間も有界です。

片側に限りなく伸びる区間では、事情が違います。どんな実数 $R$ をとっても、$t=\max(a,R)+1$ とおくと、$t>a$ なので $t$ は $[a,\infty)$ の要素で、$|t|\ge t>R$ です。同じく、$t=\min(b,-R)-1$ とおくと、$t<b$ なので $t$ は $(-\infty,b]$ の要素で、$|t|\ge -t>R$ です。どちらの区間でも、すべての要素で $|t|\le R$ となる $R$ はないので、$[a,\infty)$ と $(-\infty,b]$ は有界ではありません。有界でない区間を、**非有界区間**といいます。

区間の書き方をまとめると、次の表のとおりです（$a<b$ とします）。

| 書き方 | 表す集合 | 端の点 | 有界か |
|---|---|---|---|
| $[a,b]$ | $\{\,t\in\mathbb R\mid a\le t\le b\,\}$ | 両端を含む（閉区間） | 有界 |
| $(a,b)$ | $\{\,t\in\mathbb R\mid a<t<b\,\}$ | 両端を含まない（開区間） | 有界 |
| $[a,b)$ | $\{\,t\in\mathbb R\mid a\le t<b\,\}$ | 左端だけ含む | 有界 |
| $(a,b]$ | $\{\,t\in\mathbb R\mid a<t\le b\,\}$ | 右端だけ含む | 有界 |
| $[a,\infty)$ | $\{\,t\in\mathbb R\mid t\ge a\,\}$ | 左端を含む | 有界でない |
| $(a,\infty)$ | $\{\,t\in\mathbb R\mid t>a\,\}$ | 左端を含まない | 有界でない |
| $(-\infty,b]$ | $\{\,t\in\mathbb R\mid t\le b\,\}$ | 右端を含む | 有界でない |
| $(-\infty,b)$ | $\{\,t\in\mathbb R\mid t<b\,\}$ | 右端を含まない | 有界でない |
| $(-\infty,\infty)$ | $\mathbb R$ | 端がない | 有界でない |

閉区間を、上のとおり $a\le b$ の $[a,b]$ に限ると、空でないことも、有界であることも、自動的に成り立ちます。そのため、本書の定義では、主張の「空でない」「有界な」は、新しい条件を加えていません。空集合や、$[a,\infty)$ のように端の点を含む非有界区間は、本書の閉区間に、そもそも入らないからです。以上の言葉で言い直すと、主張は次のことを言っています。両端の点を含む有限の幅の区間が入れ子になっているとき、すべての区間に共通に入る点が、少なくとも1つある。

列に空集合や非有界区間を入れたり、閉区間を開区間に替えたり、点を有理数に限ったりすると、列のすべてに共通に入る点がなくなることがあります。そのような例を、順に確かめます。

**空集合を入れる**：空集合も列に入れることを許した、集合の列です。たとえば、$J_0=[0,1]$ とし、$J_1,J_2,\dots$ をすべて空集合とした列です。空集合は、どの集合の部分集合でもあるので、この列は入れ子です。列のすべてに入る点は、$J_1$ にも入るはずです。しかし、$J_1$ は空集合なので、入る点がありません。したがって、列のすべてに入る点はありません。

**開区間に替える**：$j=0,1,2,\dots$ に対して、$j$ 番目の区間を開区間 $(0,\frac1{j+1})$ とした列です（分母を $j+1$ にしたのは、$j$ を $0$ から始めるためです）。

$$
(0,1)\supset\Big(0,\frac12\Big)\supset\Big(0,\frac13\Big)\supset\cdots
$$

$0<\frac1{j+1}$ なので、どの区間も空でなく有界です。左端はどれも $0$ で、右端は $\frac1{j+2}<\frac1{j+1}$ と小さくなるので、列は入れ子です。実数 $t$ が $j$ 番目の区間に入るのは、$0<t<\frac1{j+1}$ のときです。$t\le0$ なら、$t$ はどの区間にも入りません。$t>0$ なら、$j\ge\frac1t$ となる $j$ をとります（$j$ はいくらでも大きくとれます）。このとき $j+1>\frac1t$ で、両辺に正の数 $\frac{t}{j+1}$ を掛けると $t>\frac1{j+1}$ となるので、$t$ はこの区間に入りません。したがって、すべての区間に入る点はありません。

**非有界区間に替える**：$j=0,1,2,\dots$ に対して、$j$ 番目の区間を $[j,\infty)$ とした列です。

$$
[0,\infty)\supset[1,\infty)\supset[2,\infty)\supset\cdots
$$

どの区間も左端の点 $j$ を含むので、空ではありません。$t\ge j+1$ なら $t\ge j$ なので、列は入れ子です。実数 $t$ が $j$ 番目の区間に入るのは、$t\ge j$ のときです。$j>t$ となる $j$ をとると、$t$ はこの区間に入りません。したがって、すべての区間に入る点はありません。

最後に、点を有理数に限った例です。$\sqrt2=1.41421\ldots$ から、閉区間の列を作ります。$j$ 番目（$j=0,1,2,\dots$）の区間は、$\sqrt2$ を小数第 $j$ 位までで（$j=0$ では整数部分まで）切り捨てた数を左端とし、それに $10^{-j}$ を足した数を右端とします。

$$
[1,2]\supset[1.4,\,1.5]\supset[1.41,\,1.42]\supset\cdots
$$

どの区間も $\sqrt2$ を含みます。左端は、$\sqrt2$ を切り捨てた数なので $\sqrt2$ 以下です。切り捨てた部分は $10^{-j}$ より小さいので、右端は $\sqrt2$ より大きくなります。また、$j$ 番目の区間の左端を $l$、$\sqrt2$ の小数第 $j+1$ 位の数字を $d$（$0\le d\le9$）とすると、$j+1$ 番目の区間は $[\,l+d\cdot10^{-(j+1)},\ l+(d+1)\cdot10^{-(j+1)}\,]$ です。$(d+1)\cdot10^{-(j+1)}\le10^{-j}$ なので、これは $j$ 番目の区間 $[\,l,\ l+10^{-j}\,]$ に含まれ、列は入れ子です。区間が $\sqrt2$ を含むことは、両端の2乗が $2$ をはさむことでも確かめられます。たとえば、$j=2$ の区間 $[1.41,\,1.42]$ では、次のとおりです。

$$
1.41^2=1.9881<2<2.0164=1.42^2
$$

$j$ 番目の区間の幅は $10^{-j}$ で、$0$ に近づくので、すべての区間に入る実数は $\sqrt2$ だけです（2点がすべての区間に入るとすると、幅がその2点の距離より小さい区間に、2点は同時には入れません）。点を有理数（分数で書ける数）に限ると、$\sqrt2$ は有理数でない（知られている事実です）ので、すべての区間に入る点はありません。これは、区間縮小法の原理の前置きで述べた「実数の連続性」が必要になる一例です。

悪い区間から作った $J_0,J_1,\dots$ が、主張の条件を満たすことを確かめます。$J_0=[0,1]$ です。$J_j=[\tau_1,\tau_2]$（$\tau_1\le\tau_2$）とし、幅を $\ell=\tau_2-\tau_1\ge0$ とします。$J_j$ から作る2つの区間は、次のとおりでした。

$$
J^-=\Big[\tau_1,\ \tau_1+\frac34\ell\Big],\qquad J^+=\Big[\tau_1+\frac14\ell,\ \tau_2\Big]
$$

$\ell\ge0$ と $\tau_2=\tau_1+\ell$ から、両端の点について、次の不等式が成り立ちます。

$$
\tau_1\le\tau_1+\frac14\ell\le\tau_1+\frac34\ell\le\tau_1+\ell=\tau_2
$$

この不等式から、$J^-$ と $J^+$ は、どちらも左端が右端以下の閉区間で、両端が $\tau_1$ と $\tau_2$ の間にあるので、$J_j$ に含まれます。$J_{j+1}$ は、$J_j$ の $J^-$ か $J^+$ なので、どの $J_j$ も空でない閉区間で、$J_{j+1}\subseteq J_j$ です。どの $J_j$ も $[0,1]$ に含まれるので、$R=1$ として有界です。区間縮小法の原理から、すべての $J_j$ に入る点があります。

その点を $\tau_*$ とします。$\tilde f$ は $\tau_*$ で連続なので、与える数を $\varepsilon'/2$ とすると、ある $\eta>0$ があり、$|\tau-\tau_*|<\eta$ を満たす $[0,1]$ の $\tau$ では $|\tilde f(\tau)-\tilde f(\tau_*)|<\varepsilon'/2$ です。$\big(\frac34\big)^j$ は、$j$ を大きくすると $0$ に近づくので、$\big(\frac34\big)^j<\eta$ となる $j$ がとれます。$J_j$ は $\tau_*$ を含み、幅が $\eta$ より小さいので、$J_j$ のどの点 $\tau$ も $|\tau-\tau_*|<\eta$ を満たし、$|\tilde f(\tau)-\tilde f(\tau_*)|<\varepsilon'/2$ となります。

この $J_j$ の2点 $\tau,\tau'$ を、任意にとります。$\tilde f(\tau)-\tilde f(\tau')$ は、$\tilde f(\tau_*)$ を引いて足すと、2つの差の和に書けます。

$$
\tilde f(\tau)-\tilde f(\tau')=\big(\tilde f(\tau)-\tilde f(\tau_*)\big)+\big(\tilde f(\tau_*)-\tilde f(\tau')\big)
$$

右辺の2つの差に、三角不等式（実数 $x,y$ について $|x+y|\le|x|+|y|$）を使うと、次のとおりです。

$$
|\tilde f(\tau)-\tilde f(\tau')|\le|\tilde f(\tau)-\tilde f(\tau_*)|+|\tilde f(\tau_*)-\tilde f(\tau')|
$$

右辺の2つ目の項は、絶対値の中の差の順を入れ替えても変わらないので、$|\tilde f(\tau')-\tilde f(\tau_*)|$ です。$J_j$ は $\tau_*$ を含み、幅が $\eta$ より小さいので、$J_j$ のどの点でも、$\tilde f$ の値と $\tilde f(\tau_*)$ の差の絶対値は $\varepsilon'/2$ より小さいのでした。$\tau$ と $\tau'$ はどちらも $J_j$ の点なので、この事実を $\tau$ と $\tau'$ のそれぞれに使うと、右辺の2つの項について、次の2つの不等式が成り立ちます。

$$
|\tilde f(\tau)-\tilde f(\tau_*)|<\frac{\varepsilon'}2,\qquad|\tilde f(\tau')-\tilde f(\tau_*)|<\frac{\varepsilon'}2
$$

三角不等式で得た不等式の右辺の2つの項に、この2つの不等式を使うと、次のとおりです。

$$
|\tilde f(\tau)-\tilde f(\tau')|<\frac{\varepsilon'}2+\frac{\varepsilon'}2=\varepsilon'
$$

一方、$J_0=[0,1]$ は悪い区間で、$J_{j+1}$ は $J_j$ の $J^-,J^+$ のうち悪い区間の方なので、どの $j$ でも $J_j$ は悪い区間です。悪い区間の定義を、どれか1つの $\delta>0$ に使うと、$J_j$ は、$\tilde f$ の値の差が $\varepsilon'$ 以上の2点を持ちます。ところが、$|\tilde f(\tau)-\tilde f(\tau')|<\varepsilon'$ は、$J_j$ から任意にとった2点 $\tau,\tau'$ について示したので、$J_j$ のどの2点も、値の差は $\varepsilon'$ より小さく、矛盾です。

背理法の仮定は、「ある $\varepsilon'>0$ に対して、どの $\delta>0$ をとっても、距離が $\delta$ より小さく、$\tilde f$ の値の差が $\varepsilon'$ 以上の、$[0,1]$ の2点がある」でした。この仮定から $J_0=[0,1]$ が悪い区間であることを導き、そこから矛盾が出たので、仮定は成り立ちません。仮定は一様連続性の主張の否定なので、一様連続性が成り立ちます。

**有界性**：一様連続性で $\varepsilon'=1$ とした $\delta$ をとり、$\frac1\nu<\delta$ となる正の整数 $\nu$ をとります。$\nu$ 個の小区間 $\big[\frac i\nu,\frac{i+1}\nu\big]$（$i=0,1,\dots,\nu-1$）は $[0,1]$ を覆うので、$[0,1]$ の各 $\tau$ に対して、$\frac i\nu\le \tau\le\frac{i+1}\nu$ となる整数 $i$ があります（$\tau=1$ では $i=\nu-1$）。

ここで使った「覆う」は、次の意味です。1つ以上の集合が1つの集合を**覆う**とは、覆われる側の集合のどの要素も、覆う側の集合の少なくとも1つに属することです。要素が集合に属すること（$\in$）は要素と集合の関係、集合が別の集合の部分集合であること（$\subseteq$）は2つの集合の関係ですが、覆うことは、1つの集合と、1つ以上の集合の関係で、覆われる側の集合は、覆う側の集合のどれか1つの部分集合である必要はありません。直前の段落の「$[0,1]$ の各 $\tau$ に対して、$\frac i\nu\le \tau\le\frac{i+1}\nu$ となる整数 $i$ があります」は、この定義を、覆われる側の $[0,1]$ と、覆う側の $\nu$ 個の小区間に当てはめたものです。

$[0,1]$ の $\tau$ と、$\frac i\nu\le\tau\le\frac{i+1}\nu$ となる整数 $i$ をとります。各辺から $\frac i\nu$ を引くと $0\le\tau-\frac i\nu\le\frac1\nu$ で、$\tau-\frac i\nu$ は $0$ 以上なので、その絶対値は $\tau-\frac i\nu$ 自身です。したがって、$\big|\tau-\frac i\nu\big|\le\frac1\nu$ です。さらに、$\nu$ は $\frac1\nu<\delta$ となるように選んだので、次のとおりです。

$$
\Big|\tau-\frac i\nu\Big|<\delta
$$

$\delta$ は一様連続性で $\varepsilon'=1$ としたものなので、$\tilde f$ の値の差は $1$ より小さくなります。

$$
\Big|\tilde f(\tau)-\tilde f\Big(\frac i\nu\Big)\Big|<1
$$

この不等式を使って、$|\tilde f(\tau)|$ を、$\tau$ によらない数で抑えます。$\tilde f(\tau)$ から $\tilde f\big(\frac i\nu\big)$ を引いて足すと、2つの項の和に書けます。

$$
\tilde f(\tau)=\tilde f\Big(\frac i\nu\Big)+\Big(\tilde f(\tau)-\tilde f\Big(\frac i\nu\Big)\Big)
$$

右辺に三角不等式を使うと、次のとおりです。

$$
|\tilde f(\tau)|\le\Big|\tilde f\Big(\frac i\nu\Big)\Big|+\Big|\tilde f(\tau)-\tilde f\Big(\frac i\nu\Big)\Big|
$$

右辺の2つ目の項に、$\big|\tilde f(\tau)-\tilde f\big(\frac i\nu\big)\big|<1$ を使います。

$$
|\tilde f(\tau)|<\Big|\tilde f\Big(\frac i\nu\Big)\Big|+1
$$

右辺の $\big|\tilde f\big(\frac i\nu\big)\big|$ は、$\tau$ によって $i$ が変わるので、$\tau$ によって変わります。ただし、$i$ は $0,1,\dots,\nu-1$ のどれかなので、$\big|\tilde f\big(\frac i\nu\big)\big|$ は、$\nu$ 個の値 $\big|\tilde f\big(\frac k\nu\big)\big|$（$k=0,1,\dots,\nu-1$）の最大値以下です。$k$ は最大値をとる値を並べるための添字で、$\tau$ に応じてとった $i$ とは別の文字です。この最大値に $1$ を足した数を、$M$ とします。

$$
M=\max_{0\le k\le\nu-1}\Big|\tilde f\Big(\frac k\nu\Big)\Big|+1
$$

$M$ は $\tau$ によらない数で、$\big|\tilde f\big(\frac i\nu\big)\big|+1\le M$ です。これを $|\tilde f(\tau)|<\big|\tilde f\big(\frac i\nu\big)\big|+1$ の右辺に使うと、$[0,1]$ のすべての $\tau$ で、次のとおりです。

$$
|\tilde f(\tau)|<M
$$

関数 $\tilde f$ の値の集合 $\{\,\tilde f(\tau)\mid\tau\in[0,1]\,\}$ が有界であるとき、$\tilde f$ は $[0,1]$ で**有界**であるといいます。$\tilde f$ の値は実数なので、この集合は実数の集合です。実数の集合が有界であるとは、ある実数 $R$ があり、集合のすべての要素 $t$ で $|t|\le R$ となることでした。直前の式 $|\tilde f(\tau)|<M$ から、値の集合のすべての要素 $t$ で $|t|\le M$ なので、$R=M$ として、値の集合は有界です。したがって、$\tilde f$ は $[0,1]$ で有界です。この $M$ は、あとの差の評価で、$[0,1]$ の2点での $\tilde f$ の値の差を抑えるのに使います。

**バーンスタイン多項式**：一様連続性と有界性が示せたので、目標の多項式 $\tilde w$（近似定理の $\varepsilon>0$ と、$[0,1]$ に移した関数 $\tilde f$ に対して、$[0,1]$ のすべての $\tau$ で $|\tilde f(\tau)-\tilde w(\tau)|\le\varepsilon$ となる多項式）を作ります。そのために、$2$ 以上の整数 $q$ をとり、$\tilde f$ の値を $q+1$ 個の点 $\frac kq$（$k=0,1,\dots,q$）で拾って、それぞれに $\tau$ の多項式の重みをつけて足します。

重みには、次の3つを求めます。$0$ 以上であること、$k$ について足すと $1$ になること、$q$ を大きくするほど、$\frac kq$ が $\tau$ に近い $k$ に重みが集中することです。初めの2つから、足したものは、拾った値の重みつきの平均になります。3つ目から、その平均では $\tau$ に近い点での値が主になり、それらの値は、一様連続性から $\tilde f(\tau)$ に近くなります。$\tau$ から遠い点での値は、有界性で得た $M$ について $|\tilde f|<M$ を満たし、遠い点の重みの和を小さくできれば、平均への寄与を小さくできます。

この3つを満たす候補として、$\big(\tau+(1-\tau)\big)^q$ を展開したときの各項を使います。

**二項定理**。二つの数 $u,v$ と $0$ 以上の整数 $r$ を考えます。$(u+v)^r$ を分配法則で展開すると、$r$ 個の因子のそれぞれから $u$ か $v$ を取ります。$k$ 個の位置で $u$ を選ぶと、その積は $u^kv^{r-k}$ です。$u$ を取る位置を順に選ぶ方法は、最初が $r$ 通り、次が $r-1$ 通りと減っていきます。同じ $k$ 個の位置をどの順で選んでも同じ項を作るので、選ぶ順序の数 $k!$ で割ります。こうして得られる個数が**二項係数**です。

$$
\binom rk=\frac{r(r-1)\cdots(r-k+1)}{k!}
=\frac{r!}{k!\,(r-k)!}\qquad(0\le k\le r).
$$

$k=0$ では位置を一つも選ばない1通りです。因子のない積と $0!$ は $1$ とします。たとえば $r=3$ で $k=2$ なら $uuv,uvu,vuu$ の3通りが $3u^2v$ を与えます。$k$ ごとにまとめて足すと、

$$
(u+v)^r=\sum_{k=0}^r\binom rk u^kv^{r-k}\tag{XV-10}
$$

(XV-10) では、$k=0$ の項で $u$ を、$k=r$ の項で $v$ を一つも選びません。そのため $u=0$ や $v=0$ の場合も、ここで現れる0乗は空積の $1$ です。$r=0$ の場合は両辺とも $1$ です。

$u=\tau$、$v=1-\tau$ を代入します。

$$
\big(\tau+(1-\tau)\big)^r=\sum_{k=0}^r\binom rk\tau^k(1-\tau)^{r-k}
$$

左辺のかっこの中は $\tau+(1-\tau)=1$ なので、左辺は $1$ の $r$ 乗で、$1$ です。これを左辺に使い、左辺と右辺を入れ替えて書きます。

$$
\sum_{k=0}^r\binom rk\tau^k(1-\tau)^{r-k}=1\tag{XV-11}
$$

(XV-11) は、$0$ 以上のどの整数 $r$ でも成り立ちます。この項目では $r=q$ として使い、あとの「3つの和」では $r=q-1$、$r=q-2$ としても使うので、指数を $q$ と決めずに $r$ のまま示しました。

(XV-11) で $r=q$ とします。

$$
\sum_{k=0}^q\binom qk\tau^k(1-\tau)^{q-k}=1
$$

左辺の和の $k$ ごとの項（$k=0,1,\dots,q$）を、$b_{q,k}(\tau)$ と書きます。

$$
b_{q,k}(\tau)=\binom qk \tau^k(1-\tau)^{q-k}\tag{XV-12}
$$

$r=q$ とした式の左辺の各項を $b_{q,k}(\tau)$ で書くと、$b_{q,k}(\tau)$ を $k$ について足したものは $1$ で、重みに求めた2つ目を満たします。

$$
\sum_{k=0}^q b_{q,k}(\tau)=1\tag{XV-13}
$$

$0\le \tau\le1$ では、$\tau\ge0$、$1-\tau\ge0$ なので、それらの累乗 $\tau^k$、$(1-\tau)^{q-k}$ も $0$ 以上です。二項係数 $\binom qk=\frac{q!}{k!\,(q-k)!}$ は、正の数である階乗どうしの割り算なので、正です。$b_{q,k}(\tau)$ は、この3つの積なので、$0$ 以上で、重みに求めた1つ目を満たします。

$$
b_{q,k}(\tau)\ge0\qquad(0\le\tau\le1)
$$

$\tilde f\big(\frac kq\big)$ に重み $b_{q,k}(\tau)$ をかけて、$k$ について足したものを $B_q(\tau)$ と書きます。

$$
B_q(\tau)=\sum_{k=0}^q\tilde f\Big(\frac kq\Big)\,b_{q,k}(\tau)\tag{XV-14}
$$

$B_q$ を、$\tilde f$ の**バーンスタイン多項式**といいます。目標の $\tilde w$ は多項式なので、$B_q$ が多項式であることを確かめます。$b_{q,k}(\tau)$ は、$k$ 次の多項式 $\tau^k$ と $q-k$ 次の多項式 $(1-\tau)^{q-k}$ の積の、$\binom qk$ によるスカラー倍なので、$k+(q-k)=q$ 次の多項式です。$B_q(\tau)$ は、それらの $\tilde f\big(\frac kq\big)$ によるスカラー倍の和なので、$q$ 次以下の多項式です（足すときに $\tau^q$ の項が打ち消し合うことがあるので、「以下」です）。

この $B_q$ を、目標の $\tilde w$ の候補とします。重み $b_{q,k}(\tau)$ は、求めた3つのうち、1つ目（$0$ 以上であること）と2つ目（$k$ について足すと $1$ になること）を満たすので、$B_q(\tau)$ は、拾った値 $\tilde f\big(\frac kq\big)$ の重みつきの平均です。残るのは、この平均が $\tilde f(\tau)$ に近いこと、つまり、$\tau$ によらない1つの $q$ を大きくとれば、$[0,1]$ のすべての $\tau$ で次の式が成り立つことを示すことです。

$$
|\tilde f(\tau)-B_q(\tau)|\le\varepsilon
$$

これが示せれば、$\tilde w=B_q$ とでき、近似定理が示せます。これを、次の「3つの和」と、そのあとの差の評価で示します。示すには、重みに求めた3つ目（$q$ を大きくするほど重みが集中すること）を使います。$q$ をどれだけ大きくとればよいかも、差の評価で決めます。

**3つの和**：あとの差の評価では、$\frac kq$ が $\tau$ から遠い $k$ の重み $b_{q,k}(\tau)$ の和が小さいことを使います。そのために、$\frac kq$ が $\tau$ のまわりにどれだけ散らばるかを求めます。準備として、$b_{q,k}$ について、バーンスタイン多項式の項目で示した (XV-13) のほかに、次の2つの式が成り立ちます。

$$
\sum_{k=0}^q k\,b_{q,k}(\tau)=q\tau\tag{XV-15}
$$

$$
\sum_{k=0}^q k(k-1)\,b_{q,k}(\tau)=q(q-1)\tau^2\tag{XV-16}
$$

(XV-15) を示します。$k=0$ の項は $0\cdot b_{q,0}(\tau)=0$ なので、和を $k\ge1$ の項に限り、$b_{q,k}(\tau)$ を定義の式で書きます。

$$
\sum_{k=0}^q k\,b_{q,k}(\tau)=\sum_{k=1}^q k\binom qk\tau^k(1-\tau)^{q-k}
$$

$k\ge1$ では、$k\binom qk$ を、次の順に変形します。二項係数の定義を代入し、$k!=k\cdot(k-1)!$ を使って分子と分母の $k$ を約分し、$q!=q\cdot(q-1)!$ と書きます。分母の $(q-k)!$ は $\big((q-1)-(k-1)\big)!$ と同じなので、最後の分数は $q\binom{q-1}{k-1}$ です。

$$
k\binom qk=\frac{k\cdot q!}{k!\,(q-k)!}=\frac{q\cdot(q-1)!}{(k-1)!\,(q-k)!}=q\binom{q-1}{k-1}
$$

これを和に代入し、$k$ によらない $q$ を和の外に出します。

$$
\sum_{k=1}^q k\binom qk\tau^k(1-\tau)^{q-k}=q\sum_{k=1}^q\binom{q-1}{k-1}\tau^k(1-\tau)^{q-k}
$$

$j=k-1$ と添字を付け替えます。$k$ が $1$ から $q$ まで動くとき、$j$ は $0$ から $q-1$ まで動きます。$\tau^k=\tau\cdot\tau^j$、$q-k=(q-1)-j$ で、$\tau$ は $j$ によらないので、和の外に出します。

$$
q\sum_{k=1}^q\binom{q-1}{k-1}\tau^k(1-\tau)^{q-k}=q\tau\sum_{j=0}^{q-1}\binom{q-1}j\tau^j(1-\tau)^{(q-1)-j}
$$

右辺の和は、(XV-11) で $r=q-1$ とし、添字の文字を $k$ から $j$ に替えたものの左辺なので、$1$ です（$q\ge2$ なので、$r=q-1\ge0$ です）。

$$
q\tau\sum_{j=0}^{q-1}\binom{q-1}j\tau^j(1-\tau)^{(q-1)-j}=q\tau
$$

したがって、$\sum_{k=0}^qk\,b_{q,k}(\tau)=q\tau$ となり、(XV-15) が成り立ちます。

(XV-16) を示します。$k=0,1$ の項は $k(k-1)=0$ なので、和を $k\ge2$ の項に限り、$b_{q,k}(\tau)$ を定義の式で書きます。

$$
\sum_{k=0}^q k(k-1)\,b_{q,k}(\tau)=\sum_{k=2}^q k(k-1)\binom qk\tau^k(1-\tau)^{q-k}
$$

$k\ge2$ では、(XV-15) を示したときと同じ順に変形します。二項係数の定義を代入し、$k!=k(k-1)\cdot(k-2)!$ を使って $k(k-1)$ を約分し、$q!=q(q-1)\cdot(q-2)!$ と書きます。分母の $(q-k)!$ は $\big((q-2)-(k-2)\big)!$ と同じなので、最後の分数は $q(q-1)\binom{q-2}{k-2}$ です。

$$
k(k-1)\binom qk=\frac{k(k-1)\cdot q!}{k!\,(q-k)!}=\frac{q(q-1)\cdot(q-2)!}{(k-2)!\,(q-k)!}=q(q-1)\binom{q-2}{k-2}
$$

これを和に代入し、$k$ によらない $q(q-1)$ を和の外に出します。

$$
\sum_{k=2}^q k(k-1)\binom qk\tau^k(1-\tau)^{q-k}=q(q-1)\sum_{k=2}^q\binom{q-2}{k-2}\tau^k(1-\tau)^{q-k}
$$

$j=k-2$ と添字を付け替えます。$k$ が $2$ から $q$ まで動くとき、$j$ は $0$ から $q-2$ まで動きます。$\tau^k=\tau^2\cdot\tau^j$、$q-k=(q-2)-j$ で、$\tau^2$ は $j$ によらないので、和の外に出します。

$$
q(q-1)\sum_{k=2}^q\binom{q-2}{k-2}\tau^k(1-\tau)^{q-k}=q(q-1)\tau^2\sum_{j=0}^{q-2}\binom{q-2}j\tau^j(1-\tau)^{(q-2)-j}
$$

右辺の和は、(XV-11) で $r=q-2$ とし、添字の文字を $k$ から $j$ に替えたものの左辺なので、$1$ です（$q\ge2$ なので、$r=q-2\ge0$ です）。

$$
q(q-1)\tau^2\sum_{j=0}^{q-2}\binom{q-2}j\tau^j(1-\tau)^{(q-2)-j}=q(q-1)\tau^2
$$

したがって、$\sum_{k=0}^qk(k-1)\,b_{q,k}(\tau)=q(q-1)\tau^2$ となり、(XV-16) が成り立ちます。

(XV-13)〜(XV-16) から、$k$ が $q\tau$ のまわりにどれだけ散らばるかが分かります。まず、$(k-q\tau)^2$ を展開します。

$$
(k-q\tau)^2=k^2-2q\tau\,k+q^2\tau^2
$$

(XV-13)〜(XV-16) の形に合わせるため、$k^2=k(k-1)+k$ と書き直します。

$$
(k-q\tau)^2=k(k-1)+k-2q\tau\,k+q^2\tau^2
$$

両辺に $b_{q,k}(\tau)$ を掛けて、$k=0$ から $q$ まで足します。

$$
\sum_{k=0}^q(k-q\tau)^2\,b_{q,k}(\tau)=\sum_{k=0}^q\big(k(k-1)+k-2q\tau\,k+q^2\tau^2\big)\,b_{q,k}(\tau)
$$

右辺を4つの和に分け、$k$ によらない $q\tau$ と $q^2\tau^2$ を和の外に出します。

$$
\sum_{k=0}^q(k-q\tau)^2\,b_{q,k}(\tau)=\sum_{k=0}^qk(k-1)\,b_{q,k}(\tau)+\sum_{k=0}^qk\,b_{q,k}(\tau)-2q\tau\sum_{k=0}^qk\,b_{q,k}(\tau)+q^2\tau^2\sum_{k=0}^qb_{q,k}(\tau)
$$

右辺の4つの和のうち、$k(k-1)$ を掛けた和に (XV-16)、$k$ を掛けた2つの和に (XV-15)、何も掛けない和に (XV-13) を代入します。

$$
\sum_{k=0}^q(k-q\tau)^2\,b_{q,k}(\tau)=q(q-1)\tau^2+q\tau-2q\tau\cdot q\tau+q^2\tau^2\cdot1
$$

右辺のかっこと積を展開します。

$$
\sum_{k=0}^q(k-q\tau)^2\,b_{q,k}(\tau)=q^2\tau^2-q\tau^2+q\tau-2q^2\tau^2+q^2\tau^2
$$

$q^2\tau^2$ を含む項は、$q^2\tau^2-2q^2\tau^2+q^2\tau^2=0$ と打ち消し合います。

$$
\sum_{k=0}^q(k-q\tau)^2\,b_{q,k}(\tau)=q\tau-q\tau^2
$$

右辺を $q\tau$ でくくります。

$$
\sum_{k=0}^q(k-q\tau)^2\,b_{q,k}(\tau)=q\tau(1-\tau)
$$

左辺の $(k-q\tau)^2$ を $q^2\big(\frac kq-\tau\big)^2$ と書き、$k$ によらない $q^2$ を和の外に出します。

$$
q^2\sum_{k=0}^q\Big(\frac kq-\tau\Big)^2\,b_{q,k}(\tau)=q\tau(1-\tau)
$$

両辺を $q^2$ で割ります。

$$
\sum_{k=0}^q\Big(\frac kq-\tau\Big)^2\,b_{q,k}(\tau)=\frac{\tau(1-\tau)}q
$$

右辺の $\tau(1-\tau)$ を、平方完成します。

$$
\tau(1-\tau)=\frac14-\Big(\tau-\frac12\Big)^2
$$

$\big(\tau-\frac12\big)^2\ge0$ なので、右辺は $\frac14$ 以下です。

$$
\tau(1-\tau)\le\frac14
$$

これを、$\frac{\tau(1-\tau)}q$ の分子に使います（$q>0$）。

$$
\sum_{k=0}^q\Big(\frac kq-\tau\Big)^2\,b_{q,k}(\tau)\le\frac1{4q}\tag{XV-17}
$$

(XV-17) が言っていることを、まとめます。重み $b_{q,k}(\tau)$ は $0$ 以上で、(XV-13) から、$k$ について足すと $1$ です。そのため、(XV-17) の左辺は、拾う点 $\frac kq$ と $\tau$ の距離の2乗 $\big(\frac kq-\tau\big)^2$ の、重みつきの平均です。この項目の初めで「$\frac kq$ が $\tau$ のまわりにどれだけ散らばるかを求めます」と述べた散らばりは、この平均です。(XV-17) は、散らばりが $\frac1{4q}$ 以下であることを言っています。

左辺の各項は $0$ 以上なので、左辺は、その一部の項だけを足した和より小さくなりません。$\tau$ からの距離が大きい $\frac kq$ ほど、項の中の $\big(\frac kq-\tau\big)^2$ は大きいので、距離の大きい $\frac kq$ にのる重みの和が大きいと、それらの項を足した和だけで、左辺が大きくなります。そのため、左辺が $\frac1{4q}$ 以下であることを言う (XV-17) は、$\tau$ から離れた $\frac kq$ にのる重みの和を、上から抑えるのに使えます。差の評価で、離れているとみなす距離を正の数に決め、その距離以上離れた $\frac kq$ にのる重みの和を (XV-17) から抑えて、重みに求めた3つ目（$q$ を大きくするほど重みが集中すること）を確かめます。

**差の評価**：バーンスタイン多項式の項目で残した主張、つまり、$\tau$ によらない1つの $q$ で、$[0,1]$ のすべての $\tau$ について $|\tilde f(\tau)-B_q(\tau)|\le\varepsilon$ となることを示します。

方針は次のとおりです。$\tilde f(\tau)-B_q(\tau)$ を $k$ ごとの項の和に書き直し、その絶対値を、$\frac kq$ が $\tau$ に近い $k$ の項の和と、遠い $k$ の項の和で上から抑えます。どちらの和も $\frac\varepsilon2$ 以下にして、合わせて $\varepsilon$ 以下にします。近い項の和は、一様連続性で抑えます。遠い項の和は、有界性の $M$ と (XV-17) で抑え、$q$ を大きくとって $\frac\varepsilon2$ 以下にします。一様連続性の $\delta$ は点によらずにとれ、$M$ と (XV-17) の右辺 $\frac1{4q}$ も $\tau$ を含まないので、$q$ は $\tau$ によらずに選べます。

$\varepsilon>0$ を与えます。一様連続性で $\varepsilon'=\varepsilon/2$ とした $\delta$ と、有界性の $M$ をとります。$[0,1]$ の $\tau$ を1つ固定します。(XV-13)（$\sum_{k=0}^qb_{q,k}(\tau)=1$）の両辺に $\tilde f(\tau)$ を掛け、$k$ によらない $\tilde f(\tau)$ を和の中に入れると、$\tilde f(\tau)=\sum_{k=0}^q\tilde f(\tau)\,b_{q,k}(\tau)$ です。これから、$B_q(\tau)$ の定義の式を引きます。

$$
\tilde f(\tau)-B_q(\tau)=\sum_{k=0}^q\tilde f(\tau)\,b_{q,k}(\tau)-\sum_{k=0}^q\tilde f\Big(\frac kq\Big)\,b_{q,k}(\tau)
$$

2つの和を、同じ $k$ の項どうしでまとめます。

$$
\tilde f(\tau)-B_q(\tau)=\sum_{k=0}^q\Big(\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big)\,b_{q,k}(\tau)
$$

両辺の絶対値をとります。右辺には、三角不等式 $|x+y|\le|x|+|y|$ を、和の項に1つずつくり返し使うと、和の絶対値は、各項の絶対値の和以下です。

$$
|\tilde f(\tau)-B_q(\tau)|\le\sum_{k=0}^q\Big|\Big(\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big)\,b_{q,k}(\tau)\Big|
$$

$b_{q,k}(\tau)\ge0$ なので、各項の絶対値は、差の絶対値と $b_{q,k}(\tau)$ の積です。

$$
|\tilde f(\tau)-B_q(\tau)|\le\sum_{k=0}^q\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|\,b_{q,k}(\tau)
$$

右辺の和を、$\frac kq$ が $\tau$ に近い項（$\big|\frac kq-\tau\big|<\delta$）と、遠い項（$\big|\frac kq-\tau\big|\ge\delta$）に分けます。近い項だけの和と、遠い項だけの和は、和の記号の下に、$k$ の範囲 $0\le k\le q$ と、それぞれの条件を書いて表します。

$$
|\tilde f(\tau)-B_q(\tau)|\le\sum_{\substack{0\le k\le q\\|k/q-\tau|<\delta}}\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|\,b_{q,k}(\tau)+\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|\,b_{q,k}(\tau)
$$

近い項では $\big|\frac kq-\tau\big|<\delta$ なので、$\delta$ を一様連続性で $\varepsilon'=\frac\varepsilon2$ としてとったことから、$\big|\tilde f(\tau)-\tilde f\big(\frac kq\big)\big|<\frac\varepsilon2$ です。$b_{q,k}(\tau)\ge0$ なので、近い項の和で、各項の差を $\frac\varepsilon2$ に置き換えても、小さくなりません。

$$
\sum_{\substack{0\le k\le q\\|k/q-\tau|<\delta}}\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|\,b_{q,k}(\tau)\le\sum_{\substack{0\le k\le q\\|k/q-\tau|<\delta}}\frac\varepsilon2\,b_{q,k}(\tau)
$$

$\frac\varepsilon2$ は $k$ によらないので、和の外に出します。

$$
\sum_{\substack{0\le k\le q\\|k/q-\tau|<\delta}}\frac\varepsilon2\,b_{q,k}(\tau)=\frac\varepsilon2\sum_{\substack{0\le k\le q\\|k/q-\tau|<\delta}}b_{q,k}(\tau)
$$

右辺の和は、(XV-13) の左辺の和（値は $1$）から、遠い項の $b_{q,k}(\tau)$（どれも $0$ 以上）を除いたものなので、$1$ 以下です。

$$
\frac\varepsilon2\sum_{\substack{0\le k\le q\\|k/q-\tau|<\delta}}b_{q,k}(\tau)\le\frac\varepsilon2
$$

したがって、近い項の和について、次の式が成り立ちます。

$$
\sum_{\substack{0\le k\le q\\|k/q-\tau|<\delta}}\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|\,b_{q,k}(\tau)\le\frac\varepsilon2
$$

遠い項では、$\tilde f$ の値の差を、有界性で抑えます。$\tilde f(\tau)-\tilde f\big(\frac kq\big)$ を $\tilde f(\tau)+\big(-\tilde f\big(\frac kq\big)\big)$ とみて、三角不等式を使います。

$$
\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|\le|\tilde f(\tau)|+\Big|-\tilde f\Big(\frac kq\Big)\Big|
$$

符号を変えても絶対値は変わらないので、右辺の2つ目の項は $\big|\tilde f\big(\frac kq\big)\big|$ です。

$$
|\tilde f(\tau)|+\Big|-\tilde f\Big(\frac kq\Big)\Big|=|\tilde f(\tau)|+\Big|\tilde f\Big(\frac kq\Big)\Big|
$$

$\tau$ と $\frac kq$ はどちらも $[0,1]$ の点なので、有界性から $|\tilde f(\tau)|<M$、$\big|\tilde f\big(\frac kq\big)\big|<M$ です。これを右辺に使います。

$$
|\tilde f(\tau)|+\Big|\tilde f\Big(\frac kq\Big)\Big|<M+M
$$

右辺は $M+M=2M$ です。したがって、遠い項では、次の式が成り立ちます。

$$
\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|<2M
$$

次に、遠い項の $b_{q,k}(\tau)$ の和を、(XV-17) で抑えます。遠い項では $\big|\frac kq-\tau\big|\ge\delta$ で、両辺は $0$ 以上なので、2乗しても大小は変わりません。

$$
\Big(\frac kq-\tau\Big)^2\ge\delta^2
$$

両辺を正の数 $\delta^2$ で割ります。

$$
\frac{(k/q-\tau)^2}{\delta^2}\ge1
$$

両辺に $b_{q,k}(\tau)\ge0$ を掛けます。

$$
b_{q,k}(\tau)\le\frac{(k/q-\tau)^2}{\delta^2}\,b_{q,k}(\tau)
$$

この不等式を、遠い項について足します。

$$
\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}b_{q,k}(\tau)\le\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}\frac{(k/q-\tau)^2}{\delta^2}\,b_{q,k}(\tau)
$$

右辺の各項は $0$ 以上なので、近い項の分も足して、和を $k=0$ から $q$ までに広げても、小さくなりません。

$$
\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}\frac{(k/q-\tau)^2}{\delta^2}\,b_{q,k}(\tau)\le\sum_{k=0}^q\frac{(k/q-\tau)^2}{\delta^2}\,b_{q,k}(\tau)
$$

$\frac1{\delta^2}$ は $k$ によらないので、和の外に出します。

$$
\sum_{k=0}^q\frac{(k/q-\tau)^2}{\delta^2}\,b_{q,k}(\tau)=\frac1{\delta^2}\sum_{k=0}^q\Big(\frac kq-\tau\Big)^2b_{q,k}(\tau)
$$

右辺の和に、(XV-17) を使います。

$$
\frac1{\delta^2}\sum_{k=0}^q\Big(\frac kq-\tau\Big)^2b_{q,k}(\tau)\le\frac1{4q\delta^2}
$$

したがって、遠い項の $b_{q,k}(\tau)$ の和について、次の式が成り立ちます。

$$
\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}b_{q,k}(\tau)\le\frac1{4q\delta^2}
$$

$\delta$ は $\varepsilon$ からとったもので、$q$ によりません。そのため、$q$ を大きくするほど、上界の $\frac1{4q\delta^2}$ は $0$ に近づき、$\frac kq$ が $\tau$ から $\delta$ 以上離れた $k$ の重みの和は、小さく抑えられます。これが、重みに求めた3つ目（$q$ を大きくするほど重みが集中すること）を、式で確かめたものです。

遠い項の和で、各項の差を $2M$ に置き換えると、$b_{q,k}(\tau)\ge0$ なので、小さくなりません。

$$
\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|\,b_{q,k}(\tau)\le\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}2M\,b_{q,k}(\tau)
$$

$2M$ は $k$ によらないので、和の外に出します。

$$
\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}2M\,b_{q,k}(\tau)=2M\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}b_{q,k}(\tau)
$$

右辺の和に、遠い項の $b_{q,k}(\tau)$ の和の評価を使います。

$$
2M\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}b_{q,k}(\tau)\le2M\cdot\frac1{4q\delta^2}
$$

右辺を約分します。

$$
2M\cdot\frac1{4q\delta^2}=\frac M{2q\delta^2}
$$

したがって、遠い項の和について、次の式が成り立ちます。

$$
\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|\,b_{q,k}(\tau)\le\frac M{2q\delta^2}
$$

ここで、差の評価のここまでを、まとめます。方針は、$|\tilde f(\tau)-B_q(\tau)|$ を、近い項の和と遠い項の和で上から抑え、どちらの和も $\frac\varepsilon2$ 以下にして、合わせて $\varepsilon$ 以下にすることでした。近い項の和は、$\delta$ を一様連続性で $\varepsilon'=\frac\varepsilon2$ としてとったので、すでに $\frac\varepsilon2$ 以下です。遠い項の和は、直前の式のとおり $\frac M{2q\delta^2}$ 以下です。

この2つの評価は、$2$ 以上のどの整数 $q$ でも成り立ちます。$q$ は、バーンスタイン多項式の項目で $2$ 以上の整数としただけで、値はまだ決めていないからです。一方、$\delta$ と $M$ は、$\varepsilon$ と $\tilde f$ から、$q$ と関係なく、先に決めてあります。そのため、遠い項の和の上界 $\frac M{2q\delta^2}$ の中で、これから選べるのは $q$ だけです。$q$ を大きくするほど、分母の $2q\delta^2$ が大きくなるので、上界は小さくなります。そこで、$q$ を選んで、上界を残りの $\frac\varepsilon2$ 以下にします。

直前の段落の「$2$ 以上」は、3つの和で置いた仮定です。(XV-15) と (XV-16) の導出では、$0$ 以上の整数 $r$ について示した (XV-11) を、$r=q-1$ と $r=q-2$ として使いました。そのため、$q-1$ と $q-2$ がどちらも $0$ 以上、つまり $q\ge2$ でないと、この導出は成り立ちません。(XV-17) と遠い項の和の評価は、この仮定のもとで導いたので、これから選ぶ $q$ も、$2$ 以上の整数にします。

上界が $\frac\varepsilon2$ 以下になる条件を、$q$ について解きます。

$$
\frac M{2q\delta^2}\le\frac\varepsilon2
$$

両辺に正の数 $\frac{2q}\varepsilon$ を掛けます。正の数を掛けても大小は変わらず、逆に $\frac\varepsilon{2q}$ を掛ければ上の不等式に戻るので、次の不等式は、上の不等式と同じ条件です。

$$
\frac M{\varepsilon\delta^2}\le q
$$

$M$、$\varepsilon$、$\delta$ は $\tau$ によらずに決めた正の数なので、$\frac M{\varepsilon\delta^2}$ も、$\tau$ によらない1つの正の数です。また、$q$ は、バーンスタイン多項式の項目で、$2$ 以上の整数としました（(XV-15)・(XV-16) の導出で、$q-1$ と $q-2$ を $0$ 以上にするためです）。$\frac M{\varepsilon\delta^2}$ 以上の最小の整数と $2$ の、大きいほうを $q$ にとれば、$q$ は $2$ 以上の整数で、$\frac M{\varepsilon\delta^2}\le q$ を満たします。この $q$ では $\frac M{2q\delta^2}\le\frac\varepsilon2$ なので、遠い項の和は $\frac\varepsilon2$ 以下です。

差の評価の初めに、近い項と遠い項に分けた式は、次のとおりでした。

$$
|\tilde f(\tau)-B_q(\tau)|\le\sum_{\substack{0\le k\le q\\|k/q-\tau|<\delta}}\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|\,b_{q,k}(\tau)+\sum_{\substack{0\le k\le q\\|k/q-\tau|\ge\delta}}\Big|\tilde f(\tau)-\tilde f\Big(\frac kq\Big)\Big|\,b_{q,k}(\tau)
$$

右辺の近い項の和は $\frac\varepsilon2$ 以下で、遠い項の和も、この $q$ では $\frac\varepsilon2$ 以下です。2つの和を、それぞれ $\frac\varepsilon2$ に置き換えても、右辺は小さくなりません。

$$
|\tilde f(\tau)-B_q(\tau)|\le\frac\varepsilon2+\frac\varepsilon2
$$

右辺は $\frac\varepsilon2+\frac\varepsilon2=\varepsilon$ なので、$|\tilde f(\tau)-B_q(\tau)|\le\varepsilon$ です。$q$ は $\tau$ によらずに選んだので、これは $[0,1]$ のすべての $\tau$ で成り立ちます。したがって、$\tilde w=B_q$ とできます。

最後に、区間を $[-1,1]$ に戻します。「区間を $[0,1]$ に移す」の項目と同じく、$w(t)=\tilde w\big(\frac{t+1}2\big)$ とおきます。$\tilde w=B_q$ なので、次の式です。

$$
w(t)=B_q\Big(\frac{t+1}2\Big)\tag{XV-18}
$$

$B_q(\tau)$ は、$q$ 次以下の多項式なので、$\tau^j$（$j=0,1,\dots,q$）のスカラー倍の和です。$\tau$ に $\frac{t+1}2$ を入れると、各 $\tau^j$ は $\big(\frac{t+1}2\big)^j$ になり、これは展開すると $t$ の $j$ 次の多項式です。$j$ は $q$ 以下なので、$w$ は $t$ の $q$ 次以下の多項式です。

$[-1,1]$ の $t$ に対して $\tau=\frac{t+1}2$ とおきます。$-1\le t\le1$ の各辺に $1$ を足して $2$ で割ると $0\le\tau\le1$ なので、$\tau$ は $[0,1]$ に入ります。$2\tau-1=t$ なので、$\tilde f$ の定義と $w$ の式から、次のとおりです。

$$
f(t)=f(2\tau-1)=\tilde f(\tau),\qquad w(t)=B_q\Big(\frac{t+1}2\Big)=B_q(\tau)
$$

$[0,1]$ のすべての $\tau$ で $|\tilde f(\tau)-B_q(\tau)|\le\varepsilon$ なので、次のとおりです。

$$
|f(t)-w(t)|=|\tilde f(\tau)-B_q(\tau)|\le\varepsilon\qquad(-1\le t\le1)\tag{XV-19}
$$

これで、ワイエルシュトラスの近似定理が示せました。

**近似定理から分かること**：(XV-19) の $\varepsilon$ は、どんな正の数でもかまいません。そのため、$[-1,1]$ の連続関数は、区間のすべての点で同時に、いくらでも近い多項式で近似できます。この近さは、どの点でも差が $\varepsilon$ 以下という意味です。離れ具合を決めたときの「近い」（差の2乗の積分が小さい）は、幅の狭い突起のように、1点で差が大きくても成り立ちましたが、(XV-19) の近さは、差が $\varepsilon$ を超える点を1つも許しません。完全性の証明では、この近さから、$f$ と $w$ の離れ具合を上から抑えます。

証明で $f$ について使ったのは、連続であることだけです。一様連続性と有界性は、連続性から導きました。微分できることは使っていないので、$|t|$ のように、$t=0$ で微分できない（$t=0$ の左側では傾きが $-1$、右側では $1$ に分かれる）関数にも、近似定理は当てはまります。

近さと、多項式の次数の関係も分かります。$w$ は $t$ の $q$ 次以下の多項式で、証明では、$q$ を、次の不等式を満たす $2$ 以上の整数にとりました。

$$
q\ge\frac M{\varepsilon\delta^2}
$$

$\delta$ は、一様連続性で $\varepsilon'=\frac\varepsilon2$ としてとった数で、距離が $\delta$ より小さい2点では、$\tilde f$ の値の差が $\frac\varepsilon2$ より小さくなります。$M$ は有界性でとった数で、$\varepsilon$ によりません。

$\varepsilon$ を、それより小さい正の数 $\varepsilon_1$ に変えて、近似を細かくするときを考えます。$\varepsilon_1$ に対して（$\varepsilon'=\frac{\varepsilon_1}2$ として）とった $\delta$ は、$\varepsilon$ に対しても使えます。距離が $\delta$ より小さい2点で、値の差が $\frac{\varepsilon_1}2$ より小さければ、$\frac\varepsilon2$ よりも小さいからです。この同じ $\delta$ を両方に使って比べると、$\varepsilon_1<\varepsilon$ で、$M$ と $\delta$ は同じ正の数なので、不等式の右辺は $\varepsilon_1$ のほうが大きくなります。

$$
\frac M{\varepsilon_1\delta^2}>\frac M{\varepsilon\delta^2}
$$

同じ $\delta$ で比べるかぎり、近さを細かく求めるほど、この証明で $q$ に課す不等式の右辺は大きくなります。ただし、$q\ge\frac M{\varepsilon\delta^2}$ は、この証明の作り方で $q$ を選ぶための条件です。近似に必要な次数の最小値を示したものではありません。

**例（$f(t)=|t|$、$q=2$）**：証明の手順に、値をはめます。$\tilde f(\tau)=f(2\tau-1)=|2\tau-1|$ で、$\tilde f(0)=1$、$\tilde f\big(\frac12\big)=0$、$\tilde f(1)=1$ です。$b_{2,0}(\tau)=(1-\tau)^2$、$b_{2,1}(\tau)=2\tau(1-\tau)$、$b_{2,2}(\tau)=\tau^2$ なので、バーンスタイン多項式は次のとおりです。

$$
B_2(\tau)=1\cdot(1-\tau)^2+0\cdot2\tau(1-\tau)+1\cdot \tau^2=(1-\tau)^2+\tau^2
$$

$\tau=\frac{t+1}2$ とおくと $1-\tau=\frac{1-t}2$ なので、$w(t)=B_2\big(\frac{t+1}2\big)$ は次のとおりです。

$$
w(t)=\frac{(1-t)^2+(1+t)^2}4=\frac{2+2t^2}4=\frac{1+t^2}2
$$

$t^2=|t|^2$ なので、$|t|$ との差は $w(t)-|t|=\frac{1-2|t|+|t|^2}2=\frac{(1-|t|)^2}2$ で、$0$ 以上 $\frac12$ 以下です。最大は $t=0$ での $\frac12$ です。

![|t| と、バーンスタイン多項式から作った w](figures/mp24_bernstein_abs.png)

*$f(t)=|t|$（黒）と、(XV-18) の $w(t)=B_q\big(\frac{t+1}2\big)$（$q=2$ は灰、$8$ は青、$32$ は橙、$128$ は緑）。図の計算では $2001$ 個の格子点を使っています。*

**格子点の間を含めた最大誤差**。図に描いたどの曲線も、原点付近で誤差が大きく見えます。ここでは $f(t)=|t|$ に限り、すべての整数 $q\ge2$ で最大の位置と値を求めます。この例の中だけ、$q$ ごとの誤差を $E_q(t):=w(t)-|t|$ とします。

1. **片側で誤差を書く**。$\tau=(t+1)/2$ とします。$t$ を $-t$ に変えると $\tau$ は $1-\tau$ になります。(XV-12) では $b_{q,k}(1-\tau)=b_{q,q-k}(\tau)$ で、標本値 $|2k/q-1|$ は $k$ を $q-k$ に変えても同じです。したがって (XV-14) の和を逆から取ると $w(-t)=w(t)$ です。

$t\ge0$ では $|t|=2\tau-1$ です。(XV-15) の両辺に $2/q$ を掛け、(XV-13) を引くと、$2\tau-1=\sum_{k=0}^q(2k/q-1)b_{q,k}(\tau)$ です。(XV-14) からこの和を引けば、$k\ge q/2$ の項は消えます。

$$
E_q(t)=2\sum_{0\le k<q/2}\left(1-\frac{2k}{q}\right)b_{q,k}(\tau)
\qquad (0\le t\le1).\tag{XV-19a}
$$

2. **最大の位置を決める**。残った各項は非負です。$\tau\ge1/2$ での増減を見るため、(XV-12) から $\tau^k$ と $(1-\tau)^k$ を組にします。

$$
b_{q,k}(\tau)=\binom qk
\left[\frac14-\left(\tau-\frac12\right)^2\right]^k
(1-\tau)^{q-2k}
\qquad (k<q/2).\tag{XV-19b}
$$

角括弧の中は $\tau(1-\tau)$ です。$\tau$ が $1/2$ から $1$ へ増すと二つの因子は非負で増えず、$k=0$ の項の $(1-\tau)^q$ は厳密に減少します。したがって (XV-19a) の和は $0\le t\le1$ で厳密に減少します。偶関数なので、絶対誤差の最大は $t=0$ でだけ取ります。

3. **原点での和を計算する**。$t=0$ なら $\tau=1/2$ です。$k<q/2$ を満たす最大の整数を $h$ とします。二項係数の階乗表示で分子の $q$ を約分すると、$\frac{q-k}{q}\binom qk=\binom{q-1}k$、$\frac{k}{q}\binom qk=\binom{q-1}{k-1}$ です。後者の $k=0$ では右辺を $0$ と定めます。$(q-2k)/q$ をこの二つの係数の差に分けると、隣り合う項が消えます。

$$
\begin{aligned}
E_q(0)&=2^{1-q}\sum_{k=0}^h\left(1-\frac{2k}{q}\right)\binom qk\\
&=2^{1-q}\sum_{k=0}^h\left(\binom{q-1}k-\binom{q-1}{k-1}\right)
=2^{1-q}\binom{q-1}h .
\end{aligned}\tag{XV-19c}
$$

正の整数 $r$ に対し、$q=2r$ なら $h=r-1$ で $\binom{2r-1}{r-1}=\frac12\binom{2r}r$、$q=2r+1$ なら $h=r$ です。よって

$$
E_{2r}(0)=E_{2r+1}(0)=\frac1{4^r}\binom{2r}{r} .\tag{XV-19d}
$$

$r$ を一つ増やしたときの比は、階乗を約分して $(2r+2)(2r+1)/(4(r+1)^2)=(2r+1)/(2r+2)<1$ です。最大誤差は偶数とその次の奇数で等しく、次の偶数で小さくなります。

| $q$ | $2$ と $3$ | $8$ | $32$ | $128$ |
|---|---|---|---|---|
| 最大絶対誤差 | $1/2$ | $35/128$ | 約 $0.139950$ | 約 $0.070386$ |

図の格子点には原点が含まれます。格子上の最大値と (XV-19d) を照合できます。

**近似定理の証明のまとめ**：ワイエルシュトラスの近似定理は、$C([-1,1];\mathbb R)$ の関数 $f$ と $\varepsilon>0$ に対して、(XV-19) のように、区間のすべての $t$ で $|f(t)-w(t)|\le\varepsilon$ となる多項式 $w$ がある、という主張でした。その証明は、次の順に進めました。

1. 「区間を $[0,1]$ に移す」の項目で、$\tilde f(\tau)=f(2\tau-1)$ について、$[0,1]$ のすべての $\tau$ で $|\tilde f(\tau)-\tilde w(\tau)|\le\varepsilon$ となる多項式 $\tilde w$ を見つければよいことを示しました（$w(t)=\tilde w\big(\frac{t+1}2\big)$ とおけば、$w$ が求める多項式です）。
2. 「一様連続性」と「有界性」の項目で、$[0,1]$ の上の連続関数 $\tilde f$ について、一様連続性（$\delta$ を点によらずにとれること）と、有界性（すべての $\tau$ で $|\tilde f(\tau)|<M$ となる正の数 $M$ があること）を示しました。
3. 「バーンスタイン多項式」の項目で、$\tilde f$ の値を $q+1$ 個の点 $\frac kq$ で拾い、重み $b_{q,k}(\tau)$ をつけて足したバーンスタイン多項式 $B_q$ を作りました。各重みは $q$ 次の多項式なので、$B_q$ は $q$ 次以下の多項式です。重みは $0$ 以上で、足すと $1$ になる（(XV-13)）ので、$B_q(\tau)$ は拾った値の重みつきの平均です。
4. 「3つの和」の項目で、(XV-13)〜(XV-16) を組み合わせて、$\frac kq$ と $\tau$ の距離の2乗の重みつきの平均（$\frac kq$ の $\tau$ のまわりの散らばり）が $\frac1{4q}$ 以下であること（(XV-17)）を導きました。
5. 「差の評価」の項目で、一様連続性で $\varepsilon'=\frac\varepsilon2$ としてとった $\delta$ について、$\big|\frac kq-\tau\big|<\delta$ の近い項の和を一様連続性で、それ以外の遠い項の和を有界性と (XV-17) で、どちらも $\frac\varepsilon2$ 以下に抑えました。$\tau$ によらない $q$（$q\ge\frac M{\varepsilon\delta^2}$ となる $2$ 以上の整数）で、すべての $\tau$ について $|\tilde f(\tau)-B_q(\tau)|\le\varepsilon$ となるので、$\tilde w=B_q$ とできました。

<a id="p15-5"></a>

## 5. 多項式から作った組の完全性

**完全性の証明**：ワイエルシュトラスの近似定理が示せたので、これを使って、完全性を証明します。$f\in C([-1,1];\mathbb R)$ と $0$ 以上の整数 $N$ に対して、$s_N$ は、$e_0,\dots,e_N$ と $f$ との内積を係数にして足した和でした。

$$
s_N=\sum_{k=0}^N\langle e_k,f\rangle\,e_k
$$

示すのは、$\chi_0,\chi_1,\chi_2,\dots$ のすべてから作った組 $e_0,e_1,e_2,\dots$ が完全であること、つまり、$C([-1,1];\mathbb R)$ のどの関数 $f$ についても、$f$ と $s_N$ の離れ具合が、$N\to\infty$ で $0$ に近づくことです。

$$
\lim_{N\to\infty}\langle f-s_N,f-s_N\rangle=0\tag{XV-20}
$$

$f\in C([-1,1];\mathbb R)$ と $\varepsilon>0$ を与えて、ワイエルシュトラスの近似定理の多項式 $w$ をとり、$w$ の次数が $D$ 以下となる、$0$ 以上の整数 $D$ をとります。$w$ は、(XV-19) の左端と右端のとおり、区間のすべての $t$ で次の不等式を満たします。

$$
|f(t)-w(t)|\le\varepsilon\qquad(-1\le t\le1)
$$

示す式の $\langle f-s_N,f-s_N\rangle$ は、$f$ と $s_N$ の差の、自分自身との内積です。内積は積分なので、これは、差の2乗を区間全体で積分した値です。一方、近似定理の不等式は、$f$ と $w$ の差を、区間の点ごとに抑えます。2つの式は、$f$ と比べる関数（$s_N$ と $w$）と、近さの測り方（差の2乗の積分と、点ごとの差）の2点で違います。この2つの違いを、近さの測り方、比べる関数の順に、1つずつ埋めます。

まず、近さの測り方の違いを埋めます。$f$ と $w$ の離れ具合 $\langle f-w,f-w\rangle$ は、差の2乗の積分なので、点ごとの不等式を、積分する前に2乗します。$f(t)-w(t)$ は実数なので、$|f(t)-w(t)|^2=\big(f(t)-w(t)\big)^2$ です。点ごとの不等式の両辺は $0$ 以上なので、両辺を2乗しても大小は変わらず、区間のすべての $t$ で次のとおりです。

$$
\big(f(t)-w(t)\big)^2\le\varepsilon^2\qquad(-1\le t\le1)
$$

区間のすべての $t$ で、積分する関数 $\big(f(t)-w(t)\big)^2$ は $\varepsilon^2$ 以下なので、その積分は、$\varepsilon^2$ の積分以下です。$\varepsilon^2$ は $t$ によらないので、その積分は、$\varepsilon^2$ に区間の長さ $2$ を掛けた $2\varepsilon^2$ です。

$$
\langle f-w,f-w\rangle=\int_{-1}^1\big(f(t)-w(t)\big)^2\,dt\le\int_{-1}^1\varepsilon^2\,dt=2\varepsilon^2
$$

完全性の主張のあとに述べた方針の式 $\langle f-s_N,f-s_N\rangle\le\langle f-w,f-w\rangle\le2\varepsilon^2$ のうち、右側の不等号は、この不等式です。

逆に、離れ具合が小さくても、差がどの点でも小さいとは限りません。「近似定理から分かること」で述べたとおり、点ごとの近さは、差が $\varepsilon$ を超える点を1つも許しませんが、離れ具合は、幅の狭い突起のように、差が大きい点を含んでいても小さくなるからです。そのため、近似定理は、点ごとの近さから離れ具合の近さを導く向きで使います。

次に、比べる関数の違いを埋めます。$s_N$ は、$e_0,\dots,e_N$ の線形結合のなかで $f$ に最も近いので、$w$ がその線形結合の1つであれば、方針の式の左側の不等号 $\langle f-s_N,f-s_N\rangle\le\langle f-w,f-w\rangle$ が言えます。$w$ がその線形結合の1つになるように、方針のとおり、$N\ge D$ のすべての $N$ で示します。まず、$w$ が $e_0,\dots,e_D$ の線形結合であることを確かめます。$\chi_0$ は、$e_0=\chi_0/\sqrt2$ から $\chi_0=\sqrt2\,e_0$ です。

$k\ge1$ では、直交化で $\chi_k$ を入れた回に、$y=\chi_k-r$、$r=\sum_{i=0}^{k-1}\langle e_i,\chi_k\rangle\,e_i$ とおきました。$y$ を $k$ 回微分すると定数 $k!$ になり、$0$ ではないので（$y=0$ なら、微分も $0$ です）、どの回でも $y\neq0$ で、内積の3つ目の性質（零ベクトルでないベクトルのノルムの2乗は正）から、$\langle y,y\rangle>0$ です。

(XIV-3) の直後では、$|y\rangle\neq0$ なら、$|y\rangle$ を $\sqrt{\langle y|y\rangle}$ で割って規格化したベクトル $|u_{p+1}\rangle=|y\rangle/\sqrt{\langle y|y\rangle}$ を、組に加えました。Part XV §2 では、$|u_i\rangle$ を $e_{i-1}$ に、$p$ を $k$ に置き換えて、同じことを関数で行いました。$p=k$ なので、加える $|u_{p+1}\rangle=|u_{k+1}\rangle$ は $e_k$ にあたり、$y$ を $\sqrt{\langle y,y\rangle}$ で割って規格化した関数を $e_k$ としました。そこでは文で述べただけでしたが、式で書くと、次のとおりです。

$$
e_k=\frac{y}{\sqrt{\langle y,y\rangle}}\tag{XV-21}
$$

(XV-21) の両辺に $\sqrt{\langle y,y\rangle}$ を掛けると、$y=\sqrt{\langle y,y\rangle}\,e_k$ です。$y=\chi_k-r$ を移項して $\chi_k=y+r$ とし（1つ目の等号）、$y$ に $\sqrt{\langle y,y\rangle}\,e_k$ を入れ（2つ目の等号）、$r$ に和の式を入れると（3つ目の等号）、次の式になります。

$$
\chi_k=y+r=\sqrt{\langle y,y\rangle}\,e_k+r=\sqrt{\langle y,y\rangle}\,e_k+\sum_{i=0}^{k-1}\langle e_i,\chi_k\rangle\,e_i\tag{XV-22}
$$

したがって、$k=0$ も含めて、各 $\chi_k$ は $e_0,\dots,e_k$ の線形結合です。$D$ 次以下の多項式 $w$ は、$\chi_k(t)=t^k$ を使って、$\chi_0,\dots,\chi_D$ の、実数を係数にした線形結合で書けます。このことを、$w$ の作り方から確かめます。そのあとで、その線形結合の各 $\chi_k$ に、$e_0,\dots,e_k$ の線形結合を代入して、$w$ を $e_0,\dots,e_D$ の線形結合で書きます。

完全性の証明の初めでは、区間のすべての $t$ で $|f(t)-w(t)|\le\varepsilon$ となる多項式 $w$ をとりましたが、どの多項式をとるかは決めていませんでした。近似定理は、そのような多項式があることを示したので、ここで、その $w$ を、近似定理の証明で作った多項式に決めます。この多項式は、(XV-19) のとおり、区間のすべての $t$ で $|f(t)-w(t)|\le\varepsilon$ を満たすので、初めの条件を満たします。

近似定理の証明の中だけで使うとした記号のうち、$\tau$、$\tilde f$、$q$、$b_{q,k}$、$B_q$ を、$w$ を $\chi_0,\dots,\chi_D$ の線形結合で書くところまで、その証明と同じ意味で使います。それぞれの意味と式を、作った順に再掲します。

$\tau$ は、区間 $[0,1]$ の点です。$\tau$ が $0$ から $1$ まで動くと、$t=2\tau-1$ は $-1$ から $1$ まで動きます。$\tilde f$ は、$f$ を $[0,1]$ に移した関数で、「区間を $[0,1]$ に移す」項目で、次のようにおきました。

$$
\tilde f(\tau)=f(2\tau-1)\qquad(0\le\tau\le1)\qquad\text{(XV-9) の再掲}
$$

$q$ は、「バーンスタイン多項式」の項目でとった $2$ 以上の整数で、$\tilde f$ の値を拾う $q+1$ 個の点 $\frac kq$（$k=0,1,\dots,q$）を決めるものです。$b_{q,k}$ は、点 $\frac kq$ での値 $\tilde f\big(\frac kq\big)$ にかける重みで、$B_q$ は、重みをかけた値を $k$ について足した多項式（$\tilde f$ のバーンスタイン多項式）です。式は、次のとおりでした。

$$
b_{q,k}(\tau)=\binom qk\tau^k(1-\tau)^{q-k},\qquad B_q(\tau)=\sum_{k=0}^q\tilde f\Big(\frac kq\Big)\,b_{q,k}(\tau)\qquad\text{(XV-12), (XV-14) の再掲}
$$

(XV-14) の和では $\tau^q$ の項が打ち消し合うことがあり、$B_q$ の次数は $q$ 以下です。たとえば $\tilde f$ が定数 $1$ なら (XV-13) から $B_q=1$ です。近似定理の証明では、$[0,1]$ のすべての $\tau$ で $|\tilde f(\tau)-B_q(\tau)|\le\varepsilon$ となるように $q$ を選び、次のように $w$ を定めました。

$$
w(t)=B_q\Big(\frac{t+1}2\Big)\qquad\text{(XV-18) の再掲}
$$

そこでは、$w$ が $t$ の $q$ 次以下の多項式であることを、文で述べただけでした。ここでは、$w$ を $t$ のべきの和に展開して、そのことを式で確かめ、係数が実数であることも確かめます。

$B_q$ の定義の和の添字 $k$ は、このあと $t$ のべきの指数に使うので、$j$ と書き替えます（次の式の1つ目の等号）。$b_{q,j}$ の定義を代入します（2つ目の等号）。

$$
B_q(\tau)=\sum_{j=0}^q\tilde f\Big(\frac jq\Big)\,b_{q,j}(\tau)=\sum_{j=0}^q\tilde f\Big(\frac jq\Big)\binom qj\tau^j(1-\tau)^{q-j}
$$

$w(t)=B_q\big(\frac{t+1}2\big)$ なので、$\tau$ に $\frac{t+1}2$ を入れます。$1-\tau$ は、$1-\frac{t+1}2=\frac{2-(t+1)}2=\frac{1-t}2$ になります。

$$
w(t)=\sum_{j=0}^q\tilde f\Big(\frac jq\Big)\binom qj\Big(\frac{t+1}2\Big)^j\Big(\frac{1-t}2\Big)^{q-j}
$$

$\big(\frac{t+1}2\big)^j=\frac{(t+1)^j}{2^j}$、$\big(\frac{1-t}2\big)^{q-j}=\frac{(1-t)^{q-j}}{2^{q-j}}$ で、分母の積は $2^j\cdot2^{q-j}=2^q$ です。そこで、各項を、分子 $(t+1)^j(1-t)^{q-j}$ を $2^q$ で割る形に書きます（次の式の1つ目の等号）。$j$ によらない $\frac1{2^q}$ を、和の外に出します（2つ目の等号）。

$$
w(t)=\sum_{j=0}^q\tilde f\Big(\frac jq\Big)\binom qj\frac{(t+1)^j(1-t)^{q-j}}{2^q}=\frac1{2^q}\sum_{j=0}^q\tilde f\Big(\frac jq\Big)\binom qj(t+1)^j(1-t)^{q-j}
$$

$(t+1)^j$ と $(1-t)^{q-j}$ を、二項定理で展開します。二項定理は、次の式でした。

$$
(u+v)^r=\sum_{k=0}^r\binom rk u^kv^{r-k}\qquad\text{(XV-10) の再掲}
$$

$(t+1)^j$ では、$u=t$、$v=1$、$r=j$ とし、和の添字を $l$ と書きます。$(1-t)^{q-j}$ では、$u=-t$、$v=1$、$r=q-j$ とし（$-t+1=1-t$ です）、和の添字を $l'$ と書いて、$(-t)^{l'}=(-1)^{l'}t^{l'}$ とします。どちらも、$v=1$ の累乗は $1$ です。

$$
(t+1)^j=\sum_{l=0}^j\binom jl t^l,\qquad(1-t)^{q-j}=\sum_{l'=0}^{q-j}\binom{q-j}{l'}(-1)^{l'}t^{l'}
$$

2つの和を掛けます。左の和の各項と右の和の各項の積を、すべての組について足し、$t^l\cdot t^{l'}=t^{l+l'}$ とします。

$$
(t+1)^j(1-t)^{q-j}=\sum_{l=0}^j\sum_{l'=0}^{q-j}\binom jl\binom{q-j}{l'}(-1)^{l'}t^{l+l'}
$$

これを、$\frac1{2^q}$ を和の外に出した $w$ の式の $(t+1)^j(1-t)^{q-j}$ に代入します。

$$
w(t)=\frac1{2^q}\sum_{j=0}^q\tilde f\Big(\frac jq\Big)\binom qj\sum_{l=0}^j\sum_{l'=0}^{q-j}\binom jl\binom{q-j}{l'}(-1)^{l'}t^{l+l'}
$$

外側の $\frac1{2^q}$ と、$j$ ごとの $\tilde f\big(\frac jq\big)\binom qj$ を、分配法則で、内側の和の各項に掛けます。

$$
w(t)=\sum_{j=0}^q\sum_{l=0}^j\sum_{l'=0}^{q-j}\frac1{2^q}\tilde f\Big(\frac jq\Big)\binom qj\binom jl\binom{q-j}{l'}(-1)^{l'}\,t^{l+l'}
$$

各項は、$t^{l+l'}$ に実数を掛けたものです。$\tilde f\big(\frac jq\big)$ は、実数値の関数 $f$ から作った $\tilde f$ の値です。二項係数は、正の数である階乗どうしの割り算なので、正の数です。$(-1)^{l'}$ と $\frac1{2^q}$ も実数です。

$0\le l\le j$ と $0\le l'\le q-j$ を辺ごとに足すと、指数 $l+l'$ は $0$ 以上 $q$ 以下です。その指数を $k$ と書くと、$k$ のとりうる値は $0,1,\dots,q$ です（どの値にも、それを指数とする添字の組 $(j,l,l')$ があります。$0\le k\le q$ のとき、$j=l=k$、$l'=0$ とすると、$0\le l\le j$ と $0\le l'\le q-j$ を満たし、$l+l'=k$ です）。

ここから、和の項を、$t$ の指数 $k$ ごとに集めます。項の係数は6つの因子の積で長く、足す添字の組には3つの条件が付いているので、先に、係数と、添字の組の集合に、名前を付けます。

分配法則で内側の和の各項に掛けたあとの $w$ の式で、$t^{l+l'}$ に掛かっている実数を、$h_{j,l,l'}$ と書きます。

$$
h_{j,l,l'}=\frac1{2^q}\tilde f\Big(\frac jq\Big)\binom qj\binom jl\binom{q-j}{l'}(-1)^{l'}
$$

この記号で、その $w$ の式を書き直すと、次のようになります。

$$
w(t)=\sum_{j=0}^q\sum_{l=0}^j\sum_{l'=0}^{q-j}h_{j,l,l'}\,t^{l+l'}
$$

この三重の和で足す添字の組 $(j,l,l')$ を、1つの集合にまとめます。条件を満たすものを集めた集合は、張る空間を定めたときと同じく、$\{\,x\mid y\,\}$（条件 $y$ を満たす $x$ をすべて集めた集合）の形で書きます。実数の集合を $\mathbb R$ と書いてきたのと同じく、整数の集合を $\mathbb Z$ と書きます。三重の和では、$j$ を $0$ から $q$ まで、$l$ を $0$ から $j$ まで、$l'$ を $0$ から $q-j$ まで動かすので、足す添字の組の全体は、次の $\Gamma$ です。

$$
\Gamma=\{\,(j,l,l')\mid j,l,l'\in\mathbb Z,\ 0\le j\le q,\ 0\le l\le j,\ 0\le l'\le q-j\,\}
$$

$j,l,l'$ はどれも $0$ 以上 $q$ 以下の整数なので、$\Gamma$ の要素は有限個です。三重の和は、$\Gamma$ の要素ごとに、その項 $h_{j,l,l'}t^{l+l'}$ を1回ずつ足したものです。$\Gamma$ のすべての要素について、項を1回ずつ足した和を、$\sum_{(j,l,l')\in\Gamma}$ と書きます。有限個の項の和なので、どの順序で足しても和は同じで、この書き方で和が1つに決まります。

$$
w(t)=\sum_{(j,l,l')\in\Gamma}h_{j,l,l'}\,t^{l+l'}
$$

$\Gamma$ の要素を、指数 $l+l'$ の値で分けます。$k=0,1,\dots,q$ のそれぞれについて、$\Gamma$ の要素のうち $l+l'=k$ となるものの全体を、$\Gamma_k$ と書きます。

$$
\Gamma_k=\{\,(j,l,l')\in\Gamma\mid l+l'=k\,\}\qquad(k=0,1,\dots,q)
$$

指数 $l+l'$ は、整数どうしの和なので整数です。また、$0\le l\le j$ と $0\le l'\le q-j$ を辺ごとに足して、$0$ 以上 $q$ 以下であることを確かめました。指数は要素ごとに1つの値なので、$\Gamma$ の各要素は、$\Gamma_0,\dots,\Gamma_q$ のちょうど1つに入ります。また、そのとき、$0,1,\dots,q$ のどの値にも、それを指数とする添字の組があることも確かめたので（$j=l=k$、$l'=0$ の組です）、どの $\Gamma_k$ も空ではありません。そのため、次の式で $\Gamma_k$ について足す和は、どれも1つ以上の項の和です。

$\Gamma$ の各要素がちょうど1つの $\Gamma_k$ に入るので、$k$ ごとに $\Gamma_k$ の要素の項を足し、その和を $k=0,1,\dots,q$ について足すと、$\Gamma$ のすべての要素の項を1回ずつ足したことになります。$\sum_{(j,l,l')\in\Gamma}$ の和は、どの順序で足しても同じなので、この足し方でも値は変わりません。そこで、$w(t)=\sum_{(j,l,l')\in\Gamma}h_{j,l,l'}\,t^{l+l'}$ の右辺を、この足し方で書きます（次の式の1つ目の等号）。$\Gamma_k$ の要素では $l+l'=k$ なので、$t^{l+l'}$ を $t^k$ と書きます（2つ目の等号）。$\Gamma_k$ の要素の項は、どれも $t^k$ を含むので、各 $k$ について、分配法則で、$t^k$ を $\Gamma_k$ についての和の外に出します（3つ目の等号）。

$$
\begin{aligned}
w(t)&=\sum_{k=0}^q\ \sum_{(j,l,l')\in\Gamma_k}h_{j,l,l'}\,t^{l+l'}\\
&=\sum_{k=0}^q\ \sum_{(j,l,l')\in\Gamma_k}h_{j,l,l'}\,t^k\\
&=\sum_{k=0}^q\Big(\sum_{(j,l,l')\in\Gamma_k}h_{j,l,l'}\Big)t^k
\end{aligned}
$$

括弧の中は、実数 $h_{j,l,l'}$ の和なので実数で、$k$ ごとに1つ決まります。これを $a_k$ と書きます。

$$
w(t)=\sum_{k=0}^qa_kt^k,\qquad a_k=\sum_{(j,l,l')\in\Gamma_k}h_{j,l,l'}\tag{XV-23}
$$

(XV-23) は、$w$ が $t^0,\dots,t^q$ のスカラー倍の和で、その係数 $a_k$ が実数であることを、式で表しています（Part XV §2 で、1次以下の多項式を $a+bt$（$a,b\in\mathbb R$）と書いたのと同じ形です）。多項式の次数が $q$ 以下とは、$t^0,\dots,t^q$ のスカラー倍の和で書けることなので（係数をすべて $0$ とした多項式 $0$ も、この形に書けます）、$w$ は $q$ 次以下の多項式です。近似定理の証明で文で述べたことが、式で確かめられました。

完全性の証明の初めでは、$w$ の次数が $D$ 以下となる $0$ 以上の整数 $D$ をとりましたが、どの整数をとるかは決めていませんでした。$q$ は $2$ 以上の整数なので、$0$ 以上の整数です。$w$ は $q$ 次以下なので、$q$ はこの条件を満たします。そこで、$D$ を $q$ に決めます。

$w$ を $\chi_0,\dots,\chi_D$ で書くために、$\chi_k$ の定義を使います。$\chi_k$ の定義は、次のとおりでした。

$$
\chi_k(t)=t^k\qquad(k=0,1,2,\dots;\ -1\le t\le1)\qquad\text{(XV-3) の再掲}
$$

次の式の1つ目の等号は、(XV-23) の和の上限 $q$ を $D$ と書いたもので、2つ目の等号は、$t^k$ を $\chi_k(t)$ に置き換えたものです。

$$
w(t)=\sum_{k=0}^Da_kt^k=\sum_{k=0}^Da_k\chi_k(t)\qquad(-1\le t\le1)
$$

関数の和とスカラー倍は、各点の値の和と、各点の値に掛けたもので定めたので、右辺は、関数 $\sum_{k=0}^Da_k\chi_k$ の $t$ での値です。区間のすべての $t$ で値が等しいので、2つの関数は等しく、$w$ は $\chi_0,\dots,\chi_D$ の、実数を係数にした線形結合です。

$$
w=\sum_{k=0}^Da_k\,\chi_k\qquad(a_k\in\mathbb R)\tag{XV-24}
$$

次に、(XV-24) の各 $\chi_k$ に代入する式を用意します。$k\ge1$ の $\chi_k$ は、(XV-22) で、次のように書きました（その式の左端と右端です）。$y$ は、直交化で $\chi_k$ を入れた回の $y$ で、$k$ ごとに別の関数です。

$$
\chi_k=\sqrt{\langle y,y\rangle}\,e_k+\sum_{i=0}^{k-1}\langle e_i,\chi_k\rangle\,e_i\quad(k\ge1)\qquad\text{(XV-22) の再掲}
$$

右辺の係数を、$c_{k0},\dots,c_{kk}$ と書きます。添字の $k$ は展開する $\chi_k$ を、$i$ は掛かる相手の $e_i$ を表します。$e_i$（$i\le k-1$）の係数は $\langle e_i,\chi_k\rangle$ で、$e_k$ の係数は $\sqrt{\langle y,y\rangle}$ です。$k=0$ では、$\chi_0=\sqrt2\,e_0$ だったので、$e_0$ の係数は $\sqrt2$ です。

$$
c_{ki}=\langle e_i,\chi_k\rangle\quad(0\le i\le k-1),\qquad c_{kk}=\sqrt{\langle y,y\rangle}\quad(k\ge1\text{。$y$ は $\chi_k$ の回の $y$}),\qquad c_{00}=\sqrt2
$$

どの係数も実数です。$\langle e_i,\chi_k\rangle$ は、実数値の関数の積を積分した値です。$\sqrt{\langle y,y\rangle}$ は、(XV-21) の前で $\langle y,y\rangle>0$ を示したので、正の数の正の平方根で、$c_{00}=\sqrt2$ も正の数の正の平方根です。この係数で、$k\ge1$ の式の右辺の項を、$e_0,\dots,e_k$ の順に並べ替えて書き、$k=0$ の式もあわせると、各 $\chi_k$ は次のとおりです。

$$
\chi_k=\sum_{i=0}^kc_{ki}\,e_i\qquad(k=0,1,2,\dots)\tag{XV-25}
$$

最後に、(XV-24) の各 $\chi_k$ に、(XV-25) を代入します。(XV-25) の和は $i=k$ までなので、先に、和の範囲を $i=0,\dots,D$ にそろえます。$i=k+1,\dots,D$ の $c_{ki}$ を $0$ とおきます。係数が $0$ の項を足しても和は変わらないので、$k=0,\dots,D$ の $\chi_k$ は、次の形にも書けます（$k=D$ では、足す項はありません）。

$$
c_{ki}=0\quad(k<i\le D),\qquad\chi_k=\sum_{i=0}^Dc_{ki}\,e_i\qquad(k=0,\dots,D)
$$

この $\chi_k$ の式を、(XV-24) に代入します。

$$
w=\sum_{k=0}^Da_k\sum_{i=0}^Dc_{ki}\,e_i
$$

$a_k$ を内側の和の各項に掛けて、二重和にします（1つ目の等号）。有限個の項の和なので、足す順序を入れ替えて、$i$ の和を外側にします（2つ目の等号）。$e_i$ は $k$ によらないので、内側の $k$ の和の外に出します（3つ目の等号）。

$$
w=\sum_{k=0}^D\sum_{i=0}^Da_kc_{ki}\,e_i=\sum_{i=0}^D\sum_{k=0}^Da_kc_{ki}\,e_i=\sum_{i=0}^D\Big(\sum_{k=0}^Da_kc_{ki}\Big)e_i
$$

括弧の中の $\sum_{k=0}^Da_kc_{ki}$ は、実数の積の和なので実数で、$i$ ごとに1つ決まります。これを $w_i$ と書きます。

$$
w_i=\sum_{k=0}^Da_kc_{ki}\qquad(i=0,\dots,D)
$$

この記号で書くと、$w$ は、$e_0,\dots,e_D$ の、実数を係数にした線形結合です。

$$
w=\sum_{i=0}^Dw_i\,e_i\qquad(w_i\in\mathbb R)
$$

$i>D$ の $w_i$ は、$0$ とおきます。$c_{ki}$ を $0$ とおいたときと同じく、係数が $0$ の項を足しても和は変わりません。そのため、$N\ge D$ なら、$w$ は $e_0,\dots,e_N$ の線形結合の形にも書けます（$N=D$ では、足す項はありません）。

$$
w_i=0\quad(i>D),\qquad w=\sum_{i=0}^Nw_i\,e_i\qquad(N\ge D)
$$

$N\ge D$ のとき、$w$ が $e_0,\dots,e_N$ の線形結合で書けました。ただし、完全性で $f$ に近づくことを示すのは、$w$ ではなく、$s_N$ です。

$s_N$ は、(XV-4) で、無限個の項の和を考える準備として作った和で、項を $e_0,\dots,e_N$ までに限り、各 $e_k$ への $f$ の成分（係数は内積 $\langle e_k,f\rangle$）を足したものでした。

$$
s_N=\sum_{k=0}^N\langle e_k,f\rangle\,e_k\qquad\text{(XV-4) の再掲}
$$

完全性は、$N$ を大きくすると、この $s_N$ が $f$ に近づく（離れ具合が $0$ に近づく）ことでした。一方、$w$ が $f$ に近いことは、近似定理から分かっています。そこで、$s_N$ と $w$ を比べます。残るのは、$f$ と $s_N$ の離れ具合が、$f$ と $w$ の離れ具合以下であること、つまり、方針の式の左側の不等号 $\langle f-s_N,f-s_N\rangle\le\langle f-w,f-w\rangle$ を示すことです。

(XV-4)〜(XV-6) で、$s_N$ を、その係数 $\langle e_k,f\rangle$ を別の実数に替えた和と比べた結果を使います。(XV-5) では、比べる相手として、$e_0,\dots,e_N$ の線形結合で書ける関数を、$g$ と書きました。

$$
g=\sum_{k=0}^Nd_k\,e_k\quad(d_k\in\mathbb R)\qquad\text{(XV-5) の再掲}
$$

そして、係数 $d_0,\dots,d_N$ がどの実数でも、次の不等式が成り立つこと（$s_N$ が $f$ に最も近いこと）を示しました。

$$
\langle f-g,f-g\rangle\ge\langle f-s_N,f-s_N\rangle\qquad\text{(XV-6) の再掲}
$$

$N\ge D$ のとき、$w$ の式の和の添字を $k$ と書き替えます（添字の文字を替えても、和は変わりません）。

$$
w=\sum_{k=0}^Nw_k\,e_k\qquad(N\ge D)
$$

これは、$g$ の係数 $d_k$ を $w_k$ にしたものです。そこで、不等式の $d_k$ を $w_k$ にとると、$g=w$ なので、次の不等式が成り立ちます。

$$
\langle f-w,f-w\rangle\ge\langle f-s_N,f-s_N\rangle\qquad(N\ge D)
$$

両辺を入れ替えて書くと、次のとおりです。

$$
\langle f-s_N,f-s_N\rangle\le\langle f-w,f-w\rangle\qquad(N\ge D)
$$

一方、近さの測り方の違いを埋めたところで、次の不等式を示しました。

$$
\langle f-w,f-w\rangle\le2\varepsilon^2
$$

2つの不等号をつなぐと、$N\ge D$ のすべての $N$ で次のとおりです。

$$
\langle f-s_N,f-s_N\rangle\le\langle f-w,f-w\rangle\le2\varepsilon^2\qquad(N\ge D)
$$

完全性の主張のあとに述べた方針では、$\varepsilon>0$ を与えて、$f$ との差がどの点でも $\varepsilon$ 以下の多項式 $w$ をとり、$N\ge D$ のすべての $N$ で、$f$ と $s_N$ の離れ具合が $f$ と $w$ の離れ具合以下で、$f$ と $w$ の離れ具合が $2\varepsilon^2$ 以下であることを示す、としました。いま得た式は、そのことを1つの式に書いたもの（方針の式）なので、方針で示すとしたことは、ここまでで示せました。

最後に、これから完全性が言えることを確かめます。示す完全性の式は、次のとおりでした。

$$
\lim_{N\to\infty}\langle f-s_N,f-s_N\rangle=0\qquad\text{(XV-20) の再掲}
$$

この式の左辺の離れ具合について、Part XV §3 で述べた2つのことを使います。1つ目は、離れ具合が $0$ 以上であることです。離れ具合 $\langle f-s_N,f-s_N\rangle$ は、差 $f-s_N$ の自分自身との内積で、$f$ も $s_N$ も連続関数なので、差も連続関数です。差が零でなければ、内積の3つ目の性質（零でない連続関数の、自分自身との内積は正）から、離れ具合は正です。差が零なら、離れ具合は $0$ です。

$$
\langle f-s_N,f-s_N\rangle\ge0
$$

2つ目は、(XV-7c) のように、$N$ を1つ増やしても、離れ具合が増えないことです。(XV-7) では、$f$ と $s_N$ の離れ具合を、次のように係数で書きました。

$$
\langle f-s_N,f-s_N\rangle=\langle f,f\rangle-\sum_{k=0}^N\langle e_k,f\rangle^2\qquad\text{(XV-7) の両端}
$$

$N$ を $N+1$ に替えると、右辺の和に $\langle e_{N+1},f\rangle^2$ の項が1つ加わり、残りの $\langle f,f\rangle-\sum_{k=0}^N\langle e_k,f\rangle^2$ は $N$ のときの離れ具合なので、次の式の等号が成り立ちます。不等号は、引く $\langle e_{N+1},f\rangle^2$ が $0$ 以上であることからです。

$$
\langle f-s_{N+1},f-s_{N+1}\rangle=\langle f-s_N,f-s_N\rangle-\langle e_{N+1},f\rangle^2\le\langle f-s_N,f-s_N\rangle
$$

この2つを使って、完全性の式を、正の数を使った条件に言い換えます。ここでは、文字 $\varepsilon$ を、証明の初めに与えた正の数（近似定理の不等式 $|f(t)-w(t)|\le\varepsilon$ の $\varepsilon$）に使っているので、離れ具合と比べる正の数を $\varepsilon_0$ と書きます。

ある $N_0$ で、離れ具合が $\varepsilon_0$ より小さくなったとします。$N_0$ より大きい整数 $M$ について、$N$ を1つ増やしても離れ具合が増えないことを表す不等式 $\langle f-s_{N+1},f-s_{N+1}\rangle\le\langle f-s_N,f-s_N\rangle$ の $N$ に、$M-1,M-2,\dots,N_0$ を順に入れると、次のとおりです。

$$
\langle f-s_M,f-s_M\rangle\le\langle f-s_{M-1},f-s_{M-1}\rangle\le\cdots\le\langle f-s_{N_0},f-s_{N_0}\rangle<\varepsilon_0
$$

1つ目と合わせると、$N_0$ より大きいどの $M$ でも、離れ具合は $0$ 以上 $\varepsilon_0$ 未満にとどまります。離れ具合が $0$ に近づくなら、どんな $\varepsilon_0$ に対しても、ある $N$ で $\varepsilon_0$ より小さくなります。逆に、どんな $\varepsilon_0$ に対しても、ある $N$ で $\varepsilon_0$ より小さくなるなら、いま見たとおり、その先はずっと $0$ 以上 $\varepsilon_0$ 未満なので、離れ具合は $0$ に近づきます。

そのため、完全性の式は、次のことと同じです（(XV-7b) で完全性を定めたときも、こう言い換えました）。どの $f$ についても、どんな正の数 $\varepsilon_0$ に対しても、（$f$ と $\varepsilon_0$ ごとに選んでよい）ある $N$ で、次の不等式が成り立つことです。

$$
\langle f-s_N,f-s_N\rangle<\varepsilon_0
$$

ここまでの議論は、どの $\varepsilon>0$ でも成り立ちます。そこで、$f$ と $\varepsilon_0>0$ を与えたら、方針の式の右端の $2\varepsilon^2$ が $\varepsilon_0$ の半分になるように、$\varepsilon$ を次のようにとります。正の数の正の平方根なので、$\varepsilon>0$ です。

$$
\varepsilon=\sqrt{\frac{\varepsilon_0}4}
$$

両辺を2乗すると、次の式の1つ目になります。それを2倍すると、2つ目になります。

$$
\varepsilon^2=\frac{\varepsilon_0}4,\qquad2\varepsilon^2=\frac{\varepsilon_0}2
$$

この $\varepsilon$ に対して、完全性の証明の初めのとおりに、$w$ と $D$ をとります。次の式の1つ目の不等号は、方針の式の左端と右端です。等号は、$2\varepsilon^2=\frac{\varepsilon_0}2$ です。最後の不等号は、$\varepsilon_0>0$ なので $\frac{\varepsilon_0}2<\varepsilon_0$ であることです。

$$
\langle f-s_N,f-s_N\rangle\le2\varepsilon^2=\frac{\varepsilon_0}2<\varepsilon_0\qquad(N\ge D)
$$

$N$ を $D$ にとると、離れ具合は $\varepsilon_0$ より小さくなります。$f$ と $\varepsilon_0$ は、どれを与えてもよかったので、言い換えた条件が成り立ちます。したがって、完全性の式が成り立ち、組 $e_0,e_1,e_2,\dots$ は完全です。

**係数が捉えた分と残りの分**　(XV-7) で、係数の二乗和を左辺に移します。有限個の方向が捉えた分と、残りの分とに分かれます。

$$
\langle f,f\rangle
=\sum_{k=0}^N\langle e_k,f\rangle^2+\langle f-s_N,f-s_N\rangle .\tag{XV-25a}
$$

いま示した (XV-20) によって最後の項は零に近づきます。ここで [Part XVI §14 の初め](#p16-14) に進むと、実数値の連続関数について、パーセバルの等式と偶関数だけを使った反例まで読めます。その二つにはこの節までの計算で足ります。

次の [§6](#p15-6) では問いを変えます。近づく相手が初めから与えられていないとき、連続関数どうしの差が小さくなることから、連続な極限の存在まで言えるでしょうか。

<a id="p15-6"></a>

## 6. 連続関数の空間から抜け出すコーシー列

**不連続な関数に近づく列と、$L^2$**：完全性の証明では、$C([-1,1];\mathbb R)$ のどの関数 $f$ についても、$f$ と $s_N$ の離れ具合 $\langle f-s_N,f-s_N\rangle$ が $0$ に近づくことを示しました。このとき、近づく先の $f$ は連続関数です。

一方、積分の内積から決まる長さ $\sqrt{\langle f,f\rangle}$ で測ると、連続関数の列が、不連続な関数に近づくことがあります。この項目では、その例を示して、近づく先も含むように空間を広げ、最後に、直交化と展開で要る条件を分けます。

たとえば、正の整数 $j$ に対して、$[-1,1]$ の関数 $f_j$ を、次のように定めます。

$$
f_j(t)=\begin{cases}-1&(-1\le t\le-\frac1j)\\ jt&(-\frac1j<t<\frac1j)\\ 1&(\frac1j\le t\le1)\end{cases}\tag{XV-26}
$$

2行目の $jt$ は、$t=-\frac1j$ で $-1$、$t=\frac1j$ で $1$ になり、1行目と3行目の値につながります。定数と1次式は連続なので、$f_j$ は連続です。$j$ を大きくするほど、値が $-1$ から $1$ へ移る区間 $-\frac1j<t<\frac1j$ は狭くなり、その外では、$f_j$ の値は、$t<0$ の側で $-1$、$t>0$ の側で $1$ です。

そこで、比べる相手として、$t$ の符号だけを取り出す次の関数を考えます。これを**符号関数**と呼び、$\operatorname{sgn}$ と書きます（sgn は、英語の sign（符号）にあたるラテン語 signum の略です）。

$$
\operatorname{sgn}(t)=\begin{cases}-1&(-1\le t<0)\\ 0&(t=0)\\ 1&(0<t\le1)\end{cases}\tag{XV-27}
$$

$t$ が負の側から $0$ に近づくと値は $-1$ のまま、正の側から近づくと $1$ のままで、$t=0$ で値が跳ぶので、$\operatorname{sgn}$ は不連続です。

$\operatorname{sgn}$ は $C([-1,1];\mathbb R)$ に入らないので、内積の記号は使わずに、$f_j$ と $\operatorname{sgn}$ の差の2乗の積分を、直接計算します。

まず、$t$ を $-t$ に替えたときを調べます。$f_j$ の定義では、1行目と3行目の場合が入れ替わり、2行目の $jt$ は $-jt$ になります。$\operatorname{sgn}$ でも、1行目と3行目が入れ替わり、$t=0$ では $0$ のままです。どちらも、値の符号だけが変わります。

$$
f_j(-t)=-f_j(t),\qquad\operatorname{sgn}(-t)=-\operatorname{sgn}(t)\qquad(-1\le t\le1)
$$

$-t$ での差の2乗に、この2つの式を入れ（1つ目の等号）、括弧の中から $-1$ をくくり出し（2つ目の等号）、積の2乗を2乗の積にして（3つ目の等号）、$(-1)^2=1$ を使うと（4つ目の等号）、$t$ での差の2乗と同じ値になります。

$$
\big(f_j(-t)-\operatorname{sgn}(-t)\big)^2=\big(-f_j(t)+\operatorname{sgn}(t)\big)^2=\Big(-\big(f_j(t)-\operatorname{sgn}(t)\big)\Big)^2=(-1)^2\big(f_j(t)-\operatorname{sgn}(t)\big)^2=\big(f_j(t)-\operatorname{sgn}(t)\big)^2
$$

そのため、差の2乗のグラフは縦軸について対称で、$[-1,0]$ での積分は $[0,1]$ での積分と等しくなります。全体の積分は、$[-1,0]$ と $[0,1]$ での積分の和なので、$[0,1]$ での積分の2倍です。

$$
\int_{-1}^1\big(f_j(t)-\operatorname{sgn}(t)\big)^2\,dt=2\int_0^1\big(f_j(t)-\operatorname{sgn}(t)\big)^2\,dt
$$

次に、$[0,1]$ での差を、$f_j$ と $\operatorname{sgn}$ の定義から求めます。$t=0$ では $0-0$、$0<t<\frac1j$ では $jt-1$、$\frac1j\le t\le1$ では $1-1$ です。

$$
f_j(t)-\operatorname{sgn}(t)=\begin{cases}0&(t=0)\\ jt-1&(0<t<\frac1j)\\ 0&(\frac1j\le t\le1)\end{cases}
$$

差が $0$ の $\frac1j\le t\le1$ の部分は、積分に何も足しません。そのため、$[0,1]$ での積分は、$[0,\frac1j]$ での積分に等しくなります。

$$
\int_0^1\big(f_j(t)-\operatorname{sgn}(t)\big)^2\,dt=\int_0^{1/j}\big(f_j(t)-\operatorname{sgn}(t)\big)^2\,dt
$$

$0<t<\frac1j$ では、差の2乗は $(jt-1)^2=(1-jt)^2$ です。$t=\frac1j$ では、差は $0$ で、$(1-jt)^2$ も $0$ です。$t=0$ の1点だけは、差の2乗が $0$ で、$(1-jt)^2$ の値 $1$ と違います。1点だけの違いは積分の値を変えないので、差の2乗を $(1-jt)^2$ に替えて積分できます。

$$
\int_0^{1/j}\big(f_j(t)-\operatorname{sgn}(t)\big)^2\,dt=\int_0^{1/j}(1-jt)^2\,dt
$$

この積分は、2乗を展開し（1つ目の等号）、項ごとに積分して（2つ目の等号）、$t=\frac1j$ と $t=0$ での値の差をとり（3つ目の等号）、まとめると（4つ目の等号）、次のとおりです。

$$
\int_0^{1/j}(1-jt)^2\,dt=\int_0^{1/j}\big(1-2jt+j^2t^2\big)\,dt=\Big[\,t-jt^2+\frac{j^2}3t^3\,\Big]_0^{1/j}=\frac1j-\frac1j+\frac1{3j}=\frac1{3j}
$$

$[0,1]$ での積分は、$[0,\frac1j]$ での積分に等しく、それは $(1-jt)^2$ の積分 $\frac1{3j}$ に等しくなりました。全体の積分は、$[0,1]$ での積分の2倍なので、次のとおりです。

$$
\int_{-1}^1\big(f_j(t)-\operatorname{sgn}(t)\big)^2\,dt=2\cdot\frac1{3j}=\frac2{3j}\tag{XV-28}
$$

$j\to\infty$ で、これは $0$ に近づきます。

$$
\lim_{j\to\infty}\frac2{3j}=0
$$

$f_j$ と $\operatorname{sgn}$ の差の長さは、差の2乗の積分の平方根なので、これも $0$ に近づきます。つまり、積分の内積から決まる長さで測ると、連続関数の列 $f_1,f_2,f_3,\dots$ は、$C([-1,1];\mathbb R)$ の外にある $\operatorname{sgn}$ に近づきます。

![連続関数と符号関数、差の二乗を積分する範囲。原点は黒丸で示す](figures/mp31_squared_error.png)

*左の実線と破線の差を二乗すると、右の緑の曲線になります。どの $j$ でも原点での差は零ですが、そのすぐ両側で差の二乗は $1$ に近づきます。差の出る範囲の幅は $2/j$ です。(XV-28) の積分は $j=2$ で $1/3$、$j=8$ で $1/12$ です。*

この計算だけでは、同じ列が連続関数にも近づく可能性をまだ除いていません。ここで確かめます。実数 $a,b$ に対して $(a+b)^2\ge0$ から $(a-b)^2\le2a^2+2b^2$ です。$a=f_j(t)-\operatorname{sgn}(t)$、$b=f_k(t)-\operatorname{sgn}(t)$ とし、積分して (XV-28) を使うと、

$$
\int_{-1}^1(f_j-f_k)^2\,dt\le\frac4{3j}+\frac4{3k}.\tag{XV-29}
$$

$j,k$ をともに大きくすると右辺はいくらでも小さくなります。もし連続関数 $h$ にこのノルムで収束するなら、$a=h(t)-f_j(t)$、$b=\operatorname{sgn}(t)-f_j(t)$ として同じ不等式から

$$
0\le\int_{-1}^1(h-\operatorname{sgn})^2\,dt
\le2\int_{-1}^1(h-f_j)^2\,dt+\frac4{3j}
$$

です。左の積分は $j$ によらないので零です。負の側のある点で $h\ne-1$ なら、連続性からその点を含む負の側の小区間で $|h+1|$ が正の定数以上となり、積分が正になって矛盾します。正の側にも同じ議論を $|h-1|$ に使えます。よって左極限は $-1$、右極限は $1$ となり、連続な $h$ は存在しません。ここでの積分は $0$ の左右に分けたリーマン積分です。1点での有界な値の変更の寄与は、その点に触れる高々2小区間の幅の和と変更量の積以下で、分割を細かくすると零に近づきます。

同じ例を、連続関数を項とする無限個の和でも確かめます。次の和を考えます。

$$
f_1+(f_2-f_1)+(f_3-f_2)+\cdots
$$

各項は、連続関数 $f_1$ か、連続関数の差なので、どれも $C([-1,1];\mathbb R)$ に入ります。$j\ge2$ のとき、項を $j$ 個まで足した和を書き並べ（1つ目の等号）、途中の打ち消し合う項を消すと（2つ目の等号）、次のとおりです。

$$
f_1+\sum_{i=1}^{j-1}\big(f_{i+1}-f_i\big)=f_1+(f_2-f_1)+\cdots+(f_j-f_{j-1})=f_j\qquad(j\ge2)
$$

$j=1$ では、和は $f_1$ だけで、これも $f_j$ です。$j$ 個までの和が $f_j$ なので、この和も、$f_j$ と同じく、積分の内積から決まる長さで $\operatorname{sgn}$ に近づきます。連続関数を項とする無限個の和の収束先も、$C([-1,1];\mathbb R)$ の外に出ることがあるということです。

そのため、収束先も含むように空間を広げた $L^2([-1,1];\mathbb R)$ を使います。以下、$L^2$ と書きます。

**一点での違いをどう扱うか**　$\operatorname{sgn}(t)^2$ は $t=0$ だけで $0$、それ以外では $1$ です。$1-\operatorname{sgn}(t)^2$ の積分を考えます。区間を分け、各小区間から一点を選び、その点での値と小区間の幅を掛けて足します。

和に寄与するのは、原点を選んだ小区間だけです。原点が区切りに重なっても、そのような小区間は高々二つです。小区間の幅の最大値を $h$ とすれば、和は $0$ 以上 $2h$ 以下です。$h$ を零に近づけると、点の選び方によらず和は零に近づきます。したがって差のリーマン積分は零です。

$$
\int_{-1}^1\operatorname{sgn}(t)^2\,dt=\int_{-1}^{1}1\,dt=2
$$

たとえば原点だけで値を $0$ から $1$ に変えた符号関数と、元の符号関数は、各点の値で区別できます。一方、差の2乗の積分は零です。このままでは、異なる二つの関数の間の距離が零になってしまいます。

そこで $L^2$ では、2乗のルベーグ積分が有限な実数値の可測関数を集め、差の2乗の積分が零になるものを同じ元として扱います。今の例では $\operatorname{sgn}$ もその一員です。ここで使った一点の例を出発点に、Part XVI で積分を定義し、この同一視のもとで長さが定まることを示します。

**関連資料**　[二乗可積分な関数の空間（Part IX §8）](../01_基礎・ベクトル解析/functions_linear_maps_derivatives_integrals.md#p9-8)

$L^2$ の関数の列で、積分の内積から決まる長さで、先へ行くほど互いに近づくもの（どの正の数を与えても、ある所から先のどの2つの関数も、差の長さがその数より小さくなるもの）を考えます。このような列をコーシー列と呼びます。どのコーシー列もその空間の元に収束することを、空間の**完備性**と呼びます。(XV-29) の例から、連続関数の空間は積分のノルムでは完備でありません。$L^2$ に移ると完備になるかを、積分の定義から調べます。

最後に、直交化と展開で、要る条件を分けておきます。直交化の各回では、正規直交な前の組 $u_1,\dots,u_p$（$p\ge1$）があり、入れる連続関数 $x$ から、前の組の成分を引いて、次の $y$ を作りました。

$$
y=x-\sum_{i=1}^p\langle u_i,x\rangle\,u_i\qquad\text{(XV-2) の再掲}
$$

$y\neq0$ なら、$y$ を規格化した関数を組に加えられます。そのため、この前提のもとで、各回に組が1本伸びる条件は、$y\neq0$ になることだけです。$y$ は有限個の項の和なので、作るのに、収束も完全性も要りません。

組の完全性が要るのは、$C([-1,1];\mathbb R)$ のどの関数も、直交化で作った組 $e_0,e_1,e_2,\dots$ の無限個の和に、積分の内積から決まる長さで近づく意味で展開したいときです。さらに、項を有限個まで足した和が、先へ行くほど互いに近づくような無限個の和について、その極限を、不連続な関数になる場合も含めて、いつも空間の要素として扱うには、完備性を持つ空間（$L^2$）が要ります。

| 問う対象 | 判定すること | この例 |
|---|---|---|
| 正規直交系の完全性 | どの元も有限線形結合で任意の精度に近似できるか | 全次数の多項式から作った組は連続関数の空間で完全 |
| 空間の完備性 | 任意のコーシー列が空間内に極限を持つか | 同じ空間で (XV-26) の列は反例 |

この二つの問いは別です。逆向きにも、完備な空間で一部の方向を欠く組を選べます。たとえば $\mathbb C^2$ のコーシー列は各成分が複素数のコーシー列なので成分ごとに収束し、差の絶対値の2乗を2個足せばノルムでも収束します。しかし $|0\rangle$ だけでは $|1\rangle$ に近づけません。

---

<a id="p16"></a>

# Part XVI：ルベーグ積分から量子測定へ

<!-- part-toc:start -->

**この Part の内容**

- [1. 積分を広げる理由](#p16-1)
  - [1-a. 二つの目標](#p16-1a)
  - [1-b. 同じ値をとる点を集める](#p16-1b)
  - [1-c. 集合の長さから積分へ](#p16-1c)
  - [1-d. リーマン積分とルベーグ積分を図で比べる](#p16-1d)
- [2. 上限と下限、可算性](#p16-2)
  - [2-a. 上限と下限](#p16-2a)
  - [2-b. 有理数と可算性](#p16-2b)
  - [2-c. 非負の数の和](#p16-2c)
- [3. 外測度と区間の長さ](#p16-3)
  - [3-a. 開区間で覆って外測度を定める](#p16-3a)
  - [3-b. 区間の外測度は幅に等しいか](#p16-3b)
- [4. 可測集合とルベーグ測度](#p16-4)
- [5. 可測関数](#p16-5)
- [6. 単関数とその積分](#p16-6)
  - [6-a. 値の表から積分を定める](#p16-6a)
  - [6-b. リーマン和が一つの値に近づかない例](#p16-6b)
- [7. 非負関数の積分と単調収束定理](#p16-7)
  - [7-a. 増加する集合の測度](#p16-7a)
  - [7-b. 下から近づける](#p16-7b)
- [8. 単関数近似と積分の線形性](#p16-8)
  - [8-a. 同じ刻みで二つの関数を近似する](#p16-8a)
  - [8-b. 符号のある関数と複素数値の関数](#p16-8b)
- [9. 長さ零の集合と連続関数の積分](#p16-9)
  - [9-a. どの違いを無視できるか](#p16-9a)
  - [9-b. リーマン和との一致](#p16-9b)
- [10. L² の定義と内積](#p16-10)
  - [10-a. 零集合での違いを同一視する](#p16-10a)
  - [10-b. 内積から三角不等式まで](#p16-10b)
- [11. L² の完備性](#p16-11)
  - [11-a. 差のノルムの和を小さくする](#p16-11a)
  - [11-b. 点ごとに候補を作り、ノルムで確かめる](#p16-11b)
  - [11-c. 原点でだけ和が無限大になる例](#p16-11c)
- [12. 連続関数による近似](#p16-12)
  - [12-a. 単関数まで近づける](#p16-12a)
  - [12-b. 可測集合の指示関数を連続関数で近似する](#p16-12b)
  - [12-c. 係数を戻す](#p16-12c)
  - [12-d. 段差をどの程度近似できるか](#p16-12d)
- [13. 各点収束とノルム収束の二つの反例](#p16-13)
- [14. 実数値の連続関数でのパーセバルの等式](#p16-14)
- [15. 複素 L² での直交展開と量子測定](#p16-15)
  - [15-a. 近似を連続関数から移す](#p16-15a)
  - [15-b. 複素共役と残差](#p16-15b)
  - [15-c. 数えられる結果と、位置の区間を分ける](#p16-15c)
  - [15-d. 同じ区間を二通りの装置で測る](#p16-15d)
  - [15-e. 区間を一点に縮めたとき、条件付き状態は収束するか](#p16-15e)
- [16. ルジャンドル多項式との対応](#p16-16)
  - [16-a. 低い次数の多項式に直交する方向を作る](#p16-16a)
  - [16-b. 端点での値とノルムによる二つの規格化](#p16-16b)
  - [16-c. ルジャンドルの微分方程式を確かめる](#p16-16c)
  - [16-d. 直交展開と測定確率のまとめ](#p16-16d)

<!-- part-toc:end -->

<a id="p16-1"></a>

## 1. 積分を広げる理由

<a id="p16-1a"></a>

### 1-a. 二つの目標

[Part XV §6](#p15-6) の (XV-28) で、連続関数 $f_j$ と符号関数の二乗誤差を求めました。

$$
\int_{-1}^1\big(f_j(t)-\operatorname{sgn}(t)\big)^2\,dt
=\frac{2}{3j}\longrightarrow 0\qquad(j\to\infty).
$$

列 $(f_j)$ の各項は連続ですが、近づく先の符号関数は原点で跳びます。この列の極限は、連続関数だけを集めた空間の外にあります。

一方、符号関数を近似したいときには、同じ式が役に立ちます。$j$ を大きくすれば、段差のある符号関数と連続関数 $f_j$ との二乗誤差をいくらでも小さくできます。

この例を手がかりに、[§10](#p16-10) で定める空間 $L^2$ について、次の二つを示します。ここでは Part XV に合わせて $L^2=L^2([-1,1];\mathbb R)$ と書きます。

**目標1　$L^2$ の完備性を示す（[§11](#p16-11)）**

(XV-29) の列では、どんな $\varepsilon>0$ に対しても、ある項から先のどの二項の距離も $\varepsilon$ 未満になります。$L^2$ では、このようなコーシー列はすべて $L^2$ の元にノルムで収束します。

**目標2　連続関数で近似する（[§12](#p16-12)）**

任意の $f\in L^2$ と許容誤差 $\delta>0$ に対して、次を満たす連続関数 $h$ があります。

$$
h\in C([-1,1];\mathbb R),\qquad
\int_{-1}^1\big(f(t)-h(t)\big)^2\,dt<\delta.\tag{XVI-0}
$$

差のノルムは、この積分の平方根です。ノルムで近づくことと各点で近づくことの違いは [§13](#p16-13) で調べます。

目標2を使うと、[§14](#p16-14) で連続関数について示すパーセバルの等式を、[§15](#p16-15) で量子状態に広げられます。そのときは $f,h$ ともに複素数値を許し、差の絶対値の2乗を積分します。

<a id="p16-1b"></a>

### 1-b. 同じ値をとる点を集める

符号関数の例は、これまでの積分で計算できました。積分できる関数の範囲を広げるために、何を一つにまとめて足すかを考え直します。

区間 $[-1,1]$ を $n$ 個の小区間に分け、$k$ 番目の小区間の幅を $\Delta t_k$、その小区間から選ぶ一点（標本点）を $\xi_k$ とします。各標本点での関数の値に小区間の幅を掛けて足したものが、**リーマン和**です。

$$
\sum_{k=1}^n f(\xi_k)\,\Delta t_k\tag{XVI-0r}
$$

幅の最大値を $0$ に近づけたとき、分け方にも点の選び方にもよらずリーマン和 (XVI-0r) が同じ数に近づけば、その数が**リーマン積分**です。<a id="cite16-1"></a><sup>[＊1](#ref16-1)</sup>

**関連資料**　[リーマン和と積分の線形性（Part V §1）](../01_基礎・ベクトル解析/functions_linear_maps_derivatives_integrals.md#p5-1)

**ルベーグ積分**を考える出発点として、値が有限個で、値ごとに集めた点の集合に長さを定められる場合を見ます。(XV-27) の符号関数の2乗なら、二行の表にまとめられます。

| 値 | その値をとる点の集合 | 区間の幅から考えた長さ |
|---|---|---|
| $1$ | $[-1,0)\cup(0,1]$ | $1+1=2$ |
| $0$ | $\{0\}$ | $0$ |

ここでは、区間の長さを幅とし、一点の長さを $0$ と考えます。各行の値に長さを掛けて足します。

$$
1\times2+0\times0=2
$$

原点の値だけを $1$ に変えて、同じ表で計算してみます。下の行は $0\times0$ から $1\times0$ に変わりますが、掛ける長さが $0$ なので和は変わりません。

<a id="p16-1c"></a>

### 1-c. 集合の長さから積分へ

$[-1,1]$ の部分集合 $A$ で $1$、その外で $0$ をとる関数を考えます。先ほどの表が作れれば、$0$ の行の積は必ず $0$ なので、積分は $A$ の長さに等しくなります。では、$A$ が区間でないとき、何を長さとすればよいでしょうか。

| 問い | 考える節 |
|---|---|
| 一点を覆う開区間に最小の幅がないとき、何を使うか | [§2-a 上限と下限](#p16-2a) |
| 無限個の区間をどう並べ、幅をどう足すか | [§2-b 有理数と可算性](#p16-2b)、[§2-c 非負の数の和](#p16-2c) |
| 区間で覆って測った長さは、いつ足し合わせられるか | [§3 外測度と区間の長さ](#p16-3)、[§4 可測集合とルベーグ測度](#p16-4) |
| どんな関数なら、値ごとの表で積分できるか | [§5 可測関数](#p16-5)、[§6 単関数とその積分](#p16-6) |
| $f(t)=t^2$ のように値が無限にあるときはどうするか | [§1-d の図](#p16-1d)、[§7 非負関数の積分と単調収束定理](#p16-7)、[§8 単関数近似と積分の線形性](#p16-8) |

ここで (XV-28) に戻ります。$[0,1/j]$ 上で差の2乗を $(1-jt)^2$ に置き換えると、原点でだけ値が変わります。この違いを無視できる理由は [§9-a](#p16-9a) で、置き換えた後の連続関数にリーマン積分を使える理由は [§9-b](#p16-9b) で確かめます。

<a id="p16-1d"></a>

### 1-d. リーマン積分とルベーグ積分を図で比べる

$[-1,1]$ 上の $f(t)=t^2$ を、[§1-b](#p16-1b) の表と同じように、値ごとに一行ずつ書けるでしょうか。

例えば、値がちょうど $1/4$ になるのは $t=-1/2,\,1/2$ の二点です。ほかの値を選んでも、対応する点は多くて二つです。そのままでは表は有限行に収まらず、どの行にも長さ $0$ の集合しか現れません。そこで、**値に幅を持たせて、一つの範囲を一行にまとめる**ことを考えます。

**図1　リーマン和では、横軸を先に区切る**

$[-1,1]$ を8等分します。各小区間の幅は $2/8=1/4$ です。(XVI-0r) の $\xi_k$ には、各小区間の両端のうち原点に近い方を選びます。原点に近いほど $t^2$ は小さくなるので、各長方形は曲線の下に収まります。原点に接する二つの小区間では高さは $0$ です。

![横軸を8等分した放物線。左と右の長方形はそれぞれ幅1/4、高さ1/4で、面積は各1/16。](figures/mp27_riemann_sum.png)

左の長方形 $A$ では $-1/2$、右の $B$ では $1/2$ を選びました。どちらの高さも $1/4$ です。二つの面積を別々に求めて足します。

$$
\left(-\frac12\right)^2\frac14+\left(\frac12\right)^2\frac14
=\frac1{16}+\frac1{16}=\frac18.
$$

**図2　ルベーグ積分の近似では、値の範囲を先に区切る**

今度は縦軸に注目します。図1の右半分の区切りを2乗して、帯の境目を決めます。

$$
0^2=0,\quad
\left(\frac14\right)^2=\frac1{16},\quad
\left(\frac12\right)^2=\frac14,\quad
\left(\frac34\right)^2=\frac9{16},\quad
1^2=1.
$$

各帯には下端を含め、上端は一番上の帯にだけ含めます。これでどの値も一つの帯に入ります。**同じ帯に入る値を、すべてその帯の下端の値に置き換えます。**

![高さ1/4以上9/16未満の帯に入る曲線を横軸へ下ろすと、長さ1/4の二つの区間になる。帯の下端の値に合計の長さ1/2を掛ける。](figures/mp28_lebesgue_bands.png)

薄い緑の帯に入るのは、曲線上のどの点でしょうか。不等式の各辺は非負です。平方根をとっても大小関係は保たれ、$\sqrt{t^2}=|t|$ なので、

$$
\frac14\le t^2<\frac9{16}
\quad\Longleftrightarrow\quad
\frac12\le |t|<\frac34.
$$

$t<0$ の側では $|t|=-t$ なので、不等式に $-1$ を掛けると向きが逆になります。$t\ge0$ の側では $|t|=t$ です。横軸に下ろした太線は次の二つの区間です。

$$
\left(-\frac34,-\frac12\right]\quad\text{と}\quad
\left[\frac12,\frac34\right).
$$

各区間の長さは $3/4-1/2=1/4$ です。二つの長さを先に足し、帯の下端の値を掛けます。求めているのは、横軸と帯の下端にはさまれた二つの濃い緑の長方形の面積の和です。

$$
\frac14\left(\frac14+\frac14\right)
=\frac14\cdot\frac12=\frac18.
$$

**何を先に分けたか**

図1では $t$ の区間ごとに高さを選び、図2では高さの範囲ごとに $t$ を集めました。<a id="cite16-2"></a><sup>[＊2](#ref16-2)</sup>図1の $A,B$ は、図2では一組です。ほかの帯でも、左右の幅 $1/4$ を足すと長さは $1/2$ です。一番下の帯では、左右が原点でつながって一つの区間になります。

図1では左右が対称なので、右半分の和を2倍します。図2では四つの帯ごとに、下端の値に長さ $1/2$ を掛けます。

$$
\begin{aligned}
\text{図1}\quad
&2\cdot\frac14\left(0+\frac1{16}+\frac14+\frac9{16}\right)
=\frac12\cdot\frac{14}{16}=\frac7{16},\\
\text{図2}\quad
&0\cdot\frac12+\frac1{16}\cdot\frac12
 +\frac14\cdot\frac12+\frac9{16}\cdot\frac12
=\frac7{16}.
\end{aligned}
$$

今回は同じ長方形を使えるように区切ったため、**近似の段階で**和が一致しました。例えば、図1で長方形 $B$ の標本点だけを $1/2$ から $3/4$ に変えると、その面積は $1/16$ から $(3/4)^2\times(1/4)=9/64$ に変わります。図2では帯の分け方を変えていないので、和は $7/16$ のままです。

実際の積分値は [Part XV §2](#p15-2) でも計算したとおりです。

$$
\int_{-1}^1 t^2\,dt=\left[\frac{t^3}{3}\right]_{-1}^1
=\frac13-\left(-\frac13\right)=\frac23.
$$

図2のように高さを有限個に丸める方法で、どこまで元の関数に近づけるでしょうか。[§7-b](#p16-7b) で下からの近似を使って積分を定め、[§8-a](#p16-8a) で刻みを細かくします。連続関数での一致は [§9-b](#p16-9b) で証明します。二つの方法で積分できる関数の範囲が違うことは、[§6-b](#p16-6b) の例で確かめます。

**出典**

上付きの＊印で節末の注へ、注の番号で本文へ移れます。「原注」は旧稿に記録された資料で、本版では原文を再確認できていません。

<a id="ref16-1"></a>[＊1](#cite16-1)　Jiří Lebl, *Basic Analysis I* の[リーマン和に関する演習](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-riemann.tex#L730-L744)。分割の幅と、各小区間での標本点に対する条件を参照。

<a id="ref16-2"></a>[＊2](#cite16-2)　原注　英語版 Wikipedia「[Lebesgue integral](https://en.wikipedia.org/wiki/Lebesgue_integral)」で、定義域を分ける方法と値の範囲を分ける方法を比較しています。図1・図2の分け方と計算は本書の例です。

<!-- 出典（ルベーグ積分の方針）：リーマン和と、リーマン積分の定義（小区間の幅の最大が δ より小さい分け方なら、点の選び方によらず、リーマン和と積分の差が ε より小さい）：英語版 Wikipedia "Riemann integral"。リーマン積分は定義域を区間に分け、ルベーグ積分は値の範囲を分ける、という説明：英語版 Wikipedia "Lebesgue integral"（Folland, Real Analysis, 1999 の引用）。区間では幅に等しく、重なりのない集合の列について足し算になり、ずらしても変わらない長さを、実数のすべての部分集合に割り当てることはできないこと：英語版 Wikipedia "Non-measurable set" の Historical constructions の節（"The Vitali set shows that no countably additive, translation-invariant measure can be defined on every subset of the real line while assigning a length to each interval."）。同じ記事によれば、足し算を有限個の集合に限れば、実数直線と平面ではそのような長さがある（Banach 1923）ので、「列」の条件は外せない。また、ヴィタリの構成は選択公理を使う（英語版 Wikipedia "Vitali set"）。"Lebesgue integral" の Measure theory の節にも、同じ趣旨の文（"it is actually impossible to assign a length to all subsets of R in a way that preserves some natural additivity and translation invariance properties"）がある。L^p 空間はルベーグにちなんで名付けられ、ルベーグ空間とも呼ばれる（Dunford & Schwartz 1958, III.3。Bourbaki によれば最初に導入したのは F. Riesz 1910）、p は関数の絶対値の p 乗を積分することを表す：英語版 Wikipedia "Lp space"。Claude が 2026-12-12 に確かめた。 -->

<a id="p16-2"></a>

## 2. 上限と下限、可算性

<a id="p16-2a"></a>

### 2-a. 上限と下限

[§1-b](#p16-1b) の原点を、開区間で覆ってみます。原点を含む開区間の幅は必ず正です。しかも、どんなに小さな幅 $w>0$ を指定しても、原点を含み、幅が $w$ より小さい開区間を作れます。

$$
\left(-\frac w4,\frac w4\right)\quad\text{の幅は}\quad
\frac w4-\left(-\frac w4\right)=\frac w2<w.
$$

したがって幅に最小値はありません。どの幅も $0$ 以上ですが、$0$ より大きい数を一つでも選ぶと、それを下回る幅があります。この意味で $0$ を幅の**下限**といいます。

[§3-a](#p16-3a) では、集合を開区間で覆い、幅の和をどこまで小さくできるかを下限で表します。[§7-b](#p16-7b) では、関数を下から近似して、積分の値をどこまで大きくできるかを**上限**で表します。

実数の空でない集合について、上に有界なら上限が、下に有界なら下限があることを示します。実数の四則演算と大小の規則に加えて、次の二つを証明せずに使います。

- **区間縮小法の原理**　空でない有界な閉区間が $J_1\supseteq J_2\supseteq\cdots$ と入れ子になっていれば、すべての区間に共通する点があります。
- **アルキメデスの性質**　どの実数 $x$ に対しても、$x<n$ となる整数 $n$ があります。

実数の集合 $S$ を考えます。実数 $M,K$ で $S$ の各要素を上から、または下から押さえられるとき、次のように呼びます。

| すべての $t\in S$ が満たす条件 | 数の呼び方 | そのような数が一つでもあれば |
|---|---|---|
| $t\le M$ | $M$ は $S$ の**上界** | $S$ は**上に有界** |
| $K\le t$ | $K$ は $S$ の**下界** | $S$ は**下に有界** |

[Part XV §4](#p15-4) では、ある実数 $R$ に対して、すべての $t\in S$ が $|t|\le R$ を満たすとき、$S$ は**有界**であると定めました。$|t|\le R$ は $-R\le t\le R$ と同じなので、有界な集合では、$R$ が上界、$-R$ が下界で、上にも下にも有界です。

上界は、あっても1つとは限りません。$M$ が上界なら、$M$ より大きいどの数も上界です。上界のうち最も小さいもの、つまり、次の2つの条件を満たす実数 $s$ を、$S$ の**上限**といいます。<a id="cite16-3"></a><sup>[＊3](#ref16-3)</sup>

- $s$ は $S$ の上界である。
- $S$ のどの上界 $M$ に対しても、$s\le M$ である。

上限は、あれば1つだけです。$s$ と $s'$ がどちらも $S$ の上限だとします。$s$ は上限で、$s'$ は上界なので、2つ目の条件から $s\le s'$ です。$s'$ は上限で、$s$ は上界なので、同じ条件から $s'\le s$ です。したがって $s=s'$ です。$S$ の上限を $\sup S$ と書きます（$\sup$ は、英語の supremum の略です）。上限は、**最小上界**（least upper bound）とも呼ばれます。

本書では、和の添え字がとる最後の値（たとえば $\sum_{k=0}^N$ の $N$）を「上限」と呼んだ所がありました。ここで定める上限は、実数の集合についての言葉で、それとは別のものです。

$S$ の要素であって、$S$ の上界でもある数 $t_*$ を、$S$ の最大の要素といいます。最大の要素があれば、それは $S$ の上限です。$t_*$ は上界で、$S$ のどの上界 $M$ も、$S$ の要素 $t_*$ について $t_*\le M$ を満たすからです。逆に、上限 $s$ が $S$ の要素なら、$s$ は $S$ の要素で上界でもあるので、最大の要素です。したがって、最大の要素がない集合では、上限は、あっても $S$ の要素ではありません。

下限は、不等号の向きを逆にして定めます。次の2つの条件を満たす実数 $r$ を、$S$ の**下限**といいます。

- $r$ は $S$ の下界である。
- $S$ のどの下界 $K$ に対しても、$K\le r$ である。

下限も、あれば1つだけです。$r$ と $r'$ がどちらも $S$ の下限なら、$r$ は下限で $r'$ は下界なので $r'\le r$、$r'$ は下限で $r$ は下界なので $r\le r'$ となり、$r=r'$ です。$S$ の下限を $\inf S$ と書きます（$\inf$ は、英語の infimum の略です）。下限は、**最大下界**（greatest lower bound）とも呼ばれます。$S$ の要素であって $S$ の下界でもある数を、$S$ の最小の要素といいます。最小の要素があれば、それは下界で、$S$ の要素でもあるので、$S$ のどの下界もそれ以下です。したがって、最小の要素は $S$ の下限です。

上限があることの証明では、区間の幅が、$0$ 以上の実数 $L$ を $2^j$ で割った $\frac{L}{2^j}$ の形になり、これが $0$ に近づくことを使います。そのために、アルキメデスの性質（どんな実数をとっても、それより大きい整数がある）から、次のことを導きます。

> $L\ge0$ と $\varepsilon>0$ に対して、$\dfrac{L}{2^j}<\varepsilon$ となる $0$ 以上の整数 $j$ がある。

まず、$0$ 以上のすべての整数 $j$ で、次の不等式が成り立つことを、$j$ についての数学的帰納法で示します。

$$
2^j\ge j+1
$$

$j=0$ では、$2^0=1=0+1$ なので成り立ちます。ある $j$ で $2^j\ge j+1$ が成り立つとすると、両辺を $2$ 倍して、次のとおり、$j+1$ でも成り立ちます（最後の不等号は、$j\ge0$ によります）。

$$
2^{j+1}=2\cdot2^j\ge2(j+1)=(j+2)+j\ge j+2
$$

$L=0$ なら、どの $j$ でも $\frac{L}{2^j}=0<\varepsilon$ です。$L>0$ なら、アルキメデスの性質から、$j>\frac{L}{\varepsilon}$ となる整数 $j$ があります。$\frac{L}{\varepsilon}>0$ なので、$j$ は正です。この $j$ について、$2^j\ge j+1$ から、次が成り立ちます。

$$
2^j\ge j+1>j>\frac{L}{\varepsilon}
$$

$2^j>\frac{L}{\varepsilon}$ の両辺に正の数 $\frac{\varepsilon}{2^j}$ を掛けると $\varepsilon>\frac{L}{2^j}$ となり、主張が成り立ちます。

上限があることを示します。

> 上に有界な空でない実数の集合 $S$ には、上限がある。

証明の方針は、次のとおりです。右端が $S$ の上界で、左端以上の $S$ の要素がある閉区間から始め、区間を半分に分けて、同じ2つの性質を持つ方を残すことをくり返します。区間は入れ子なので、区間縮小法の原理から、すべての区間に入る点があります。その点が上限であることを、幅が半分ずつ小さくなることを使って、背理法で示します。

閉区間 $[a,b]$（$a\le b$）について、次の2つの性質を考えます。

- 性質1：右端 $b$ は、$S$ の上界である。
- 性質2：$a\le t$ となる $S$ の要素 $t$ がある。

$S$ は空でないので、要素を1つとり、$t_0$ とします。$S$ は上に有界なので、上界を1つとり、$M_0$ とします。$M_0$ は上界なので、$t_0\le M_0$ です。閉区間 $J_0=[a_0,b_0]$ を、$a_0=t_0$、$b_0=M_0$ で定めます。右端 $b_0=M_0$ は上界で、$t=t_0$ は $a_0\le t$ を満たすので、$J_0$ は2つの性質を持ちます。

2つの性質を持つ閉区間 $J_j=[a_j,b_j]$（$a_j\le b_j$）から、$J_{j+1}$ を次のように作ります。中点を $d_j=\frac{a_j+b_j}2$ とおきます。$a_j\le b_j$ の両辺に $a_j$ を足して $2$ で割ると $a_j\le d_j$、$b_j$ を足して $2$ で割ると $d_j\le b_j$ です。

- $d_j$ が $S$ の上界なら、$J_{j+1}=[a_j,d_j]$ とします。右端 $d_j$ は上界なので、性質1を持ちます。左端は $J_j$ と同じ $a_j$ なので、$J_j$ の性質2の要素 $t$ が、そのまま $a_j\le t$ を満たし、性質2を持ちます。
- $d_j$ が $S$ の上界でないなら、$J_{j+1}=[d_j,b_j]$ とします。右端は $J_j$ と同じ $b_j$ なので、性質1を持ちます。$d_j$ が上界でないことは、$S$ のすべての要素 $t$ で $t\le d_j$ となるわけではないこと、つまり、$d_j<t$ となる $S$ の要素 $t$ があることです。この $t$ は $d_j\le t$ を満たすので、性質2を持ちます。

どちらの場合も、$J_{j+1}$ は、左端が右端以下の閉区間で、2つの性質を持ちます。$a_j\le d_j\le b_j$ なので、$J_{j+1}$ は $J_j$ に含まれます。$d_j-a_j$ と $b_j-d_j$ は、どちらも $\frac{b_j-a_j}2$ なので、$J_{j+1}$ の幅は $J_j$ の幅の半分です。$J_j$ の幅を $\ell_j=b_j-a_j$ と書くと、$\ell_0=M_0-t_0$ で、$\ell_{j+1}=\frac{\ell_j}2$ です。ある $j$ で $\ell_j=\frac{M_0-t_0}{2^j}$ なら、$\ell_{j+1}=\frac{M_0-t_0}{2^j\cdot2}=\frac{M_0-t_0}{2^{j+1}}$ となるので、$j$ についての数学的帰納法で、$0$ 以上のすべての整数 $j$ について、次が成り立ちます。

$$
\ell_j=\frac{M_0-t_0}{2^j}
$$

こうして、入れ子の閉区間の列 $J_0\supset J_1\supset J_2\supset\cdots$ ができます。一様連続性の証明で区間の書き方を述べたところで、閉区間 $[a,b]$（$a\le b$）は、$a$ を要素に持つので空でなく、$R=\max(|a|,|b|)$ とおくとすべての要素 $t$ で $|t|\le R$ となるので有界であることを、示しました。そのため、どの $J_j$ も、空でなく有界です。区間縮小法の原理（空でない有界な閉区間の入れ子の列 $J_0\supset J_1\supset J_2\supset\cdots$ には、すべての $J_j$ に入る点がある）から、すべての $J_j$ に入る点があります。その点を $s$ とすると、どの $j$ でも $a_j\le s\le b_j$ です。

$s$ が $S$ の上界であることを、背理法で示します。$s<t$ となる $S$ の要素 $t$ があるとします。$L=M_0-t_0\ge0$、$\varepsilon=t-s>0$ として、アルキメデスの性質から導いた主張（$L\ge0$ と $\varepsilon>0$ に対して、$\frac{L}{2^j}<\varepsilon$ となる $0$ 以上の整数 $j$ がある）を使うと、$\ell_j=\frac{L}{2^j}$ なので、$\ell_j<t-s$ となる $j$ があります。この $j$ について、$a_j\le s$ から、次が成り立ちます。

$$
b_j=a_j+\ell_j\le s+\ell_j<s+(t-s)=t
$$

$b_j<t$ なので、$b_j$ は上界ではありません。これは、$J_j$ が性質1を持つことに反します。したがって、$S$ のすべての要素 $t$ で $t\le s$ となり、$s$ は上界です。

$S$ のどの上界 $M$ に対しても $s\le M$ であることを、背理法で示します。$M<s$ となる上界 $M$ があるとします。$L=M_0-t_0$、$\varepsilon=s-M>0$ として、同じ主張を使うと、$\ell_j<s-M$ となる $j$ があります。この $j$ について、$J_j$ の性質2から、$a_j\le t$ となる $S$ の要素 $t$ があります。$s\le b_j$ から、次が成り立ちます。

$$
t\ge a_j=b_j-\ell_j\ge s-\ell_j>s-(s-M)=M
$$

$M<t$ なので、$M$ は上界ではありません。これは、$M$ を上界としたことに反します。したがって、どの上界 $M$ でも $s\le M$ です。

以上の2つから、$s$ は上限の定義の2つの条件を満たし、$S$ の上限です。

実数の作り方によっては、上に有界な空でない集合に上限があることを、実数の連続性を言い表す公理として、証明せずに出発点にします。区間縮小法の原理は、アルキメデスの性質と合わせると、この性質と同じ内容になることが知られています（ここでは証明せず、以下でも使いません）。本書では、その2つの性質から、上限があることを導きました。<a id="cite16-4"></a><sup>[＊4](#ref16-4)</sup>

次に、下限があることを示します。

> 下に有界な空でない実数の集合 $S$ には、下限がある。

$S$ の要素の符号を変えた数を集めた集合を、$-S$ と書きます。

$$
-S=\{\,w\in\mathbb R\mid -w\in S\,\}
$$

$-S$ に上限があることを使い、その上限の符号を変えた数が $S$ の下限であることを示します。

まず、$S$ の下界 $K$ に対して、$-K$ は $-S$ の上界です。$-S$ の要素 $w$ では、$-w\in S$ なので $K\le-w$ で、両辺に $-1$ を掛けると、不等号の向きが変わって $w\le-K$ となるからです。

$S$ は空でないので、要素 $t$ をとると、$-(-t)=t\in S$ なので、$-t$ は $-S$ の要素で、$-S$ は空ではありません。$S$ は下に有界なので、下界 $K$ をとると、$-K$ は $-S$ の上界なので、$-S$ は上に有界です。したがって、$-S$ には上限があります。それを $s=\sup(-S)$ とし、$r=-s$ が $S$ の下限であることを、下限の定義の2つの条件で確かめます。

- 1つ目の条件（$r$ は $S$ の下界）：$S$ の要素 $t$ では、$-(-t)=t\in S$ なので $-t\in-S$ で、$s$ は $-S$ の上界なので、$-t\le s$ です。両辺に $-1$ を掛けると $-s\le t$、つまり $r\le t$ です。
- 2つ目の条件（$S$ のどの下界 $K$ に対しても $K\le r$）：$-K$ は $-S$ の上界で、$s$ は $-S$ の上限なので、$s\le-K$ です。両辺に $-1$ を掛けると $K\le-s$、つまり $K\le r$ です。

したがって、$S$ の下限は $-\sup(-S)$ です。

上限の定義の2つ目の条件は、$S$ のすべての上界についての条件です。上限の近くにある $S$ の要素を取り出すには、正の数 $\varepsilon$ を使った次の形が便利です。数列の収束の証明では、この形を使います。

> 実数の集合 $S$ と実数 $s$ について、$s=\sup S$ であることは、次の2つが成り立つことと同じである。
>
> - $s$ は $S$ の上界である。
> - どんな $\varepsilon>0$ に対しても、$s-\varepsilon<t$ となる $S$ の要素 $t$ がある。

2つ目の条件は、$s$ より少しでも小さい数は上界でないこと、つまり、$S$ の要素が $s$ にいくらでも近い所まで来ることを言っています。

$s=\sup S$ とします。上限の定義から、$s$ は上界です。$\varepsilon>0$ をとると、$s-\varepsilon<s$ で、どの上界も $s$ 以上なので、$s-\varepsilon$ は上界ではありません。上界でないことは、$s-\varepsilon<t$ となる $S$ の要素 $t$ があることなので、2つ目の条件が成り立ちます。

逆に、2つの条件が成り立つとします。1つ目の条件から、$s$ は上界です。$S$ の上界 $M$ をとり、$M<s$ と仮定します。$\varepsilon=s-M>0$ について、2つ目の条件から、$s-\varepsilon<t$、つまり $M<t$ となる $S$ の要素 $t$ があり、$M$ が上界であることに反します。したがって $s\le M$ で、$s$ は上限の定義の2つの条件を満たし、$s=\sup S$ です。

下限も、不等号の向きを変えて、次のように言い直せます。

> 実数の集合 $S$ と実数 $r$ について、$r=\inf S$ であることは、次の2つが成り立つことと同じである。
>
> - $r$ は $S$ の下界である。
> - どんな $\varepsilon>0$ に対しても、$t<r+\varepsilon$ となる $S$ の要素 $t$ がある。

$r=\inf S$ とします。下限の定義から、$r$ は下界です。$\varepsilon>0$ をとると、$r<r+\varepsilon$ で、どの下界も $r$ 以下なので、$r+\varepsilon$ は下界ではありません。下界でないことは、$t<r+\varepsilon$ となる $S$ の要素 $t$ があることなので、2つ目の条件が成り立ちます。

逆に、2つの条件が成り立つとします。1つ目の条件から、$r$ は下界です。$S$ の下界 $K$ をとり、$r<K$ と仮定します。$\varepsilon=K-r>0$ について、2つ目の条件から、$t<r+\varepsilon$、つまり $t<K$ となる $S$ の要素 $t$ があり、$K$ が下界であることに反します。したがって $K\le r$ で、$r=\inf S$ です。

正の整数 $k$ ごとに実数 $a_k$ を1つずつ決めて、$a_1,a_2,a_3,\dots$ と並べたものを、**数列**といい、$a_k$ を数列の**項**といいます。添え字を $0$ から始めて $a_0,a_1,a_2,\dots$ と並べることもあり、その場合は、以下の $N$ と $k$ を $0$ 以上の整数とします。

(XV-7b) で完全性を定めたところでは、$\lim$ を、限りなく大きくしたときに近づく値と述べました。以下では、「近づく」を、次の意味で使います。数列 $a_1,a_2,\dots$ と実数 $\alpha$ について、どんな $\varepsilon>0$ に対しても、ある正の整数 $N$ があり、$k\ge N$ を満たすどの整数 $k$ でも $|a_k-\alpha|<\varepsilon$ となるとき、数列は $\alpha$ に**収束する**といいます。

同じところでは、正規直交な組 $\varphi_0,\varphi_1,\varphi_2,\dots$ と、$C([-1,1];\mathbb R)$ の関数 $f$ から作った和 $p_N$ について、どの $f$ でも離れ具合 $\langle f-p_N,f-p_N\rangle$ が $N\to\infty$ で $0$ に近づくことを、組が完全であることと定めました。そして、これを、どんな正の数 $\varepsilon$ に対しても、ある $N$ で離れ具合が $\varepsilon$ より小さくなること、と言い直しました。

離れ具合は $0$ 以上なので、離れ具合と $0$ の差の絶対値は、離れ具合そのものです。また、そこで示したとおり、$N$ を1つ増やすと、離れ具合は $\langle\varphi_{N+1},f\rangle^2$ を引いた値になり、引く項は $0$ 以上なので、離れ具合は増えません。そのため、一度 $\varepsilon$ より小さくなれば、それより大きい $N$ でも小さいままです。したがって、この言い直しは、離れ具合の列が、ここで定めた意味で $0$ に収束することと同じです。

収束する先は、あれば1つだけです。数列が $\alpha$ と $\beta$ に収束し、$\alpha\neq\beta$ だとします。$\varepsilon=\frac{|\alpha-\beta|}2>0$ とおくと、ある $N_1$ があり、$k\ge N_1$ なら $|a_k-\alpha|<\varepsilon$ です。また、ある $N_2$ があり、$k\ge N_2$ なら $|a_k-\beta|<\varepsilon$ です。$k=\max(N_1,N_2)$ とすると、両方が成り立ちます。

$\alpha-\beta$ は、$a_k$ を引いて足すと、$(\alpha-a_k)+(a_k-\beta)$ と書けます。三角不等式（実数 $x,y$ について $|x+y|\le|x|+|y|$）と、$|\alpha-a_k|=|a_k-\alpha|$ から、次のとおりです。

$$
|\alpha-\beta|\le|\alpha-a_k|+|a_k-\beta|<\varepsilon+\varepsilon=|\alpha-\beta|
$$

$|\alpha-\beta|<|\alpha-\beta|$ は成り立たないので、矛盾です。したがって、収束する先は1つです。それを数列の**極限**と呼び、次のように書きます。

$$
\lim_{k\to\infty}a_k=\alpha
$$

すべての正の整数 $k$ で $a_k\le a_{k+1}$ となる数列を**増加列**といい、すべての正の整数 $k$ で $a_k\ge a_{k+1}$ となる数列を**減少列**といいます（どちらも、隣り合う項が等しいことを許します）。項を集めた集合 $\{a_1,a_2,a_3,\dots\}$ が上に有界なとき、数列は上に有界であるといい、下に有界なとき、数列は下に有界であるといいます。

増加列では、$N\le k$ なら $a_N\le a_k$ です。$a_N\le a_{N+1}\le\cdots\le a_k$ と、隣り合う項の不等式をつなげられるからです。減少列では、$a_N\ge a_{N+1}\ge\cdots\ge a_k$ とつなげて、$N\le k$ なら $a_N\ge a_k$ です。

> 上に有界な増加列は、項を集めた集合の上限に収束する。下に有界な減少列は、項を集めた集合の下限に収束する。

増加列 $a_1,a_2,\dots$ が上に有界だとします。項を集めた集合は、$a_1$ を要素に持つので空でなく、上に有界なので、上限があります。それを $s$ とします。$\varepsilon>0$ をとると、上限の言い直しの2つ目の条件（どんな $\varepsilon>0$ に対しても、$s-\varepsilon<t$ となる要素 $t$ がある）から、$s-\varepsilon<t$ となる要素 $t$ があります。この集合の要素は項なので、$t$ はある項 $a_N$ で、$s-\varepsilon<a_N$ です。$k\ge N$ なら、増加列なので $a_N\le a_k$ で、$s$ は上界なので $a_k\le s$ です。したがって、次が成り立ちます。

$$
s-\varepsilon<a_N\le a_k\le s<s+\varepsilon
$$

$s-\varepsilon<a_k<s+\varepsilon$ は $|a_k-s|<\varepsilon$ と同じなので、数列は $s$ に収束します。

減少列 $a_1,a_2,\dots$ が下に有界だとします。項を集めた集合は、$a_1$ を要素に持つので空でなく、下に有界なので、下限があります。それを $r$ とします。$\varepsilon>0$ をとると、下限の言い直しの2つ目の条件（どんな $\varepsilon>0$ に対しても、$t<r+\varepsilon$ となる要素 $t$ がある）から、$t<r+\varepsilon$ となる要素 $t$ があります。この集合の要素は項なので、$t$ はある項 $a_N$ で、$a_N<r+\varepsilon$ です。$k\ge N$ なら、減少列なので $a_k\le a_N$ で、$r$ は下界なので $r\le a_k$ です。したがって、次が成り立ちます。

$$
r-\varepsilon<r\le a_k\le a_N<r+\varepsilon
$$

$r-\varepsilon<a_k<r+\varepsilon$ は $|a_k-r|<\varepsilon$ と同じなので、数列は $r$ に収束します。

ここまでの定義と証明に、例をはめます。まず、$S=[0,1)=\{\,t\in\mathbb R\mid 0\le t<1\,\}$ とします。$1$ は $S$ の上界です。$S$ には、最大の要素がありません。$S$ のどの要素 $t$ についても、$\frac{t+1}2$ は $S$ の要素で、$t<\frac{t+1}2$ だからです（$0\le t$ から $0<\frac{t+1}2$ です。$t<1$ の両辺に $t$ を足して $2$ で割ると $t<\frac{t+1}2$、$1$ を足して $2$ で割ると $\frac{t+1}2<1$ です）。

上限があることの証明の手順に、$t_0=0$、$M_0=2$ をはめます。$J_0=[0,2]$ で、中点 $d_0=1$ は上界なので、$J_1=[0,1]$ です。中点 $d_1=\frac12$ は、$S$ の要素 $\frac34$ が $\frac12<\frac34$ を満たすので上界でなく、$J_2=[\frac12,1]$ です。中点 $d_2=\frac34$ は、$S$ の要素 $\frac78$ が $\frac34<\frac78$ を満たすので上界でなく、$J_3=[\frac34,1]$ です。

一般に、$j\ge1$ で $J_j=[1-2^{1-j},1]$ となります。$j=1$ では $[1-2^0,1]=[0,1]$ です。$J_j$ がこの形なら、中点は $d_j=1-2^{-j}$ です。$1-2^{-j-1}$ は $0$ 以上 $1$ 未満なので $S$ の要素で、$d_j<1-2^{-j-1}$ を満たすので、$d_j$ は上界でなく、$J_{j+1}=[1-2^{-j},1]$ となります。これは、$j+1$ での形 $[1-2^{1-(j+1)},1]$ です。幅は、$j=0$ も含めて $\ell_j=\frac{2}{2^j}$ で、$\frac{M_0-t_0}{2^j}$ と一致します。

$1$ は、$J_0=[0,2]$ にも、$j\ge1$ の $J_j=[1-2^{1-j},1]$ にも入ります。証明では、すべての $J_j$ に入る点が上限であることを示したので、$\sup S=1$ です。上限 $1$ は $S$ の要素ではなく、$S$ に最大の要素がないことと合っています。

上限の言い直しでも確かめます。1つ目の条件は、$1$ が上界であることです。2つ目の条件では、$\varepsilon>0$ に対して、$0<\varepsilon\le1$ なら $t=1-\frac\varepsilon2$ が、$\varepsilon>1$ なら $t=0$ が、$S$ の要素で $1-\varepsilon<t$ を満たします。

冒頭の例に戻り、原点を含む開区間の幅を集めた集合を $W$ とします。$0$ を含む開区間 $(a,b)$ では $a<0<b$ なので、幅 $b-a$ は正で、$0$ は $W$ の下界です。正の数 $v$ は、どれも、$0$ を含む開区間 $(-\frac v2,\frac v2)$ の幅なので、$W$ は正の数全体です。

下限があることの証明の形でも確かめます。$w\in-W$ は $-w\in W$、つまり $-w>0$ のことで、これは $w<0$ と同じなので、$-W$ は負の数全体です。$0$ は $-W$ の上界で、$\varepsilon>0$ に対して、$-W$ の要素 $-\frac\varepsilon2$ が $0-\varepsilon<-\frac\varepsilon2$ を満たすので、上限の言い直しから $\sup(-W)=0$ です。したがって、$\inf W=-\sup(-W)=0$ です。下限の言い直しでも、$0$ は下界で、$\varepsilon>0$ に対して、$W$ の要素 $\frac\varepsilon2$ が $\frac\varepsilon2<0+\varepsilon$ を満たすので、$\inf W=0$ です。下限 $0$ は $W$ の要素ではないので、$W$ に最小の要素はありません（最小の要素があれば、それが下限になるからです）。

数列の例です。$[0,1)$ の例の $J_j$（$j\ge1$）の左端を並べた数列 $a_k=1-2^{1-k}$（$k=1,2,3,\dots$）、つまり $0,\frac12,\frac34,\frac78,\dots$ を考えます。$a_{k+1}-a_k=2^{1-k}-2^{-k}=2^{-k}>0$ なので増加列で、どの項も $1$ 以下なので、上に有界です。上限の言い直しで、項を集めた集合の上限が $1$ であることを確かめます。$1$ は上界です。$\varepsilon>0$ に対して、$L=1$ としてアルキメデスの性質から導いた主張を使うと、$\frac{1}{2^{j}}<\varepsilon$ となる $0$ 以上の整数 $j$ があり、$k=j+1$ とおくと $a_k=1-2^{-j}>1-\varepsilon$ となります。したがって、上限は $1$ で、数列は $1$ に収束します。

減少列の例は、[§1-a](#p16-1a) で見た (XV-28) の二乗誤差 $\frac2{3j}$（$j=1,2,3,\dots$）です。$\frac2{3(j+1)}<\frac2{3j}$ なので減少列で、どの項も正なので、$0$ は下界です。

下限の言い直しで、項を集めた集合の下限が $0$ であることを確かめます。$\varepsilon>0$ に対して、アルキメデスの性質から $j>\frac{2}{3\varepsilon}$ となる整数 $j$ があります（$\frac{2}{3\varepsilon}>0$ なので、$j$ は正です）。両辺に正の数 $\frac{3\varepsilon}{2}$ を掛けると $\frac{3\varepsilon j}{2}>1$、さらに両辺を正の数 $\frac{3j}{2}$ で割ると $\varepsilon>\frac2{3j}$ で、項 $\frac2{3j}$ は $0+\varepsilon$ より小さくなります。

したがって下限は $0$ です。下に有界な減少列は下限に収束するので、$\lim_{j\to\infty}\frac2{3j}=0$ が確かめられました。

<!-- 出典（上限と下限）：上限・下限の略記 sup・inf と、別名の最小上界（least upper bound）・最大下界（greatest lower bound）：英語版 Wikipedia "Infimum and supremum"（"The supremum (abbreviated sup; pl.: suprema)"、"the infimum (abbreviated inf; pl.: infima)"、"the supremum is also referred to as the least upper bound (or LUB)"、"the term greatest lower bound (abbreviated as GLB) is also commonly used for the infimum"）。上限があることを公理として出発点にする作り方があること：英語版 Wikipedia "Least-upper-bound property"（"It is usually taken as an axiom in synthetic constructions of the real numbers"、"in other approaches, the property must be proved as a theorem"）。区間縮小法の原理は、アルキメデスの性質と合わせると、上限があることと同じ内容になること：英語版 Wikipedia "Completeness of the real numbers"（"nested intervals theorem by itself is weaker than other forms of completeness, although taken together with Archimedean property, it is equivalent to the others."）。アルキメデスの性質：英語版 Wikipedia "Archimedean property"（"Let x be any element of K. Then there exists a natural number n such that n>x."、"the field of real numbers is Archimedean both as an ordered field and as a normed field."）。Claude が 2026-12-12 に確かめた。 -->

<a id="p16-2b"></a>

### 2-b. 有理数と可算性

異なる二つの実数がどれほど近くても、その間に有理数があります。しかも、有理数はすべて一つの列に並べられます。[§5](#p16-5) では、この二つの性質を使って、連続関数の値がある数を超える範囲を、端点が有理数の開区間の列で覆います。

まず [§2-a](#p16-2a) のアルキメデスの性質を使って、指定した範囲に有理数を一つ見つけます。

2つの整数 $p,q$（$q\neq0$）を使って $\frac pq$ と書ける実数を、**有理数**といいます。整数の集合を $\mathbb Z$ と書いたのと同じく、有理数の集合を $\mathbb Q$ と書きます。

> 実数 $a<b$ に対して、$a<r<b$ となる有理数 $r$ がある。<a id="cite16-5"></a><sup>[＊5](#ref16-5)</sup>

方針は、次のとおりです。分母 $q$ を、$\frac1q$ が $b-a$ より小さくなるように選びます。すると、$\frac1q$ ずつ並ぶ数 $\frac pq$（$p$ は整数）の間隔は、区間 $(a,b)$ の幅より小さいので、どれかが $a$ と $b$ の間に入ります。

$b-a>0$ なので、$\frac1{b-a}$ は正の実数です。アルキメデスの性質（どんな実数をとっても、それより大きい整数がある）から、$q>\frac1{b-a}$ となる整数 $q$ があり、$\frac1{b-a}>0$ なので $q$ は正です。$q>\frac1{b-a}$ の両辺に正の数 $b-a$ を掛けると、次の不等式になります。

$$
q(b-a)>1
$$

次に、分子 $p$ を選びます。アルキメデスの性質から、$n_1>qa$ となる整数 $n_1$ と、$n_2>-qa$ となる整数 $n_2$ があります。$n_2>-qa$ の両辺に $-1$ を掛けると $-n_2<qa$ です。$-n_2$ から $n_1$ までの整数は有限個で、そのうち $qa$ より大きいものには $n_1$ が入っています。そこで、$-n_2$ から $n_1$ までの整数のうち、$qa$ より大きいものの中で最も小さいものを、$p$ とします。

$p$ について、$qa<p$ と $p-1\le qa$ が成り立ちます。1つ目は $p$ の選び方そのものです。2つ目を示します。$p>qa>-n_2$ で、$p$ と $-n_2$ は整数なので、$p\ge-n_2+1$、つまり $p-1\ge-n_2$ です。また、$p-1<p\le n_1$ です。したがって、$p-1$ も $-n_2$ から $n_1$ までの整数で、$p$ より小さいので、$p$ の選び方から、$qa$ より大きくはありません。つまり $p-1\le qa$ です。

$p-1\le qa$ の両辺に $1$ を足し、$1<q(b-a)$ を使い、最後に $qa+q(b-a)=qa+qb-qa=qb$ と整理すると、次のとおりです。

$$
qa<p\le qa+1<qa+q(b-a)=qb
$$

$qa<p<qb$ の各辺を正の数 $q$ で割ると $a<\frac pq<b$ となるので、$r=\frac pq$ が求める有理数です。

次に、列に並べることを考えます。集合 $A$ について、正の整数 $k$ ごとに $A$ の要素 $x_k$ を1つずつ決めて、$x_1,x_2,x_3,\dots$ と並べたものを、$A$ の要素の**列**といい、$x_k$ を列の項といいます（数列は、実数の集合の要素の列です）。ここでの「列」は、[§2-a](#p16-2a) で定めた数列と同じく、項を1つずつ並べたものです。行列の列（縦の並び）のことではありません。

空でない集合 $A$ の要素の列で、$A$ のどの要素も、少なくとも1つの項として出てくるものがあるとき、$A$ は**列に並べられる**といいます。同じ要素が2回以上出てきてもかまいません。たとえば、要素が有限個の集合 $\{y_1,\dots,y_s\}$ は、$y_1,\dots,y_s$ のあとに $y_s$ をくり返した列 $y_1,\dots,y_s,y_s,y_s,\dots$ で、列に並べられます。列に並べられる集合は、**可算集合**とも呼ばれます（空でない有限集合も含める呼び方です。有限集合を含めないものを可算集合と呼び、有限集合も含めるときは「高々可算」と呼ぶ本もあります）。

まず、正の整数の組を並べます。

> 正の整数 $k,l$ の組 $(k,l)$ をすべて集めた集合は、どの組もちょうど1回ずつ出てくる列に並べられる。

正の整数の組 $(k,l)$ を、$k+l$ の小さい順に、$k+l$ が等しい組の中では $k$ の小さい順に並べます。

$$
(1,1),\ (1,2),\ (2,1),\ (1,3),\ (2,2),\ (3,1),\ (1,4),\ \dots
$$

この並びが、どの位置にもちょうど1つの組が入り、どの組もちょうど1回ずつ出てくる列であることを、確かめます。

$n\ge2$ の整数 $n$ について、$k+l=n$ となる組は、$k=1,\dots,n-1$ に対する $(k,n-k)$ の $n-1$ 個です。$k+l$ が $n$ より小さい組の個数を $T_n$ と書くと、$k+l=2,\dots,n-1$ の組がそれぞれ $1,\dots,n-2$ 個なので、$T_n$ は $1+2+\cdots+(n-2)$ です。この和と、同じ和を逆の順に並べた $(n-2)+\cdots+2+1$ を、項ごとに足すと、どの位置でも $n-1$ になり、それが $n-2$ 個あるので、和の2倍は $(n-2)(n-1)$ です（$n=2$ では、足す項がなく、$T_2=0$ です）。したがって、次のとおりです。

$$
T_n=1+2+\cdots+(n-2)=\frac{(n-2)(n-1)}2
$$

$k+l=n$ の組は、$k+l$ が $n$ より小さい $T_n$ 個の組のあとに、$k$ の小さい順に並ぶので、組 $(k,l)$ は、$n=k+l$ として、$T_n+k$ 番目に来ます。$1\le k\le n-1$ なので、$k+l=n$ の組が入る位置は、$T_n+1$ から $T_n+n-1$ までです。$T_{n+1}=T_n+(n-1)$ なので、これは $T_n+1$ から $T_{n+1}$ までの位置です。

$T_{n+1}-T_n=n-1\ge1$ なので、$T_2<T_3<T_4<\cdots$ です。また、$T_{n+1}=1+2+\cdots+(n-1)\ge n-1$ です。正の整数 $m$ をとると、$T_{n+1}\ge n-1$ で $n=m+1$ とおいて $T_{m+2}\ge m$ です。そのため、$2$ から $m+1$ までの整数 $n$ のうち、$m\le T_{n+1}$ となるものがあり（$n=m+1$ がそうです）、その中で最も小さいものを $n$ とします。

この $n$ について、$n=2$ なら $T_2=0<m$ で、$n>2$ なら、$n-1$ では $m\le T_n$ とならないので $T_n<m$ です。どちらの場合も $T_n<m\le T_{n+1}$ で、$T_{n+1}=T_n+(n-1)$ なので、$1\le m-T_n\le n-1$ です。そのため、$m$ 番目の位置には、$k+l=n$ の組のうち $k=m-T_n$ の組が入ります。$T_n$ は $n$ とともに大きくなるので、$T_n<m\le T_{n+1}$ となる $n$ は1つだけで、$m$ 番目に入る組も1つだけです。

したがって、この並びは、どの位置にもちょうど1つの組が入る列です。また、組 $(k,l)$ は $T_{k+l}+k$ 番目だけに出てくるので、どの組もちょうど1回ずつ出てきます。以下、この列の $m$ 番目の組を $(k_m,l_m)$ と書きます。$N\ge2$ の整数 $N$ について、$1$ 番目から $T_{N+1}$ 番目までの位置は、$n=2,\dots,N$ の組が入る位置を合わせたものなので、そこに出てくる組は、$k+l\le N$ となる組のちょうど全部です。

この列から、有理数の列を作ります。

> 有理数の集合 $\mathbb Q$ は、列に並べられる。

正の有理数は、正の整数 $p,q$ で $\frac pq$ と書けます。整数 $p,q$（$q\neq0$）で書いた $\frac pq$ が正なら、$p$ と $q$ は同じ符号で、どちらも負なら $\frac pq=\frac{-p}{-q}$ と書き直せるからです。正の整数 $m$ に対して $v_m=\frac{k_m}{l_m}$ とおくと、正の有理数 $\frac pq$（$p,q$ は正の整数）は、組 $(p,q)$ が列のどこかに出てくるので、どれかの $v_m$ に等しくなります。そこで、有理数の列 $r_1,r_2,r_3,\dots$ を、次のように定めます。

$$
r_1=0,\qquad r_{2m}=v_m,\qquad r_{2m+1}=-v_m\qquad(m=1,2,3,\dots)
$$

$1$ 以上のどの整数も、$1$ か、$2m$ か、$2m+1$（$m$ は正の整数）のどれかなので、$r_j$ はすべての正の整数 $j$ で決まります。有理数 $r$ は、$0$ なら $r_1$ です。正なら、ある $v_m$ に等しいので $r_{2m}$ です。負なら、$r=\frac pq$（$p,q$ は整数、$q\neq0$）と書くと、$-r=\frac{-p}q$ は正の有理数なので、ある $v_m$ に等しく、$r=-v_m=r_{2m+1}$ です。したがって、どの有理数も、この列のどこかに出てきます。<a id="cite16-6"></a><sup>[＊6](#ref16-6)</sup>

一方で、実数全体の集合は、列に並べられないことが知られています（カントールによる。ここでは証明せず、以下でも使いません）。<a id="cite16-7"></a><sup>[＊7](#ref16-7)</sup>

<a id="p16-2c"></a>

### 2-c. 非負の数の和

[§3-a](#p16-3a) では、集合を開区間の列で覆い、その幅を足します。いくつかの覆いを一つの列にまとめても、足す順序で結果が変わっては困ります。幅がすべて正であることに着目し、もう少し広く $0$ 以上の数について確かめます。

$0$ 以上の実数を項とする数列 $c_1,c_2,c_3,\dots$ について、最初の $N$ 項の和を、**部分和**と呼びます。

$$
S_N=\sum_{k=1}^Nc_k
$$

$S_{N+1}=S_N+c_{N+1}\ge S_N$ なので、部分和の列 $S_1,S_2,S_3,\dots$ は増加列です。

- 部分和の列が上に有界なら、[§2-a](#p16-2a) で示したとおり、部分和の列は、部分和を集めた集合の上限に収束します。この極限を $\sum_{k=1}^\infty c_k$ と書き、無限個の項の**和**と呼びます。
- 部分和の列が上に有界でないなら、$\sum_{k=1}^\infty c_k=\infty$ と書き、和は $\infty$ であるといいます。

一様連続性の証明で区間の書き方を述べたところのとおり、$\infty$ は実数ではありません。和を比べるときのために、どの実数 $x$ についても $x<\infty$ とし、$\infty\le\infty$ とする、と約束します。この約束のもとで、和は、部分和の列が上に有界かどうかによらず、次の2つの性質を持ちます。

- 性質1：どの $N$ でも、$S_N\le\sum_{k=1}^\infty c_k$ である。
- 性質2：実数 $U$ が、どの $N$ でも $S_N\le U$ を満たすなら、$\sum_{k=1}^\infty c_k\le U$ で、和は実数である。

性質1を示します。部分和の列が上に有界なら、和は部分和を集めた集合の上限なので、その上界で、$S_N$ 以上です。上に有界でないなら、和は $\infty$ で、$S_N$ は実数なので $S_N<\infty$ です。

性質2を示します。$U$ は部分和を集めた集合の上界なので、部分和の列は上に有界です。そのため、和は部分和を集めた集合の上限で、実数です。上限はどの上界以下でもあるので、和は $U$ 以下です。

また、実数か $\infty$ の2つの値 $X,Y$ が、$X\le Y$ と $Y\le X$ をともに満たせば、$X=Y$ です。どちらも実数なら、そのとおりです。一方が $\infty$ で、他方が実数なら、実数は $\infty$ より小さいので、2つの不等号の一方に反します。したがって、一方が $\infty$ なら、他方も $\infty$ です。

和の性質を、もう1つ用意します。

> $k_1',\dots,k_s'$ が互いに異なる正の整数なら、$c_{k_1'}+\cdots+c_{k_s'}\le\sum_{k=1}^\infty c_k$ である。

$k_1',\dots,k_s'$ の最大を $M$ とすると、$k_1',\dots,k_s'$ は $1$ から $M$ までの互いに異なる整数なので、左辺は、$S_M=c_1+\cdots+c_M$ の項のうち $s$ 個を足したものです。残りの項は $0$ 以上なので、左辺は $S_M$ 以下で、性質1から、和以下です。

足す順序を変えても和が変わらないことを示します。正の整数の列 $\sigma(1),\sigma(2),\sigma(3),\dots$ で、どの正の整数もちょうど1回ずつ出てくるものを、**並べ替え**と呼びます。

> $0$ 以上の実数を項とする数列 $c_1,c_2,\dots$ と、並べ替え $\sigma(1),\sigma(2),\dots$ について、次の式が成り立つ（両辺とも $\infty$ のこともある）。
>
> $$
> \sum_{j=1}^\infty c_{\sigma(j)}=\sum_{k=1}^\infty c_k
> $$

並べ替えた数列 $c_{\sigma(1)},c_{\sigma(2)},\dots$ の部分和 $c_{\sigma(1)}+\cdots+c_{\sigma(N)}$ は、$\sigma(1),\dots,\sigma(N)$ が互いに異なるので、用意した性質（互いに異なる添え字の有限個の項の和は、和以下）から、$\sum_{k=1}^\infty c_k$ 以下です。$\sum_{k=1}^\infty c_k$ が実数なら、性質2（$U=\sum_{k=1}^\infty c_k$）から、左辺は右辺以下です。右辺が $\infty$ なら、左辺は右辺以下です（実数も $\infty$ も、$\infty$ 以下です）。

逆向きを示します。並べ替えた数列を $c'_j=c_{\sigma(j)}$ と書きます。正の整数 $k$ ごとに、$\sigma(j)=k$ となる $j$ はちょうど1つなので、それを $j_k$ と書くと、$c_k=c_{\sigma(j_k)}=c'_{j_k}$ です。$j_k=j_{k'}$ なら $k=\sigma(j_k)=\sigma(j_{k'})=k'$ なので、$j_1,j_2,\dots$ は互いに異なります。

そのため、元の数列の部分和 $c_1+\cdots+c_N=c'_{j_1}+\cdots+c'_{j_N}$ は、用意した性質を $0$ 以上の実数を項とする数列 $c'_1,c'_2,\dots$ に使うと、$\sum_{j=1}^\infty c'_j$（左辺）以下です。左辺が実数なら、性質2（$U$ を左辺とする）から、右辺は左辺以下です。左辺が $\infty$ なら、右辺は左辺以下です。2つの向きの不等号から、両辺は等しくなります。

最後に、組 $(k,l)$ ごとの数を足した和を考えます。

> 正の整数の組 $(k,l)$ ごとに $0$ 以上の実数 $c_{k,l}$ があり、どの $k$ でも $\gamma_k=\sum_{l=1}^\infty c_{k,l}$ が実数だとする。組を並べた列 $(k_1,l_1),(k_2,l_2),\dots$ について、次の式が成り立つ（両辺とも $\infty$ のこともある）。
>
> $$
> \sum_{m=1}^\infty c_{k_m,l_m}=\sum_{k=1}^\infty\gamma_k
> $$

左辺を $X$、右辺を $Y$ と書きます。$\gamma_k$ は $0$ 以上の数の和なので $0$ 以上で、$Y$ も、$0$ 以上の実数を項とする数列の和です。

$X\le Y$ を示します。$Y$ が $\infty$ なら、そのとおりです。$Y$ が実数だとします。正の整数 $M$ をとり、$k_1,\dots,k_M$ の最大を $K$、$l_1,\dots,l_M$ の最大を $L$ とします。組 $(k_1,l_1),\dots,(k_M,l_M)$ は互いに異なり、どれも $k\le K$、$l\le L$ を満たすので、$X$ の部分和は、$k\le K$、$l\le L$ の $KL$ 個の組についての和の項のうち $M$ 個を足したものです。残りの項は $0$ 以上なので、$X$ の部分和は、その $KL$ 個の項の和以下です。

次に、$k$ ごとに、$\sum_{l=1}^Lc_{k,l}$ は $\gamma_k$ の部分和なので、性質1から $\gamma_k$ 以下です。これを $k=1,\dots,K$ について足すと、$KL$ 個の項の和は $\sum_{k=1}^K\gamma_k$ 以下です。さらに、$\sum_{k=1}^K\gamma_k$ は $Y$ の部分和なので、性質1から $Y$ 以下です。3つの不等号をつなぐと、次のとおりです。

$$
\sum_{m=1}^Mc_{k_m,l_m}\le\sum_{k=1}^K\sum_{l=1}^Lc_{k,l}\le\sum_{k=1}^K\gamma_k\le Y
$$

どの $M$ でも $X$ の部分和は $Y$ 以下なので、性質2（$U=Y$）から $X\le Y$ です。

$Y\le X$ を示します。$X$ が $\infty$ なら、そのとおりです。$X$ が実数だとします。正の整数 $K$ と、$\varepsilon>0$ をとります。$k=1,\dots,K$ のそれぞれについて、$\gamma_k$ は実数なので、部分和の列は上に有界で、$\gamma_k$ は、部分和 $\sum_{l=1}^{L'}c_{k,l}$（$L'=1,2,3,\dots$）を集めた集合の上限です。そこで、上限の言い直し（どんな $\varepsilon>0$ に対しても、上限から $\varepsilon$ を引いた数より大きい要素がある）を $\frac\varepsilon K$ に使うと、次を満たす正の整数 $L_k$ があります。

$$
\sum_{l=1}^{L_k}c_{k,l}>\gamma_k-\frac\varepsilon K
$$

$L=\max(L_1,\dots,L_K)$ とおきます。部分和の列は増加列なので、$\sum_{l=1}^{L}c_{k,l}\ge\sum_{l=1}^{L_k}c_{k,l}>\gamma_k-\frac\varepsilon K$ です。これを $k=1,\dots,K$ について足すと、$\frac\varepsilon K$ が $K$ 個で $\varepsilon$ になるので、次の不等式になります。

$$
\sum_{k=1}^K\gamma_k-\varepsilon<\sum_{k=1}^K\sum_{l=1}^Lc_{k,l}
$$

$k\le K$、$l\le L$ の組は、$k+l\le K+L$ を満たすので、組の列の $1$ 番目から $T_{K+L+1}$ 番目までに、どれもちょうど1回ずつ出てきます。そのため、右辺は、$X$ の部分和 $\sum_{m=1}^{T_{K+L+1}}c_{k_m,l_m}$ の項のうちいくつかを足したもので、残りの項は $0$ 以上なので、その部分和以下です。性質1から、その部分和は $X$ 以下です。これらを前の不等式につなぐと、次のとおりです。

$$
\sum_{k=1}^K\gamma_k-\varepsilon<\sum_{k=1}^K\sum_{l=1}^Lc_{k,l}\le\sum_{m=1}^{T_{K+L+1}}c_{k_m,l_m}\le X
$$

左端と右端を比べると $\sum_{k=1}^K\gamma_k-\varepsilon<X$ で、両辺に $\varepsilon$ を足すと、次が成り立ちます。

$$
\sum_{k=1}^K\gamma_k<X+\varepsilon
$$

これは、どの $\varepsilon>0$ でも成り立ちます。もし $\sum_{k=1}^K\gamma_k>X$ なら、$\varepsilon=\sum_{k=1}^K\gamma_k-X$ とおくと、$\sum_{k=1}^K\gamma_k<\sum_{k=1}^K\gamma_k$ となって矛盾するので、$\sum_{k=1}^K\gamma_k\le X$ です。これは $Y$ の部分和がどれも $X$ 以下であることなので、性質2（$U=X$）から $Y\le X$ です。2つの向きの不等号から、$X=Y$ です。

組をちょうど1回ずつ並べる列なら、$k+l$ の小さい順でなくても、左辺は同じ値です。そのような列の $j$ 番目の組が、$k+l$ の小さい順の列の $\sigma(j)$ 番目の組だとします。どちらの列にも、どの組もちょうど1回ずつ出てくるので、どの正の整数も $\sigma(j)$ としてちょうど1回ずつ出てきて、$\sigma(1),\sigma(2),\dots$ は並べ替えです。そのため、足す順序を変えても和が変わらないことから、左辺は変わりません。

[§2-b](#p16-2b) の例から順に確かめます。まず、$a=\frac13$、$b=0.34$ の間の有理数を、証明の手順で探します。$b-a=\frac{34}{100}-\frac13=\frac{102-100}{300}=\frac1{150}$ なので、$\frac1{b-a}=150$ より大きい整数として $q=151$ をとると、$q(b-a)=\frac{151}{150}>1$ です。

$qa=\frac{151}3=50.33\ldots$ です。$n_1>qa$ となる整数として $n_1=51$ を、$n_2>-qa=-50.33\ldots$ となる整数として $n_2=-50$ をとると、$-n_2=50$ から $n_1=51$ までの整数のうち、$qa$ より大きいものは $51$ だけなので、$p=51$ です。

$qb=151\times0.34=51.34$ なので、$qa<p\le qa+1<qb$ は $50.33\ldots<51\le51.33\ldots<51.34$ となり、各辺を $151$ で割ると、$\frac13<\frac{51}{151}<0.34$ です。

組の列では、組 $(2,3)$ は、$n=5$、$T_5=\frac{3\times4}2=6$ なので、$6+2=8$ 番目です。並べると、$(1,1),(1,2),(2,1),(1,3),(2,2),(3,1),(1,4),(2,3)$ で、確かに8番目です。逆に、$m=8$ では、$T_4=3<8$、$T_5=6<8\le T_6=10$ なので $n=5$ で、$k=8-6=2$、$l=5-2=3$ です。

有理数の列は、$v_1=\frac11$、$v_2=\frac12$、$v_3=\frac21$、$v_4=\frac13$、$v_5=\frac22$、$v_6=\frac31$ から、$r_1=0$、$r_2=1$、$r_3=-1$、$r_4=\frac12$、$r_5=-\frac12$、$r_6=2$、$r_7=-2$、$r_8=\frac13$ と始まります。$v_5=\frac22=1$ は $v_1$ と同じ数なので、$r_{10}=1$ は $r_2$ と同じ数です。このように、同じ有理数が何度も出てきます。

和の例として、$c_k=\frac1{2^k}$ をとります。部分和は $S_N=1-\frac1{2^N}$ です。$N=1$ では $S_1=\frac12=1-\frac12$ で、$S_N=1-\frac1{2^N}$ なら $S_{N+1}=1-\frac1{2^N}+\frac1{2^{N+1}}=1-\frac1{2^{N+1}}$ となるからです。

どの部分和も $1$ より小さいので、$1$ は部分和を集めた集合の上界です。$\varepsilon>0$ に対して、[§2-a](#p16-2a) でアルキメデスの性質から導いた主張（$L\ge0$ と $\varepsilon>0$ に対して、$\frac L{2^j}<\varepsilon$ となる $0$ 以上の整数 $j$ がある）を $L=1$ で使うと、$\frac1{2^j}<\varepsilon$ となる $j$ があり、$S_{j+1}=1-\frac1{2^{j+1}}>1-\frac1{2^j}>1-\varepsilon$ です。上限の言い直しから、部分和を集めた集合の上限は $1$ で、$\sum_{k=1}^\infty\frac1{2^k}=1$ です。

隣り合う2項を入れ替える並べ替え $\sigma(2i-1)=2i$、$\sigma(2i)=2i-1$（$i=1,2,\dots$）では、並べ替えた数列は $\frac14,\frac12,\frac1{16},\frac18,\dots$ で、部分和は $\frac14,\frac34,\frac{13}{16},\frac{15}{16},\dots$ で、どれも $1$ 以下です。足す順序を変えても和が変わらないことから、並べ替えた数列の和も $1$ です。

組ごとの和の例として、$c_{k,l}=\frac1{2^{k+l}}$ をとります。$k$ ごとの部分和は、$\frac1{2^k}$ をくくり出して $S_N=1-\frac1{2^N}$ を使い、括弧を開くと、次のとおりです。

$$
\sum_{l=1}^{N}\frac1{2^{k+l}}=\frac1{2^k}\sum_{l=1}^{N}\frac1{2^l}=\frac1{2^k}\Big(1-\frac1{2^N}\Big)=\frac1{2^k}-\frac1{2^{k+N}}
$$

どの部分和も $\frac1{2^k}$ より小さく、$\varepsilon>0$ に対して、同じ主張を $L=\frac1{2^k}$ で使うと、$\frac L{2^j}=\frac1{2^{k+j}}<\varepsilon$ となる $j$ があります。$N=j+1$ の部分和は $\frac1{2^k}-\frac1{2^{k+j+1}}$ で、$\frac1{2^{k+j+1}}<\frac1{2^{k+j}}<\varepsilon$ なので、$\frac1{2^k}-\varepsilon$ より大きくなります。したがって、上限の言い直しから $\gamma_k=\frac1{2^k}$ で、$Y=\sum_{k=1}^\infty\frac1{2^k}=1$ です。

組の列の順に足すと、$k+l=n$ の $n-1$ 個の組の項はどれも $\frac1{2^n}$ なので、$k+l=n$ の組までの部分和は、$n=2,3,4,5,6$ で $\frac14,\frac12,\frac{11}{16},\frac{13}{16},\frac{57}{64}$ です。主張から $X=Y=1$ で、性質1から、これらの部分和はどれも $1$ 以下です。

**出典**

<a id="ref16-3"></a>[＊3](#cite16-3)　Lebl, *Basic Analysis I* の[上界・下界、上限・下限の定義](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-real-nums.tex#L60-L81)。上限は上界のうち最小のもの、下限は下界のうち最大のものです。

<a id="ref16-4"></a>[＊4](#cite16-4)　Lebl の[上限性質](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-real-nums.tex#L121-L126)と[アルキメデスの性質](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-real-nums.tex#L697-L708)。区間縮小法との関係についての原注は英語版 Wikipedia「[Completeness of the real numbers](https://en.wikipedia.org/wiki/Completeness_of_the_real_numbers)」。

<a id="ref16-5"></a>[＊5](#cite16-5)　Lebl の[有理数の稠密性](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-real-nums.tex#L709-L714)。任意の異なる二実数の間に有理数があるという主張です。

<a id="ref16-6"></a>[＊6](#cite16-6)　Lebl の[可算集合の定義](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-vol1-intro.tex#L1106-L1113)と[整数の組を使った有理数の列挙](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-vol1-intro.tex#L1146-L1163)。有限集合も可算に含めます。

<a id="ref16-7"></a>[＊7](#cite16-7)　Lebl の[カントールの定理](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-real-nums.tex#L2069-L2075)。実数全体の一部である区間 $(0,1]$ だけでも列に並べられません。

<!-- 出典（有理数と、列に並べられる集合）：可算集合の定義（有限集合も含める）と、別の呼び方：英語版 Wikipedia "Countable set"（"it is finite or it can be put in one to one correspondence with the set of natural numbers"、"An alternative style uses countable to mean what is here called countably infinite, and at most countable to mean what is here called countable"、空でない集合が可算であることと、自然数からの全射があることが同じ："S is empty or there exists a surjective function from ℕ to S."）。有理数の集合が可算で、実数の集合が可算でないこと：同じ記事（"ℤ (the set of all integers) and ℚ (the set of all rational numbers) are countable."、"The set of real numbers is uncountable"）、英語版 Wikipedia "Cantor's diagonal argument"（"The uncountability of the real numbers was already established by Cantor's first uncountability proof"）。組を斜めの順に数える並べ方（カントールの対関数）：英語版 Wikipedia "Pairing function"（"The graphical shape of Cantor's pairing function, a diagonal progression, is a standard trick in working with infinite sequences and countability."）。有理数が実数の中で稠密であること：英語版 Wikipedia "Rational number"（"the rational numbers form a dense subset of the real numbers"）。Claude が 2026-12-12 に確かめた。 -->

<a id="p16-3"></a>

## 3. 外測度と区間の長さ

<a id="p16-3a"></a>

### 3-a. 開区間で覆って外測度を定める

[§2-a](#p16-2a) では原点を一つの開区間で覆いました。今度は $[-1,1]$ の部分集合 $A$ を開区間の列で覆います。覆いごとに [§2-c](#p16-2c) の方法で幅を足し、その和が有限なものの下限を $A$ の**外測度**とします。

たとえば、点が一つなら、どんな $\varepsilon>0$ に対しても幅が $\varepsilon$ 未満の開区間で覆えます。[§2-b](#p16-2b) のように点を列に並べられるときは、各点にどれだけの幅を割り当てれば、合計を小さくできるでしょうか。

最初の点に半分、次の点にその半分、と幅を配るために、次の和を求めておきます。

> $c\ge0$ に対して、$\sum_{k=1}^\infty\frac c{2^k}=c$ である。

[§2-c](#p16-2c) の例で、$\sum_{k=1}^N\frac1{2^k}=1-\frac1{2^N}$ を示しました。部分和から $c$ をくくり出して、この式を使い、括弧を開くと、次のとおりです。

$$
\sum_{k=1}^N\frac c{2^k}=c\sum_{k=1}^N\frac1{2^k}=c\Big(1-\frac1{2^N}\Big)=c-\frac c{2^N}
$$

$\frac c{2^N}\ge0$ なので、どの部分和も $c$ 以下で、$c$ は部分和を集めた集合の上界です。$\varepsilon>0$ に対して、[§2-a](#p16-2a) でアルキメデスの性質から導いた主張（$L\ge0$ と $\varepsilon>0$ に対して、$\frac L{2^j}<\varepsilon$ となる $0$ 以上の整数 $j$ がある）を $L=c$ で使うと、$\frac c{2^j}<\varepsilon$ となる $j$ があります。$N=j+1$ の部分和は $c-\frac c{2^{j+1}}$ で、$\frac c{2^{j+1}}\le\frac c{2^j}<\varepsilon$ なので、$c-\varepsilon$ より大きくなります。上限の言い直しから、部分和を集めた集合の上限は $c$ で、和は $c$ です。

次に、外測度を定めます。本書で扱う関数は $[-1,1]$ の上で定まるので、ここでは $[-1,1]$ の部分集合だけを考えます。

開区間 $(a,b)$（$a<b$）の幅は $b-a$ で、正の数です。開区間の列 $(a_1,b_1),(a_2,b_2),\dots$（どの $k$ でも $a_k<b_k$）が集合 $A$ を**覆う**とは、$A$ のどの要素も、少なくとも1つの $(a_k,b_k)$ に属することです。これは、[Part XV §4](#p15-4) の有界性の証明で定めた「覆う」を、覆う側が開区間の列の場合に当てはめたものです。覆う列の幅の和 $\sum_{k=1}^\infty(b_k-a_k)$ は、$0$ 以上の数を無限個足した和なので、実数か $\infty$ です。

$[-1,1]$ の部分集合 $A$ について、$A$ を覆う開区間の列のうち、幅の和が実数になるものをすべて考え、その幅の和を集めた集合を $\mathcal W(A)$ と書きます。

$\mathcal W(A)$ は空ではありません。$k=1,2,\dots$ に対する開区間 $\big(-\frac4{2^k},\frac4{2^k}\big)$ の列は、1つ目が $(-2,2)$ で $[-1,1]$ を含むので、$A$ を覆います。幅は $\frac8{2^k}$ なので、幅の和は、前の主張を $c=8$ で使うと $8$ で、$8$ は $\mathcal W(A)$ の要素です。

また、$0$ は $\mathcal W(A)$ の下界です。[§2-c](#p16-2c) の性質1（どの部分和も和以下）から、幅の和は最初の部分和 $b_1-a_1>0$ 以上だからです。したがって、[§2-a](#p16-2a) で示したとおり、下に有界な空でない集合 $\mathcal W(A)$ には下限があります。この下限を、$A$ の**外測度**と呼び、$\lambda^*(A)$ と書きます。<a id="cite16-8"></a><sup>[＊8](#ref16-8)</sup>

$$
\lambda^*(A)=\inf\mathcal W(A)\tag{XVI-0a}
$$

幅の和が $\infty$ の列を $\mathcal W(A)$ から除いたのは、下限を、実数の集合について定めたためです。

下限の定義と言い直しから、外測度について次の2つが分かります。1つ目は、$A$ を覆う開区間の列で幅の和が実数のものについて、$\lambda^*(A)$ はその幅の和以下であることです（下限は下界だからです）。幅の和が $\infty$ の列についても、実数は $\infty$ より小さいので、$\lambda^*(A)$ は幅の和以下です。2つ目は、どんな $\varepsilon>0$ に対しても、幅の和が $\lambda^*(A)+\varepsilon$ より小さい、$A$ を覆う開区間の列があることです（下限の言い直しの2つ目の条件で、そこでの要素は $\mathcal W(A)$ の要素、つまり、ある覆う列の幅の和です）。

また、$0$ は $\mathcal W(A)$ の下界で、下限はどの下界以上でもあるので、$0\le\lambda^*(A)$ です。$8$ は $\mathcal W(A)$ の要素なので、$\lambda^*(A)\le8$ です。したがって、外測度はいつも実数です。

外測度の性質を三つ確かめます。一つ目は**単調性**です。

> $A\subseteq B\subseteq[-1,1]$ なら、$\lambda^*(A)\le\lambda^*(B)$ である。

$B$ を覆う開区間の列は、$A$ も覆います。$A$ の要素は $B$ の要素で、$B$ の要素はどれも、列のどれかの開区間に属するからです。そのため、$\mathcal W(B)$ の要素はどれも $\mathcal W(A)$ の要素です。$\lambda^*(A)$ は $\mathcal W(A)$ の下界なので、$\mathcal W(B)$ のどの要素以下でもあり、$\mathcal W(B)$ の下界です。$\lambda^*(B)$ は $\mathcal W(B)$ の下限で、下限はどの下界以上でもあるので、$\lambda^*(A)\le\lambda^*(B)$ です。

二つ目は、冒頭で考えた、点を列に並べられる場合です。

> $A\subseteq[-1,1]$ が空集合か、列に並べられる集合なら、$\lambda^*(A)=0$ である。

$\varepsilon>0$ をとります。$A$ が列に並べられるときは、$A$ のどの要素も少なくとも1つの項として出てくる、$A$ の要素の列 $x_1,x_2,\dots$ をとります。$A$ が空集合のときは、$k=1,2,\dots$ のすべてで $x_k=0$ とします。$k=1,2,\dots$ に対して、$x_k$ を真ん中の点とする、次の開区間を考えます。

$$
\Big(x_k-\frac\varepsilon{2^{k+1}},\ x_k+\frac\varepsilon{2^{k+1}}\Big)
$$

幅は $\frac{2\varepsilon}{2^{k+1}}=\frac\varepsilon{2^k}$ です。$A$ の要素はどれも、ある $x_k$ に等しく、$x_k$ はこの開区間に属するので、この列は $A$ を覆います（$A$ が空集合なら、確かめる要素がないので、覆うことが成り立ちます）。幅の和は、最初の主張を $c=\varepsilon$ で使うと $\varepsilon$ で、実数なので、$\varepsilon$ は $\mathcal W(A)$ の要素です。したがって $\lambda^*(A)\le\varepsilon$ です。

これは、どの $\varepsilon>0$ でも成り立ちます。もし $\lambda^*(A)>0$ なら、$\varepsilon=\frac{\lambda^*(A)}2$ とおくと $\lambda^*(A)\le\frac{\lambda^*(A)}2$ で、両辺から $\frac{\lambda^*(A)}2$ を引くと $\frac{\lambda^*(A)}2\le0$ となり、$\lambda^*(A)>0$ に反します。$0\le\lambda^*(A)$ と合わせて、$\lambda^*(A)=0$ です。

1点 $x$ だけからなる集合（$x\in[-1,1]$）は、$x,x,x,\dots$ と列に並べられるので、外測度は $0$ です。空でない有限集合も、[§2-b](#p16-2b) で見たとおり列に並べられるので、外測度は $0$ です。

三つ目は、集合を合わせても外測度が各集合の外測度の和を超えないことです。まず集合を合わせる操作を記号で書きます。

集合の列 $A_1,A_2,\dots$ について、少なくとも1つの $A_k$ に属する要素をすべて集めた集合を、$A_1,A_2,\dots$ の**和集合**と呼び、$\bigcup_{k=1}^\infty A_k$ と書きます。2つの集合 $A,B$ についても、少なくとも一方に属する要素をすべて集めた集合を、$A$ と $B$ の和集合と呼び、$A\cup B$ と書きます。

> $A_1,A_2,\dots$ が $[-1,1]$ の部分集合なら、次の式が成り立つ（右辺は $\infty$ のこともある）。
>
> $$
> \lambda^*\Big(\bigcup_{k=1}^\infty A_k\Big)\le\sum_{k=1}^\infty\lambda^*(A_k)
> $$

和集合を $A$ と書きます。$A$ の要素はどれも、ある $A_k$ に属し、$A_k\subseteq[-1,1]$ なので、$A\subseteq[-1,1]$ で、$\lambda^*(A)$ が決まります。$\lambda^*(A_k)$ はどれも $0$ 以上の実数なので、右辺は、$0$ 以上の実数を項とする数列の和です。

右辺が $\infty$ なら、$\lambda^*(A)$ は実数で、実数は $\infty$ より小さいと約束したので、そのとおりです。右辺が実数だとし、$\varepsilon>0$ をとります。

正の整数 $k$ ごとに、外測度について分かったことの2つ目（どの正の数に対しても、幅の和が、外測度にその正の数を足した値より小さい、覆う開区間の列がある）を、$A_k$ と正の数 $\frac\varepsilon{2^k}$ に使うと、$A_k$ を覆う開区間の列で、幅の和が $\lambda^*(A_k)+\frac\varepsilon{2^k}$ より小さいものがあります。

そのような列は、$k$ ごとに1つとは限らず、ここでは選び方の規則を決めません。それでも、$k=1,2,\dots$ のそれぞれについて1つずつ選び、選んだ列をすべて一度に使います。$k$ ごとに、そのような列をすべて集めた集合は、前の段落のとおり空ではありません。このように、空でない集合の列があるとき、各集合から要素を1つずつ一度に選べることを保証するのは、**可算選択公理**と呼ばれる、集合の扱いについての約束（公理）です。可算選択公理は、集合の個数を限らない選択公理を、可算個の集合の場合に限ったものです。選択公理を含まないツェルメロ・フレンケルの集合論からは証明できないことが、コーエンによって示されています。また、解析学の多くの結果が、この公理に頼っています。[§2-a](#p16-2a) の実数についての二つの前提に加え、ここでは集合についての可算選択公理も証明せずに使います。<a id="cite16-9"></a><sup>[＊9](#ref16-9)</sup>

可算選択公理を使って $k$ ごとに選んだ列を、$(a_{k,1},b_{k,1}),(a_{k,2},b_{k,2}),\dots$ とし、幅の和を $\gamma_k$ と書きます。$\gamma_k$ は $\mathcal W(A_k)$ の要素で、実数です。

$$
\gamma_k=\sum_{l=1}^\infty(b_{k,l}-a_{k,l})<\lambda^*(A_k)+\frac\varepsilon{2^k}
$$

これらの開区間を、1つの列にまとめます。[§2-b](#p16-2b) で、正の整数の組 $(k,l)$ を、どの組もちょうど1回ずつ出てくる列 $(k_1,l_1),(k_2,l_2),\dots$ に並べました。$m=1,2,\dots$ に対して、$m$ 番目の開区間を $(a_{k_m,l_m},b_{k_m,l_m})$ とする列を考えます。

この列は $A$ を覆います。$A$ の要素 $t$ をとると、$t$ はある $A_k$ に属し、$A_k$ を覆う列のある開区間 $(a_{k,l},b_{k,l})$ に属します。組 $(k,l)$ は組の列のどこかに出てくるので、それを $m$ 番目とすると、$t$ はまとめた列の $m$ 番目の開区間に属します。

まとめた列の幅の和を求めます。[§2-c](#p16-2c) で示した組ごとの数を足すときの等式を、$c_{k,l}=b_{k,l}-a_{k,l}$（$0$ 以上の実数）に使います。どの $k$ でも $\sum_{l=1}^\infty c_{k,l}=\gamma_k$ は実数なので、主張の仮定が成り立ち、次のとおりです。

$$
\sum_{m=1}^\infty(b_{k_m,l_m}-a_{k_m,l_m})=\sum_{k=1}^\infty\gamma_k
$$

右辺を押さえます。正の整数 $N$ をとり、$\gamma_k<\lambda^*(A_k)+\frac\varepsilon{2^k}$ を $k=1,\dots,N$ について足すと、右辺は $\sum_{k=1}^N\big(\lambda^*(A_k)+\frac\varepsilon{2^k}\big)$ です。有限個の数を足す順序は変えてよいので、この右辺を、$\lambda^*(A_k)$ の和と $\frac\varepsilon{2^k}$ の和に分けると、次のとおりです。

$$
\sum_{k=1}^N\gamma_k<\sum_{k=1}^N\lambda^*(A_k)+\sum_{k=1}^N\frac\varepsilon{2^k}
$$

右辺の1つ目の和は、$\sum_{k=1}^\infty\lambda^*(A_k)$ の部分和なので、性質1からその和以下です。この和は実数だとしているので、1つ目の和をこの和で置き換えると、次のとおりです。

$$
\sum_{k=1}^N\gamma_k<\sum_{k=1}^\infty\lambda^*(A_k)+\sum_{k=1}^N\frac\varepsilon{2^k}
$$

右辺の2つ目の和は、最初の主張を $c=\varepsilon$ で使った和 $\sum_{k=1}^\infty\frac\varepsilon{2^k}=\varepsilon$ の部分和なので、性質1から $\varepsilon$ 以下です。2つ目の和を $\varepsilon$ で置き換えると、どの $N$ でも次が成り立ちます。

$$
\sum_{k=1}^N\gamma_k<\sum_{k=1}^\infty\lambda^*(A_k)+\varepsilon
$$

右辺は $N$ によらない実数なので、[§2-c](#p16-2c) の性質2（実数 $U$ がどの部分和以上でもあれば、和は $U$ 以下の実数）を、$U$ をこの右辺として使うと、$\sum_{k=1}^\infty\gamma_k$ は実数で、次のとおりです。

$$
\sum_{k=1}^\infty\gamma_k\le\sum_{k=1}^\infty\lambda^*(A_k)+\varepsilon
$$

まとめた列は $A$ を覆い、その幅の和は、組ごとの和の主張で求めたとおり $\sum_{k=1}^\infty\gamma_k$ で、実数です。外測度について分かったことの1つ目（覆う開区間の列で幅の和が実数のものについて、外測度はその幅の和以下）から、$\lambda^*(A)$ はこの幅の和以下です。前の不等式と合わせると、次が成り立ちます。

$$
\lambda^*(A)\le\sum_{k=1}^\infty\gamma_k\le\sum_{k=1}^\infty\lambda^*(A_k)+\varepsilon
$$

これは、どの $\varepsilon>0$ でも成り立ちます。右辺の和を $Y$ と書きます。もし $\lambda^*(A)>Y$ なら、$\varepsilon=\frac{\lambda^*(A)-Y}2$ とおくと、$\lambda^*(A)\le Y+\frac{\lambda^*(A)-Y}2$ で、両辺から $\frac{\lambda^*(A)+Y}2$ を引くと $\frac{\lambda^*(A)-Y}2\le0$ となり、$\lambda^*(A)>Y$ に反します。したがって、$\lambda^*(A)\le Y$ です。

2つの集合の和集合についても、同じ不等式が成り立ちます。

> $A,B\subseteq[-1,1]$ なら、$\lambda^*(A\cup B)\le\lambda^*(A)+\lambda^*(B)$ である。

$A_1=A$、$A_2=B$ とし、$k\ge3$ では $A_k$ を空集合とします。少なくとも1つの $A_k$ に属する要素は、$A$ か $B$ に属する要素なので、和集合 $\bigcup_{k=1}^\infty A_k$ は $A\cup B$ です。

空集合の外測度は $0$ なので、$\sum_{k=1}^\infty\lambda^*(A_k)$ の部分和は、$N=1$ で $\lambda^*(A)$、$N\ge2$ で $\lambda^*(A)+\lambda^*(B)$ です。$\lambda^*(B)\ge0$ なので、部分和を集めた集合 $\{\lambda^*(A),\ \lambda^*(A)+\lambda^*(B)\}$ の最大の要素は $\lambda^*(A)+\lambda^*(B)$ で、[§2-a](#p16-2a) で示したとおり、最大の要素は上限です。そのため、和は $\lambda^*(A)+\lambda^*(B)$ で、前の主張から、示す不等式が成り立ちます。

ここまでの主張に、例をはめます。まず、$c=8$ の和では、部分和 $8-\frac8{2^N}$ は、$N=1,2,3,4$ で $4,6,7,\frac{15}2$ です。

$\varepsilon=\frac1{10}$ では、$\frac8{2^j}<\frac1{10}$ となる $j$ として $j=7$（$\frac8{128}=\frac1{16}$）をとると、$N=8$ の部分和は $8-\frac8{256}=8-\frac1{32}$ で、$8-\frac1{10}$ より大きくなります。

外測度の定義では、$[-1,1]$ を覆う開区間の列 $(-2,2),(-1,1),\big(-\frac12,\frac12\big),\big(-\frac14,\frac14\big),\dots$ の幅は $4,2,1,\frac12,\dots$ で、幅の和は $8$ です。したがって、$8$ は $\mathcal W([-1,1])$ の要素で、$\lambda^*([-1,1])\le8$ です。

1つ目の性質では、$A=\big[0,\frac12\big]$、$B=[-1,1]$ とすると $A\subseteq B$ です。$B$ を覆う前の段落の列は、$A$ も覆うので、$8$ は $\mathcal W(A)$ の要素でもあります。$\big[0,\frac12\big]$ と $[-1,1]$ の外測度の値は、[§3-b](#p16-3b) で求め、そこで $\lambda^*(A)\le\lambda^*(B)$ を値で確かめます。

2つ目の性質では、集合 $\big\{0,\frac12\big\}$ を、$0,\frac12,\frac12,\frac12,\dots$ と列に並べます。$\varepsilon=\frac1{10}$ では、開区間は $\big(-\frac1{40},\frac1{40}\big)$、$\big(\frac12-\frac1{80},\frac12+\frac1{80}\big)$、$\big(\frac12-\frac1{160},\frac12+\frac1{160}\big),\dots$ で、幅は $\frac1{20},\frac1{40},\frac1{80},\dots$、幅の和は $\frac1{10}$ です。

$[-1,1]$ に入る有理数の集合 $Q_1=\{\,t\in\mathbb Q\mid -1\le t\le1\,\}$ も、列に並べられます。[§2-b](#p16-2b) の有理数の列 $r_1,r_2,\dots$ を使い、$r_j$ が $[-1,1]$ に入るなら $x_j=r_j$、入らないなら $x_j=0$ とすると、$x_1,x_2,\dots$ は $Q_1$ の要素の列で、$Q_1$ のどの要素も出てきます。

$r_1,\dots,r_8$ が $0,1,-1,\frac12,-\frac12,2,-2,\frac13$ なので、$x_1,\dots,x_8$ は $0,1,-1,\frac12,-\frac12,0,0,\frac13$ です。したがって、$\lambda^*(Q_1)=0$ です。2つの実数の間には有理数があるので、$[-1,1]$ の中のどんなに短い開区間にも $Q_1$ の要素がありますが、それでも $Q_1$ の外測度は $0$ です。

3つ目の性質では、$k=1,2,\dots$ に対して $A_k=\big\{\frac1k\big\}$ とします。和集合は $\big\{1,\frac12,\frac13,\dots\big\}$ で、1点の集合の外測度は $0$ なので、各 $\lambda^*(A_k)$ は $0$ です。

証明の手順では、$A_k$ を、$l=1,2,\dots$ に対する開区間 $\big(\frac1k-\frac\varepsilon{2^{k+l+2}},\frac1k+\frac\varepsilon{2^{k+l+2}}\big)$（幅 $\frac\varepsilon{2^{k+l+1}}$）の列で覆えます。最初の主張を $c=\frac\varepsilon{2^{k+1}}$ で使うと、幅の和は $\gamma_k=\frac\varepsilon{2^{k+1}}$ で、$\lambda^*(A_k)+\frac\varepsilon{2^k}=\frac\varepsilon{2^k}$ より小さくなっています。

まとめた列の最初の3つは、組 $(1,1),(1,2),(2,1)$ に対応する $\big(1-\frac\varepsilon{16},1+\frac\varepsilon{16}\big)$、$\big(1-\frac\varepsilon{32},1+\frac\varepsilon{32}\big)$、$\big(\frac12-\frac\varepsilon{32},\frac12+\frac\varepsilon{32}\big)$ です。まとめた列の幅の和は $\sum_{k=1}^\infty\frac\varepsilon{2^{k+1}}$ で、最初の主張を $c=\frac\varepsilon2$ で使うと $\frac\varepsilon2$ です。これは、証明で押さえた値 $\sum_{k=1}^\infty\lambda^*(A_k)+\varepsilon=\varepsilon$ 以下です。

示した不等式の右辺は $\sum_{k=1}^\infty\lambda^*(A_k)=0$ なので、和集合の外測度は $0$ 以下です。外測度は $0$ 以上なので、和集合の外測度は $0$ です。

2つの集合の和集合では、$A=\{0\}$、$B=Q_1$ とすると、$A\cup B=Q_1$ で、$\lambda^*(Q_1)\le0+0=0$ となり、2つ目の性質の結果と一致します。

<!-- 出典（外測度）：ルベーグ外測度の定義（開区間の列で覆い、幅の和の下限をとる）と記号 λ*：英語版 Wikipedia "Lebesgue measure" の Carathéodory characterization の節（"For any subset E⊆ℝ, the Lebesgue outer measure λ∗(E) is defined as an infimum"、λ∗(E) = inf{ ∑_{k=1}^∞ ℓ(I_k) : (I_k)_{k∈ℕ} is a sequence of open intervals with E ⊂ ⋃_{k=1}^∞ I_k }）。同じ記事の Construction の節は、閉じた箱（退化したものも許す）の可算個の集まりで定義しており、覆う側の取り方には流儀がある。ここでは $[-1,1]$ の部分集合に限り、空でない開区間の列だけを使った。可算集合の測度が 0 であること：同じ記事（"Any countable set of real numbers has Lebesgue measure 0."、"All countable sets are null sets."）。外測度の条件（空集合で 0、単調、可算劣加法的）：英語版 Wikipedia "Outer measure"（"null empty set: μ(∅)=0"、"monotone: if A and B are subsets of X with A⊆B, then μ(A)≤μ(B)"、"for arbitrary subsets B1,B2,… of X, μ(⋃_{j=1}^∞ B_j)≤∑_{j=1}^∞ μ(B_j)."。Halmos と Folland による定義として）。可算選択公理：英語版 Wikipedia "Axiom of countable choice"（"states that every countable collection of non-empty sets must have a choice function"、Applications の節 "ACω is particularly useful for the development of mathematical analysis, where many results depend on having a choice function for a countable collection of sets of real numbers."、Relation to other axioms の節 "Paul Cohen showed that ACω is not provable in Zermelo–Fraenkel set theory (ZF) without the axiom of choice."）、日本語版 Wikipedia「可算選択公理」（「空でない集合からなる可算な集合族があったときに、それぞれの集合から一つずつ元を選び出して新しい集合を作ることができるという公理である。」「選択公理を可算集合族に限定したものになっている。」）。Claude が 2026-12-12 に確かめた。 -->

<a id="p16-3b"></a>

### 3-b. 区間の外測度は幅に等しいか

[§1-b](#p16-1b) では、$[-1,0)$ と $(0,1]$ の長さをそれぞれ $1$ と考えました。(XVI-0a) で定めた外測度からも、この値が得られるでしょうか。

まず $-1\le a<b\le 1$ として、閉区間 $[a,b]$ を考えます。幅の和が $b-a$ にいくらでも近い覆いを作れば、外測度は $b-a$ 以下です。逆に、どんな覆いでも幅の和が $b-a$ 以上なら、下限も $b-a$ 以上です。

後者を示すため、閉区間を覆う列から最初の有限個だけを残せることを、区間縮小法の原理で示します。有限個の開区間の幅の和は、数学的帰納法で調べます。端点を除いた場合には、[§3-a](#p16-3a) で求めた一点の外測度を使います。

[§3-a](#p16-3a) で二度使った、どの $\varepsilon>0$ でも成り立つ不等式から $\varepsilon$ を取り除く議論を、ここでまとめておきます。

> 実数 $x,y$ について、どの $\varepsilon>0$ でも $x\le y+\varepsilon$ なら、$x\le y$ である。

もし $x>y$ なら、$\varepsilon=\frac{x-y}2$ は正の数なので、仮定から $x\le y+\frac{x-y}2$ です。両辺から $\frac{x+y}2$ を引くと $\frac{x-y}2\le0$ となり、$x>y$ に反します。したがって、$x\le y$ です。

次に、覆う列の最初の有限個で覆えることを示します。

> 閉区間 $[a,b]$（$a\le b$）を、開区間の列 $(u_1,v_1),(u_2,v_2),\dots$ が覆うなら、ある正の整数 $N$ について、最初の $N$ 個の開区間 $(u_1,v_1),\dots,(u_N,v_N)$ が $[a,b]$ を覆う。

この主張は、ハイネ・ボレルの被覆定理と呼ばれる定理の1つの形です。ボレルが 1895 年に最初に示した形も、覆う側の集合を可算個に限ったものでした。<a id="cite16-10"></a><sup>[＊10](#ref16-10)</sup>

この証明の中では、閉区間 $J$ が、どの正の整数 $N$ についても、最初の $N$ 個の開区間では覆えないとき、$J$ を**悪い区間**と呼びます。一様連続性の証明でも悪い区間と呼びましたが、条件は違います。区間を2つに分けて悪い方を残し、区間縮小法の原理で得た点から矛盾を導く、という形が同じなので、同じ名前にしました。$[a,b]$ が悪い区間だとして、矛盾を導きます。

$J_0=[a_0,b_0]$ を、$a_0=a$、$b_0=b$ で定めます。悪い区間 $J_j=[a_j,b_j]$（$a_j\le b_j$）から、$J_{j+1}$ を次のように作ります。中点を $d_j=\frac{a_j+b_j}2$ とおきます。$a_j\le b_j$ の両辺に $a_j$ を足して $2$ で割ると $a_j\le d_j$、$b_j$ を足して $2$ で割ると $d_j\le b_j$ です。

$[a_j,d_j]$ と $[d_j,b_j]$ の少なくとも一方は、悪い区間です。2つとも悪い区間でないとすると、ある正の整数 $N_1$ について、最初の $N_1$ 個が $[a_j,d_j]$ を覆い、ある正の整数 $N_2$ について、最初の $N_2$ 個が $[d_j,b_j]$ を覆います。$N_1,N_2$ の大きい方を $N$ とすると、最初の $N$ 個は、最初の $N_1$ 個と最初の $N_2$ 個をどちらも含むので、$[a_j,d_j]$ と $[d_j,b_j]$ を両方とも覆います。

$J_j$ の要素 $t$ は、$t\le d_j$ なら $[a_j,d_j]$ に、$t\ge d_j$ なら $[d_j,b_j]$ に属するので、最初の $N$ 個は $J_j$ を覆います。これは、$J_j$ が悪い区間であることに反します。

そこで、$[a_j,d_j]$ が悪い区間なら、$J_{j+1}=[a_j,d_j]$ とします。$[a_j,d_j]$ が悪い区間でなければ、少なくとも一方は悪い区間なので、$[d_j,b_j]$ が悪い区間で、$J_{j+1}=[d_j,b_j]$ とします。どちらの場合も、$J_{j+1}$ は、左端が右端以下の閉区間で、悪い区間です。$a_j\le d_j\le b_j$ なので、$J_{j+1}$ は $J_j$ に含まれます。

$J_j$ の幅を $\ell_j=b_j-a_j$ と書きます。$d_j-a_j$ と $b_j-d_j$ はどちらも $\frac{\ell_j}2$ なので、$\ell_{j+1}=\frac{\ell_j}2$ です。$\ell_0=b-a$ で、ある $j$ で $\ell_j=\frac{b-a}{2^j}$ なら $\ell_{j+1}=\frac{b-a}{2^{j+1}}$ なので、$j$ についての数学的帰納法で、$0$ 以上のすべての整数 $j$ について、次が成り立ちます。

$$
\ell_j=\frac{b-a}{2^j}
$$

こうして、悪い区間の入れ子の列 $J_0\supset J_1\supset J_2\supset\cdots$ ができます。一様連続性の証明で区間の書き方を述べたところで示したとおり、閉区間は空でなく、有界です。そのため、区間縮小法の原理（空でない有界な閉区間の入れ子の列には、すべての区間に入る点がある）から、すべての $J_j$ に入る点があります。その点を $s$ とします。

$s$ は $J_0=[a,b]$ に入るので、列のある開区間 $(u_k,v_k)$ に属し、$u_k<s<v_k$ です。$s-u_k$ と $v_k-s$ の小さい方を $\delta$ とすると、$\delta>0$ です。[§2-a](#p16-2a) でアルキメデスの性質から導いた主張（$L\ge0$ と $\varepsilon>0$ に対して、$\frac L{2^j}<\varepsilon$ となる $0$ 以上の整数 $j$ がある）を、$L=b-a$、$\varepsilon=\delta$ で使うと、$\ell_j<\delta$ となる $j$ があります。

この $j$ について、$J_j$ が $(u_k,v_k)$ に含まれることを示します。$J_j$ の要素 $t$ をとります。$s$ と $t$ はどちらも $J_j=[a_j,b_j]$ に入るので、$a_j\le s\le b_j$、$a_j\le t\le b_j$ です。$t\ge a_j$ から始めて、$b_j\ge s$、$\ell_j<\delta$、$\delta\le s-u_k$ を順に使うと、次のとおりです。

$$
t\ge a_j=b_j-\ell_j\ge s-\ell_j>s-\delta\ge s-(s-u_k)=u_k
$$

右側では、$t\le b_j$ から始めて、$a_j\le s$、$\ell_j<\delta$、$\delta\le v_k-s$ を順に使うと、次のとおりです。

$$
t\le b_j=a_j+\ell_j\le s+\ell_j<s+\delta\le s+(v_k-s)=v_k
$$

$u_k<t<v_k$ なので、$t$ は $(u_k,v_k)$ に属します。したがって、$(u_k,v_k)$ を含む最初の $k$ 個の開区間は、$J_j$ を覆います。これは、$J_j$ が悪い区間であることに反します。したがって、$[a,b]$ は悪い区間ではなく、ある正の整数 $N$ について、最初の $N$ 個が $[a,b]$ を覆います。

次に、有限個の開区間で覆うときの幅の和を調べます。

> 閉区間 $[a,b]$（$a\le b$）を、$n$ 個の開区間 $(u_1,v_1),\dots,(u_n,v_n)$ が覆うなら、幅の和は $b-a$ より大きい。
>
> $$
> \sum_{k=1}^n(v_k-u_k)>b-a
> $$

$n$ についての数学的帰納法で示します。$n$ ごとに確かめるのは、「どの閉区間と、それを覆うどの $n$ 個の開区間についても、幅の和は閉区間の幅より大きい」ことです。

$n=1$ のとき：$(u_1,v_1)$ が $[a,b]$ を覆うので、$a$ と $b$ は $(u_1,v_1)$ に属し、$u_1<a$、$b<v_1$ です。2つの不等式を足すと $u_1+b<a+v_1$ で、両辺から $u_1+a$ を引くと $b-a<v_1-u_1$ となり、主張が成り立ちます。

$n\ge2$ のとき：$n-1$ 個の場合に主張が成り立つとし、$n$ 個の開区間が $[a,b]$ を覆うとします。$b$ は $[a,b]$ の要素なので、少なくとも1つの開区間に属します。有限個の数の和は足す順序によらないので、開区間の順を入れ替えて、$b$ が属する開区間を $n$ 番目にしても、幅の和は変わりません。そこで、$u_n<b<v_n$ とします。$u_n$ と $a$ の大小で、2つの場合に分けます。

$u_n<a$ の場合：$[a,b]$ の要素 $t$ は $u_n<a\le t\le b<v_n$ を満たすので、$(u_n,v_n)$ に属します。そのため、$(u_n,v_n)$ だけで $[a,b]$ を覆い、$n=1$ の場合から $v_n-u_n>b-a$ です。残りの $n-1$ 個の幅は正なので、幅の和は $v_n-u_n$ より大きく、$b-a$ より大きくなります。

$a\le u_n$ の場合：$u_n<b$ なので、$[a,u_n]$ は $[a,b]$ に含まれる閉区間です。$[a,u_n]$ の要素 $t$ は、$t\le u_n$ なので、$(u_n,v_n)$ には属しません。$t$ は $[a,b]$ の要素で、$n$ 個のどれかに属するので、最初の $n-1$ 個のどれかに属します。したがって、最初の $n-1$ 個は $[a,u_n]$ を覆い、帰納法の仮定（$n-1$ 個の場合）から、次が成り立ちます。

$$
\sum_{k=1}^{n-1}(v_k-u_k)>u_n-a
$$

また、$b<v_n$ の両辺から $u_n$ を引くと、$b-u_n<v_n-u_n$ です。2つの不等式を足すと、次のとおりです。

$$
\sum_{k=1}^n(v_k-u_k)>(u_n-a)+(b-u_n)=b-a
$$

どちらの場合も $n$ 個で主張が成り立つので、数学的帰納法から、すべての正の整数 $n$ で主張が成り立ちます。

これで、区間の外測度を求める準備ができました。

> $-1\le a<b\le1$ なら、$\lambda^*([a,b])=b-a$ である。開区間 $(a,b)$、左端だけを含む区間 $[a,b)$、右端だけを含む区間 $(a,b]$ の外測度も、$b-a$ である。

$[a,b]$ の要素 $t$ は $-1\le a\le t\le b\le1$ を満たすので、$[a,b]$ は $[-1,1]$ の部分集合で、外測度が決まります。ほかの3つの区間も $[a,b]$ に含まれるので、$[-1,1]$ の部分集合です。

まず、$\lambda^*([a,b])\le b-a$ を示します。$\varepsilon>0$ をとります。覆う列は、[§3-a](#p16-3a) で定めたとおり、開区間の列で、どの正の整数 $k$ にも $k$ 番目の開区間があります。そのため、$[a,b]$ を含む開区間を1つ置くだけでは足りません。そこで、そのあとに、幅の和が小さくなるように、短い開区間を並べます。

次の開区間の列を考えます。1つ目は $\big(a-\frac\varepsilon4,\ b+\frac\varepsilon4\big)$ で、$k\ge2$ では、$k$ 番目を $\big(a-\frac\varepsilon{2^{k+1}},\ a+\frac\varepsilon{2^{k+1}}\big)$ とします。1つ目の開区間は $[a,b]$ を含むので、この列は $[a,b]$ を覆います。

$k$ 番目の開区間の幅を $w_k$ と書くと、$w_1=\big(b+\frac\varepsilon4\big)-\big(a-\frac\varepsilon4\big)=b-a+\frac\varepsilon2$ で、$k\ge2$ では $w_k=\frac{2\varepsilon}{2^{k+1}}=\frac\varepsilon{2^k}$ です。$\frac\varepsilon2=\frac\varepsilon{2^1}$ なので、$w_1=(b-a)+\frac\varepsilon{2^1}$ と書けます。

正の整数 $N$ について、部分和 $\sum_{k=1}^Nw_k$ は、$w_1$ に $w_2,\dots,w_N$ を足したものです（$N=1$ なら $w_1$ だけです）。$w_1$ を $b-a$ と $\frac\varepsilon{2^1}$ に分け、$k\ge2$ の $w_k$ に $\frac\varepsilon{2^k}$ を入れると、部分和は、$b-a$ に $\frac\varepsilon{2^1},\frac\varepsilon{2^2},\dots,\frac\varepsilon{2^N}$ を足したものになるので、次のとおりです。

$$
\sum_{k=1}^Nw_k=(b-a)+\sum_{k=1}^N\frac\varepsilon{2^k}
$$

右辺の和は、[§3-a](#p16-3a) の最初の主張（$c\ge0$ に対して、$\sum_{k=1}^\infty\frac c{2^k}=c$）を $c=\varepsilon$ で使った和 $\varepsilon$ の部分和なので、[§2-c](#p16-2c) の性質1（どの部分和も和以下）から、$\varepsilon$ 以下です。したがって、どの部分和も $b-a+\varepsilon$ 以下です。

$b-a+\varepsilon$ は $N$ によらない実数なので、性質2（実数 $U$ がどの部分和以上でもあれば、和は $U$ 以下の実数）を、$U=b-a+\varepsilon$ として使うと、幅の和は実数で、次のとおりです。

$$
\sum_{k=1}^\infty w_k\le b-a+\varepsilon
$$

幅の和が実数なので、外測度について分かったことの1つ目（覆う開区間の列で幅の和が実数のものについて、外測度はその幅の和以下）から、$\lambda^*([a,b])$ はこの幅の和以下です。前の不等式と合わせると、次が成り立ちます。

$$
\lambda^*([a,b])\le\sum_{k=1}^\infty w_k\le b-a+\varepsilon
$$

これは、どの $\varepsilon>0$ でも成り立つので、§3-b の初めに示した不等式（どの $\varepsilon>0$ でも $x\le y+\varepsilon$ なら $x\le y$）を、$x=\lambda^*([a,b])$、$y=b-a$ で使うと、$\lambda^*([a,b])\le b-a$ です。

次に、$\lambda^*([a,b])\ge b-a$ を示します。$[a,b]$ を覆う開区間の列で、幅の和が実数のものを1つとり、$(u_1,v_1),(u_2,v_2),\dots$ と書きます。最初の有限個で覆えるという主張から、ある正の整数 $N$ について、最初の $N$ 個が $[a,b]$ を覆います。有限個の開区間で覆うときの主張を、この $N$ 個に使うと、次が成り立ちます。

$$
\sum_{k=1}^N(v_k-u_k)>b-a
$$

左辺は、幅の和 $\sum_{k=1}^\infty(v_k-u_k)$ の部分和なので、性質1から、幅の和以下です。したがって、幅の和は $b-a$ より大きく、とくに $b-a$ 以上です。$[a,b]$ を覆う列で幅の和が実数のものは、どれもこうなるので、$b-a$ は $\mathcal W([a,b])$ の下界です。下限はどの下界以上でもあるので、$\lambda^*([a,b])\ge b-a$ です。$\lambda^*([a,b])\le b-a$ と合わせて、$\lambda^*([a,b])=b-a$ です。

開区間 $(a,b)$、左端だけを含む区間 $[a,b)=\{\,t\in\mathbb R\mid a\le t<b\,\}$、右端だけを含む区間 $(a,b]=\{\,t\in\mathbb R\mid a<t\le b\,\}$（一様連続性の証明で、区間の書き方をまとめた表のとおり）のどれか1つを、$A$ と書きます。$A$ は $[a,b]$ に含まれるので、[§3-a](#p16-3a) の単調性から、$\lambda^*(A)\le\lambda^*([a,b])=b-a$ です。

一方、$[a,b]$ の要素で $A$ に属さないものは、端の点 $a$ か $b$ なので、$[a,b]$ は $A\cup\{a,b\}$ に含まれます。単調性と、2つの集合の和集合についての劣加法性を順に使い、要素が有限個の集合 $\{a,b\}$ の外測度が $0$ であることを使うと、次のとおりです。

$$
b-a=\lambda^*([a,b])\le\lambda^*(A\cup\{a,b\})\le\lambda^*(A)+\lambda^*(\{a,b\})=\lambda^*(A)
$$

2つを合わせて、$\lambda^*(A)=b-a$ です。

なお、$a=b$ の閉区間 $[a,a]$ は、1点 $a$ だけの集合なので、[§3-a](#p16-3a) で示したとおり、外測度は $0$ で、幅 $b-a=0$ に等しくなります。

ここまでの主張に、例をはめます。まず、最初の有限個で覆えるという主張では、$[0,1]$ を、1つ目が $\big(-\frac1{10},\frac1{10}\big)$、$k\ge2$ で $k$ 番目が $\big(\frac1{k+1},2\big)$ の開区間の列で覆います。$[0,1]$ の点 $t$ は、$t<\frac1{10}$ なら、$-\frac1{10}<0\le t$ なので1つ目に属します。$t\ge\frac1{10}$ なら、$\frac1{11}<\frac1{10}\le t\le1<2$ なので、10番目の $\big(\frac1{11},2\big)$ に属します。

$k\ge2$ の開区間は、$k$ が大きいほど左端が小さく、前の開区間を含むので、$N\ge2$ では、最初の $N$ 個の和集合は $\big(-\frac1{10},\frac1{10}\big)\cup\big(\frac1{N+1},2\big)$ です。$N=10$ では $[0,1]$ を覆いますが、$N=9$ では、点 $\frac1{10}$ がどちらにも属さないので、覆いません。

![開被覆の拡大図。最初の9区間で抜ける点が、10番目の区間に含まれる](figures/mp33_open_cover.png)

*点 $1/10$ の近くを拡大しました。第2区間から第 $N$ 区間までは入れ子なので、青で示した最後の区間だけでその和集合を表せます。*

この主張では、覆われる側が閉区間であることが欠かせません。$(0,1]$ を、$k$ 番目が $\big(\frac1{k+1},2\big)$ の開区間の列で覆います（$(0,1]$ の要素 $t$ には、アルキメデスの性質から $k>\frac1t$ となる正の整数 $k$ があり、$\frac1{k+1}<\frac1k<t$ なので、$t$ は $k$ 番目に属します）。最初の $N$ 個の和集合は $\big(\frac1{N+1},2\big)$ で、$(0,1]$ の要素 $\frac1{N+1}$ を含まないので、どの $N$ でも、最初の $N$ 個では覆えません。

有限個の開区間で覆うときの主張では、$[0,1]$ を、$\big(-\frac1{10},\frac12\big)$ と $\big(\frac13,\frac{11}{10}\big)$ の2個で覆います。$b=1$ は2個目に属し、2個目の左端 $\frac13$ は $a=0$ 以上なので、$a\le u_n$ の場合です。$\big[0,\frac13\big]$ の点 $t$ は $-\frac1{10}<0\le t\le\frac13<\frac12$ を満たすので、$\big[0,\frac13\big]$ は1個目だけで覆われます。1個目の幅 $\frac35$ は $\frac13-0$ より大きくなっています。

2個目の幅 $\frac{11}{10}-\frac13=\frac{23}{30}$ は、$1-\frac13=\frac23=\frac{20}{30}$ より大きくなっています。幅の和は $\frac35+\frac{23}{30}=\frac{41}{30}$ で、$1$ より大きくなっています。

閉区間の外測度の主張では、$a=0$、$b=\frac12$、$\varepsilon=\frac1{10}$ とすると、$\lambda^*([a,b])\le b-a$ の証明の列は $\big(-\frac1{40},\frac{21}{40}\big)$、$\big(-\frac1{80},\frac1{80}\big)$、$\big(-\frac1{160},\frac1{160}\big),\dots$ で、幅は $w_1=\frac{11}{20}$、$w_2=\frac1{40}$、$w_3=\frac1{80},\dots$ です。

$N=3$ の部分和は $\frac{11}{20}+\frac1{40}+\frac1{80}=\frac{47}{80}$ で、$\frac12+\big(\frac1{20}+\frac1{40}+\frac1{80}\big)=\frac{40}{80}+\frac7{80}$ に等しくなっています。幅の和は $\frac12+\frac1{10}=\frac35$ 以下で、$\lambda^*\big(\big[0,\frac12\big]\big)\le\frac35$ です。

主張から、$\lambda^*\big(\big[0,\frac12\big]\big)=\frac12$ です。$\lambda^*([a,b])\ge b-a$ の証明から、$\big[0,\frac12\big]$ を覆う列で幅の和が実数のものは、どれも幅の和が $\frac12$ より大きく、幅の和がちょうど $\frac12$ になる列はありません。それでも、下限は $\frac12$ です。

[§3-a](#p16-3a) の単調性の例では、$\big[0,\frac12\big]$ と $[-1,1]$ の外測度を比べました。区間の幅を使うと、$\lambda^*\big(\big[0,\frac12\big]\big)=\frac12$、$\lambda^*([-1,1])=1-(-1)=2$ で、$\frac12\le2$ なので、単調性の不等式を値で確かめられます。外測度の定義の例で得た $\lambda^*([-1,1])\le8$ も、実際の値は $2$ です。

開区間などの外測度では、たとえば、右端だけを含む区間 $\big(0,\frac12\big]$ の外測度は $\frac12$ です。$\big[0,\frac12\big]$ は $\big(0,\frac12\big]\cup\big\{0,\frac12\big\}$ に含まれ、$\frac12=\lambda^*\big(\big[0,\frac12\big]\big)\le\lambda^*\big(\big(0,\frac12\big]\big)+0$ となっています。

**出典**

<a id="ref16-8"></a>[＊8](#cite16-8)　原注　英語版 Wikipedia「[Lebesgue measure](https://en.wikipedia.org/wiki/Lebesgue_measure)」の Carathéodory characterization。ここでは $[-1,1]$ の部分集合を開区間の列で覆います。

<a id="ref16-9"></a>[＊9](#cite16-9)　原注　英語版 Wikipedia「[Axiom of countable choice](https://en.wikipedia.org/wiki/Axiom_of_countable_choice)」。ここで選ぶのは、各 $A_k$ に対する覆い一つずつです。

<a id="ref16-10"></a>[＊10](#cite16-10)　Lebl の[有限部分被覆](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-metric.tex#L2078-L2081)と[ハイネ・ボレルの定理](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-metric.tex#L2434-L2447)。有限個の添字の最大値を $N$ とすれば、最初の $N$ 個でも覆えます。1895 年の記述の原注は英語版 Wikipedia「[Heine–Borel theorem](https://en.wikipedia.org/wiki/Heine–Borel_theorem)」。

<!-- 出典（区間の外測度）：区間の測度が幅 b−a であること、開区間は端の点の測度が 0 なので同じ測度であること：英語版 Wikipedia "Lebesgue measure" の Examples の節（"Any closed interval [a,b] of real numbers is Lebesgue-measurable, and its Lebesgue measure is the length b−a."、"The open interval (a,b) has the same measure, since the difference between the two sets consists only of the end points a and b, which each have measure zero."）。最初の有限個で覆えること（ハイネ・ボレルの被覆定理）：英語版 Wikipedia "Heine–Borel theorem"（"S is compact, that is, every open cover of S has a finite subcover"。History の節 "Émile Borel in 1895 was the first to state and prove a form of what is now called the Heine–Borel theorem."、"His formulation was restricted to countable covers."。Proofs の節の Proof 1 は、二等分と入れ子の箱で示す（"Through bisection of each of the sides of T0, …"））。日本語の名前は、日本語版 Wikipedia「ハイネ・ボレルの被覆定理」。Claude が 2026-12-12 に確かめた。 -->

<a id="p16-4"></a>

## 4. 可測集合とルベーグ測度

[§1-b](#p16-1b) で、$[-1,0)$ と $(0,1]$ を合わせた長さを $1+1=2$ としました。[§3-b](#p16-3b) から各区間の外測度は $1$ です。では、合わせたときに二つの値を足してよいのはなぜでしょうか。

[§3-a](#p16-3a) の不等式から分かるのは、合わせた集合の外測度が二つの外測度の和を超えないことです。等号を導くために、集合を二つに分けたときに外測度がどう変わるかを調べます。

まず、集合の操作を記号で書きます。要素を1つも持たない集合（空集合）を、$\emptyset$ と書きます。2つの集合 $A,B$ の両方に属する要素をすべて集めた集合を、$A$ と $B$ の**共通部分**と呼び、$A\cap B$ と書きます。集合 $E$ の要素のうち、集合 $A$ に属さないものをすべて集めた集合を、$E$ から $A$ を除いた**差**と呼び、$E\setminus A$ と書きます。$[-1,1]$ の部分集合 $A$ について、$[-1,1]\setminus A$ を $A$ の**補集合**と呼び、$A^c$ と書きます。

[§3-a](#p16-3a) では、集合の列 $A_1,A_2,\dots$ と、2つの集合について、和集合を定めました。有限個の集合 $A_1,\dots,A_n$ についても、少なくとも1つの $A_k$ に属する要素をすべて集めた集合を、$A_1,\dots,A_n$ の和集合と呼び、$\bigcup_{k=1}^nA_k$ と書きます。

2つの集合に共通の要素がない、つまり共通部分が空集合のとき、2つの集合には**重なりがない**といいます。集合の列 $A_1,A_2,\dots$ や、有限個の集合 $A_1,\dots,A_n$ について、$j\neq k$ となるどの $j,k$ でも $A_j$ と $A_k$ に重なりがないとき、これらの集合には重なりがないといいます（**互いに素**であるともいいます）。

可測集合を選ぶ条件を考えます。出発点は、重なりのない2つの集合 $A,B\subseteq[-1,1]$ について、次の式が成り立ってほしいことです。

$$
\lambda^*(A\cup B)=\lambda^*(A)+\lambda^*(B)
$$

この式を、$A\cup B$ を2つに分ける形で読み直します。$E=A\cup B$ とおくと、$E$ の要素のうち $A$ に属するものを集めた集合 $E\cap A$ は、$A$ です。$E$ の要素のうち $A$ に属さないものを集めた集合 $E\setminus A$ は、$B$ です。$E$ の要素で $A$ に属さないものは $B$ に属し、$B$ の要素は、$E$ に属し、重なりがないので $A$ に属さないからです。

そのため、この式は、$\lambda^*(E)=\lambda^*(E\cap A)+\lambda^*(E\setminus A)$ と書けます。つまり、$E$ を、$A$ に属する部分と属さない部分に分けると、外測度が2つの部分の外測度の和になる、ということです。

そこで、$A$ で分けると外測度が和になることを、$A\cup B$ の形の集合に限らず、$[-1,1]$ のどの部分集合についても求めます。$[-1,1]$ の部分集合 $A$ が、$[-1,1]$ のどの部分集合 $E$ についても次の式を満たすとき、$A$ は**可測**である、または、$A$ は**可測集合**であるといいます。この条件を、**カラテオドリの条件**と呼びます（ギリシアの数学者コンスタンティン・カラテオドリ（Constantin Carathéodory）にちなむ名前です）。以下、この式を、$A$ についての条件の式と呼びます。<a id="cite16-11"></a><sup>[＊11](#ref16-11)</sup>

$$
\lambda^*(E)=\lambda^*(E\cap A)+\lambda^*(E\setminus A)\tag{XVI-0b}
$$

$E\cap A$ と $E\setminus A$ は $E$ に含まれるので、$[-1,1]$ の部分集合で、外測度が決まります。$A\cup B$ の形の集合に限らないのは、可測集合の補集合や和集合が可測であることを示すときに、条件の式を、$E$ をいろいろな集合に替えて使うためです。

条件の式の一方の向きの不等号は、どの集合 $A$ でも成り立ちます。

> $A,E\subseteq[-1,1]$ なら、$\lambda^*(E)\le\lambda^*(E\cap A)+\lambda^*(E\setminus A)$ である。

$E$ の要素は、$A$ に属するか属さないかのどちらかなので、$E\cap A$ か $E\setminus A$ に属します。逆に、$E\cap A$ と $E\setminus A$ の要素は、$E$ の要素です。したがって、$E$ は $E\cap A$ と $E\setminus A$ の和集合です。[§3-a](#p16-3a) で示した、2つの集合の和集合についての不等式（2つの集合の和集合の外測度は、2つの外測度の和以下）を、$E\cap A$ と $E\setminus A$ に使うと、主張が成り立ちます。

そのため、$A$ が可測であることを示すには、$[-1,1]$ のどの部分集合 $E$ についても、次の不等式を示せば足ります。この不等式と、いま示した主張の不等式から、条件の式が成り立つからです。以下、この不等式を、$A$ についての逆向きの不等式と呼びます。

$$
\lambda^*(E)\ge\lambda^*(E\cap A)+\lambda^*(E\setminus A)
$$

外測度が $0$ の集合が可測であることを示します。

> $A\subseteq[-1,1]$ で $\lambda^*(A)=0$ なら、$A$ は可測である。とくに、空集合と、列に並べられる集合は可測である。

$E\subseteq[-1,1]$ をとります。$E\cap A$ は $A$ に含まれるので、[§3-a](#p16-3a) の単調性（集合を大きくしても、外測度は小さくならない）から、$\lambda^*(E\cap A)\le\lambda^*(A)=0$ です。外測度は $0$ 以上なので、$\lambda^*(E\cap A)=0$ です。また、$E\setminus A$ は $E$ に含まれるので、単調性から $\lambda^*(E\setminus A)\le\lambda^*(E)$ です。この2つから、次のとおりで、$A$ についての逆向きの不等式が成り立ちます。

$$
\lambda^*(E\cap A)+\lambda^*(E\setminus A)=0+\lambda^*(E\setminus A)\le\lambda^*(E)
$$

[§3-a](#p16-3a) で、空集合と、列に並べられる集合の外測度が $0$ であることを示したので、これらは可測です。1点だけからなる集合と、要素が有限個の集合も、列に並べられるので、可測です。

次に、補集合を考えます。

> $A$ が可測なら、補集合 $A^c$ も可測である。また、$[-1,1]$ は可測である。

$E\subseteq[-1,1]$ をとります。$E$ の要素は $[-1,1]$ に属するので、$E$ の要素が $A^c$ に属することは、$A$ に属さないことと同じで、$A^c$ に属さないことは、$A$ に属することと同じです。そのため、$E\cap A^c=E\setminus A$、$E\setminus A^c=E\cap A$ です。これらを代入し、$A$ についての条件の式（右辺の2つの項の順を入れ替えたもの）を使うと、次のとおりで、$A^c$ も条件の式を満たします。

$$
\lambda^*(E\cap A^c)+\lambda^*(E\setminus A^c)=\lambda^*(E\setminus A)+\lambda^*(E\cap A)=\lambda^*(E)
$$

$[-1,1]$ は、空集合の補集合 $[-1,1]\setminus\emptyset$ で、空集合は可測なので、可測です。

次に、2つの集合の和集合を考えます。

> $A,B$ が可測なら、$A\cup B$ も可測である。

$E\subseteq[-1,1]$ をとり、$A\cup B$ についての逆向きの不等式を示します。$A$ についての条件の式を $E$ に使うと、次のとおりです。

$$
\lambda^*(E)=\lambda^*(E\cap A)+\lambda^*(E\setminus A)\qquad\text{(XVI-0b) の再掲}
$$

$E\setminus A$ も $[-1,1]$ の部分集合なので、$B$ についての条件の式を、$E$ を $E\setminus A$ に替えて使えます。

$$
\lambda^*(E\setminus A)=\lambda^*\big((E\setminus A)\cap B\big)+\lambda^*\big((E\setminus A)\setminus B\big)
$$

これを、前の式の $\lambda^*(E\setminus A)$ に代入すると、$\lambda^*(E)$ が次の3つの項に分かれます。

$$
\lambda^*(E)=\lambda^*(E\cap A)+\lambda^*\big((E\setminus A)\cap B\big)+\lambda^*\big((E\setminus A)\setminus B\big)
$$

右辺の集合を、$A\cup B$ を使って書き直します。$(E\setminus A)\setminus B$ は、$E$ の要素のうち、$A$ にも $B$ にも属さないもの、つまり $A\cup B$ に属さないものを集めた集合なので、$E\setminus(A\cup B)$ です。

$E\cap A$ と $(E\setminus A)\cap B$ の和集合は、$E\cap(A\cup B)$ です。和集合の要素は、$E$ と $A$ に属するか、$E$ と $B$ に属するので、$E$ と $A\cup B$ に属します。逆に、$E\cap(A\cup B)$ の要素は、$A$ に属するなら $E\cap A$ に属し、$A$ に属さないなら、$A\cup B$ に属するので $B$ に属し、$(E\setminus A)\cap B$ に属します。2つの集合の和集合についての不等式から、次が成り立ちます。

$$
\lambda^*\big(E\cap(A\cup B)\big)\le\lambda^*(E\cap A)+\lambda^*\big((E\setminus A)\cap B\big)
$$

$\lambda^*(E)$ を3つの項に分けた式で、第3項の集合を $E\setminus(A\cup B)$ に書き換え、第1項と第2項の和を、この不等式で置き換えると、次のとおりで、$A\cup B$ についての逆向きの不等式が成り立ちます。

$$
\lambda^*(E)\ge\lambda^*\big(E\cap(A\cup B)\big)+\lambda^*\big(E\setminus(A\cup B)\big)
$$

補集合と和集合から、差と共通部分も可測であることが分かります。

> $A,B$ が可測なら、$A\setminus B$ と $A\cap B$ も可測である。$A_1,\dots,A_n$ が可測なら、$\bigcup_{k=1}^nA_k$ も可測である。

$A\setminus B$ は、$(A^c\cup B)^c$ に等しくなります。どちらも $[-1,1]$ の部分集合で、$[-1,1]$ の要素 $t$ が $(A^c\cup B)^c$ に属することは、$t$ が $A^c$ にも $B$ にも属さないことです。$t$ が $A^c$ に属さないことは、$A$ に属することと同じなので、これは、$t$ が $A$ に属し $B$ に属さないこと、つまり $A\setminus B$ に属することと同じです。補集合と、2つの集合の和集合についての主張を順に使うと、$A^c$、$A^c\cup B$、$(A^c\cup B)^c$ は可測です。

$A\cap B$ は、$A\setminus B^c$ に等しくなります。$A$ の要素は $[-1,1]$ に属するので、$B^c$ に属さないことは、$B$ に属することと同じだからです。$B^c$ は可測なので、いま示したことから、$A\setminus B^c$ は可測です。

有限個の和集合は、$n$ についての数学的帰納法で示します。$n=1$ では、和集合は $A_1$ で、可測です。$n\ge2$ では、$A_1,\dots,A_n$ の少なくとも1つに属する要素は、$A_1,\dots,A_{n-1}$ の少なくとも1つに属するか、$A_n$ に属します。逆に、そのどちらかに属する要素は、$A_1,\dots,A_n$ の少なくとも1つに属します。したがって、次のとおりです。

$$
\bigcup_{k=1}^nA_k=\Big(\bigcup_{k=1}^{n-1}A_k\Big)\cup A_n
$$

$n-1$ 個の和集合が可測なら、右辺は2つの可測集合の和集合なので、可測です。

次に、重なりのない有限個の可測集合で、外測度が和になることを示します。可測集合の列の和集合についての証明で使うため、$[-1,1]$ の部分集合 $E$ との共通部分をとった形で示します。

> $A_1,\dots,A_n$ が可測で、重なりがないなら、$[-1,1]$ のどの部分集合 $E$ についても、次の式が成り立つ。
>
> $$
> \lambda^*\Big(E\cap\bigcup_{k=1}^nA_k\Big)=\sum_{k=1}^n\lambda^*(E\cap A_k)
> $$

$n$ についての数学的帰納法で示します。$n=1$ では、両辺とも $\lambda^*(E\cap A_1)$ です。$n\ge2$ とし、重なりのない $n-1$ 個の可測集合では主張が成り立つとします。$U_n=\bigcup_{k=1}^nA_k$、$U_{n-1}=\bigcup_{k=1}^{n-1}A_k$ とおきます。$A_n$ についての条件の式を、$E$ を $E\cap U_n$ に替えて使うと、次のとおりです。

$$
\lambda^*(E\cap U_n)=\lambda^*\big((E\cap U_n)\cap A_n\big)+\lambda^*\big((E\cap U_n)\setminus A_n\big)
$$

右辺の2つの集合を書き直します。$A_n$ は $U_n$ に含まれるので、$(E\cap U_n)\cap A_n=E\cap A_n$ です。

$(E\cap U_n)\setminus A_n$ の要素は、$E$ に属し、$A_1,\dots,A_n$ のどれかに属し、$A_n$ に属さないので、$A_1,\dots,A_{n-1}$ のどれかに属し、$E\cap U_{n-1}$ に属します。逆に、$E\cap U_{n-1}$ の要素は、$k\le n-1$ となるある $A_k$ に属するので $U_n$ に属し、$A_k$ と $A_n$ には重なりがないので、$A_n$ に属しません。したがって、$(E\cap U_n)\setminus A_n=E\cap U_{n-1}$ です。

これらを代入すると、次のとおりです。

$$
\lambda^*(E\cap U_n)=\lambda^*(E\cap A_n)+\lambda^*(E\cap U_{n-1})
$$

$A_1,\dots,A_{n-1}$ にも重なりがないので、右辺の第2項に帰納法の仮定を使えます。使うと、次のとおりです。

$$
\lambda^*(E\cap U_n)=\lambda^*(E\cap A_n)+\sum_{k=1}^{n-1}\lambda^*(E\cap A_k)
$$

有限個の数は足す順序を変えてよいので、$\lambda^*(E\cap A_n)$ を和の最後の項にまとめると、$n$ 個の場合の主張の式になります。

$$
\lambda^*(E\cap U_n)=\sum_{k=1}^n\lambda^*(E\cap A_k)
$$

$E=[-1,1]$ とすると、$U_n$ と $A_k$ は $[-1,1]$ に含まれるので、$E\cap U_n=U_n$、$E\cap A_k=A_k$ となり、$\lambda^*(U_n)=\sum_{k=1}^n\lambda^*(A_k)$ です。重なりのない有限個の可測集合では、和集合の外測度が、各集合の外測度の和に等しくなります。

可測集合の列に進みます。

> $A_1,A_2,\dots$ が可測なら、和集合 $\bigcup_{k=1}^\infty A_k$ も可測である。さらに、$A_1,A_2,\dots$ に重なりがなければ、次の式が成り立つ。
>
> $$
> \lambda^*\Big(\bigcup_{k=1}^\infty A_k\Big)=\sum_{k=1}^\infty\lambda^*(A_k)
> $$

和集合を $A$ と書き、正の整数 $n$ について $U_n=\bigcup_{k=1}^nA_k$ とおきます。$U_n$ は、有限個の可測集合の和集合なので、可測です。まず、$A_1,A_2,\dots$ に重なりがない場合に、$A$ が可測であることと、和の式を示します。

$E\subseteq[-1,1]$ と正の整数 $n$ をとります。$U_n$ についての条件の式を $E$ に使います（次の式の1つ目の等号）。$A_1,\dots,A_n$ は可測で重なりがないので、重なりのない有限個の可測集合についての主張から、$\lambda^*(E\cap U_n)=\lambda^*\big(E\cap\bigcup_{k=1}^nA_k\big)=\sum_{k=1}^n\lambda^*(E\cap A_k)$ です。これを右辺の第1項に入れます（2つ目の等号）。

$$
\lambda^*(E)=\lambda^*(E\cap U_n)+\lambda^*(E\setminus U_n)=\sum_{k=1}^n\lambda^*(E\cap A_k)+\lambda^*(E\setminus U_n)
$$

$U_n$ は $A$ に含まれるので、$E$ の要素で $A$ に属さないものは、$U_n$ にも属さず、$E\setminus A$ は $E\setminus U_n$ に含まれます。単調性から $\lambda^*(E\setminus A)\le\lambda^*(E\setminus U_n)$ なので、右端の式の第2項を $\lambda^*(E\setminus A)$ に置き換えると、次の不等式になります。

$$
\lambda^*(E)\ge\sum_{k=1}^n\lambda^*(E\cap A_k)+\lambda^*(E\setminus A)
$$

[§3-a](#p16-3a) で示したとおり、外測度はいつも実数なので、$\lambda^*(E\setminus A)$ も実数です。両辺から $\lambda^*(E\setminus A)$ を引くと、次のとおりです。

$$
\sum_{k=1}^n\lambda^*(E\cap A_k)\le\lambda^*(E)-\lambda^*(E\setminus A)
$$

左辺は、$0$ 以上の実数を項とする数列 $\lambda^*(E\cap A_1),\lambda^*(E\cap A_2),\dots$ の部分和で、右辺は $n$ によらない実数です。[§2-c](#p16-2c) の性質2（どの部分和以上でもある実数があれば、和はその実数以下の実数）を、この右辺に使うと、和は実数で、次のとおりです。

$$
\sum_{k=1}^\infty\lambda^*(E\cap A_k)\le\lambda^*(E)-\lambda^*(E\setminus A)
$$

一方、$E\cap A$ は、集合の列 $E\cap A_1,E\cap A_2,\dots$ の和集合です。$E\cap A$ の要素は、$E$ に属し、ある $A_k$ に属するので、$E\cap A_k$ に属し、逆に、$E\cap A_k$ の要素は $E\cap A$ に属するからです。[§3-a](#p16-3a) の和集合の不等式（集合の列の和集合の外測度は、各集合の外測度の和以下）から、次が成り立ちます。

$$
\lambda^*(E\cap A)\le\sum_{k=1}^\infty\lambda^*(E\cap A_k)
$$

この不等式と前の不等式の両辺に $\lambda^*(E\setminus A)$ を足してつなぐと、次のとおりで、$A$ についての逆向きの不等式が成り立ちます。

$$
\lambda^*(E\cap A)+\lambda^*(E\setminus A)\le\sum_{k=1}^\infty\lambda^*(E\cap A_k)+\lambda^*(E\setminus A)\le\lambda^*(E)
$$

したがって、$A$ は可測です。和の式を示します。$A$ は $[-1,1]$ の部分集合なので、和を $\lambda^*(E)-\lambda^*(E\setminus A)$ 以下と押さえた不等式を、$E=A$ として使えます。$A_k$ は $A$ に含まれるので $A\cap A_k=A_k$ で、$A\setminus A$ は空集合なので外測度は $0$ です。そのため、次のとおりです。

$$
\sum_{k=1}^\infty\lambda^*(A_k)\le\lambda^*(A)-0=\lambda^*(A)
$$

逆向きの $\lambda^*(A)\le\sum_{k=1}^\infty\lambda^*(A_k)$ は、[§3-a](#p16-3a) の和集合の不等式そのものです。2つの向きの不等式から、和の式が成り立ちます。

一般の場合は、重なりのない列に直します。$B_1=A_1$ とし、$k\ge2$ では $B_k=A_k\setminus U_{k-1}$ とします。$B_k$ は、$A_k$ の要素のうち、$A_1,\dots,A_{k-1}$ のどれにも属さないものを集めた集合です。$A_k$ と $U_{k-1}$ は可測なので、差と共通部分についての主張から、$B_k$ は可測です。

$B_1,B_2,\dots$ には重なりがありません。$j<k$ とすると、$B_j$ は $A_j$ に含まれ、$A_j$ は $U_{k-1}$ に含まれますが、$B_k$ の要素は $U_{k-1}$ に属さないので、$B_j$ と $B_k$ に共通の要素はないからです。

$B_1,B_2,\dots$ の和集合は $A$ です。$B_k$ は $A_k$ に含まれるので、$B_1,B_2,\dots$ の和集合の要素は $A$ に属します。逆に、$A$ の要素 $t$ は、ある $A_{k_0}$ に属します。$1$ から $k_0$ までの整数 $k$ のうち、$t\in A_k$ となるもの（$k_0$ がそうです）の中で最も小さいものを $k_1$ とすると、$t$ は $A_{k_1}$ に属し、$k<k_1$ となる $A_k$ には属しません。そのため、$k_1=1$ なら $t\in A_1=B_1$ で、$k_1\ge2$ なら $t$ は $U_{k_1-1}$ に属さないので $t\in B_{k_1}$ です。

したがって、$A$ は、重なりのない可測集合の列 $B_1,B_2,\dots$ の和集合で、重なりがない場合に示したことから、可測です。

区間が可測であることを示すために、2つのことを用意します。1つ目は、2つの数列の和を、項ごとに足した数列の和と比べる性質です。

> $0$ 以上の実数を項とする数列 $p_1,p_2,\dots$、$q_1,q_2,\dots$、$w_1,w_2,\dots$ について、どの $k$ でも $p_k+q_k\le w_k$ で、$\sum_{k=1}^\infty w_k$ が実数なら、$\sum_{k=1}^\infty p_k$ と $\sum_{k=1}^\infty q_k$ は実数で、次の式が成り立つ。
>
> $$
> \sum_{k=1}^\infty p_k+\sum_{k=1}^\infty q_k\le\sum_{k=1}^\infty w_k
> $$

$\sum_{k=1}^\infty w_k$ を $W$ と書きます。正の整数 $N,M$ をとり、大きい方を $K$ とします。部分和の列は増加列なので、$\sum_{k=1}^Np_k\le\sum_{k=1}^Kp_k$、$\sum_{k=1}^Mq_k\le\sum_{k=1}^Kq_k$ です。有限個の数は足す順序を変えてよいので、右辺の2つの部分和の和は $\sum_{k=1}^K(p_k+q_k)$ で、仮定から $\sum_{k=1}^Kw_k$ 以下です。これは $W$ の部分和なので、性質1から $W$ 以下です。つなぐと、次のとおりです。

$$
\sum_{k=1}^Np_k+\sum_{k=1}^Mq_k\le\sum_{k=1}^K(p_k+q_k)\le\sum_{k=1}^Kw_k\le W
$$

$M$ を1つ決めると、どの $N$ でも $\sum_{k=1}^Np_k\le W-\sum_{k=1}^Mq_k$ です。右辺は $N$ によらない実数なので、性質2から、$\sum_{k=1}^\infty p_k$ は実数で、$W-\sum_{k=1}^Mq_k$ 以下です。

移項すると、どの $M$ でも $\sum_{k=1}^Mq_k\le W-\sum_{k=1}^\infty p_k$ です。右辺は $M$ によらない実数なので、性質2から、$\sum_{k=1}^\infty q_k$ は実数で、$W-\sum_{k=1}^\infty p_k$ 以下です。移項すると、示す式になります。

2つ目は、開区間と $[-1,1]$ の共通部分の外測度です。開区間は $[-1,1]$ からはみ出すことがあるので、$[-1,1]$ との共通部分をとってから、外測度を考えます。

> 実数 $u<v$ について、$\lambda^*\big((u,v)\cap[-1,1]\big)\le v-u$ である。

$I=(u,v)\cap[-1,1]$ とおきます。$I$ が空集合なら、外測度は $0$ で、$v-u$ より小さくなります。$I$ が空でないとし、$u$ と $-1$ の大きい方を $x$、$v$ と $1$ の小さい方を $y$ とします。$I$ の要素 $t$ は、$u<t$ と $-1\le t$ を満たすので $x\le t$ で、$t<v$ と $t\le1$ を満たすので $t\le y$ です。

$I$ には要素があるので $x\le y$ で、$-1\le x$、$y\le1$ です。$I$ は閉区間 $[x,y]$ に含まれます。[§3-b](#p16-3b) から、$x<y$ なら $\lambda^*([x,y])=y-x$ で、$x=y$ なら $[x,y]$ は1点の集合なので $\lambda^*([x,y])=0=y-x$ です。単調性から $\lambda^*(I)\le y-x$ です。$y\le v$、$x\ge u$ なので $y-x\le v-u$ で、主張が成り立ちます。

これで、区間が可測であることを示せます。

> $-1\le a<b\le1$ なら、閉区間 $[a,b]$、開区間 $(a,b)$、左端だけを含む区間 $[a,b)$、右端だけを含む区間 $(a,b]$ は、どれも可測である。

まず、$-1\le c\le1$ となる $c$ に対して、閉区間 $[-1,c]$ が可測であることを示します。$c$ を1つ決め、$E\subseteq[-1,1]$ をとります。$E$ の要素 $t$ は $-1\le t$ を満たすので、$t$ が $[-1,c]$ に属することは $t\le c$ と同じで、属さないことは $t>c$ と同じです。

$E$ を覆う開区間の列で、幅の和が実数のものを1つとり、$(u_1,v_1),(u_2,v_2),\dots$ と書きます（[§3-a](#p16-3a) で示したとおり、$\mathcal W(E)$ は空でないので、そのような列はあります）。正の整数 $k$ ごとに、$(u_k,v_k)\cap[-1,1]$ を $c$ で2つに分けた集合を、次のように定めます。

$$
G_k=\{\,t\in[-1,1]\mid u_k<t<v_k,\ t\le c\,\},\qquad H_k=\{\,t\in[-1,1]\mid u_k<t<v_k,\ t>c\,\}
$$

$G_k$ と $H_k$ の外測度の和が、$k$ 番目の開区間の幅 $v_k-u_k$ 以下であることを、$c$ の位置で3つの場合に分けて示します。

$c\le u_k$ の場合：$G_k$ の要素 $t$ があれば、$t>u_k\ge c$ と $t\le c$ を両方満たすことになるので、$G_k$ は空集合で、外測度は $0$ です。$H_k$ は $(u_k,v_k)\cap[-1,1]$ に含まれるので、単調性と、開区間と $[-1,1]$ の共通部分についての主張から、$\lambda^*(H_k)\le v_k-u_k$ です。

$v_k\le c$ の場合：$H_k$ の要素 $t$ があれば、$t<v_k\le c$ と $t>c$ を両方満たすことになるので、$H_k$ は空集合で、外測度は $0$ です。$G_k$ は $(u_k,v_k)\cap[-1,1]$ に含まれるので、単調性と、開区間と $[-1,1]$ の共通部分についての主張から、$\lambda^*(G_k)\le v_k-u_k$ です。

$u_k<c<v_k$ の場合：$H_k$ の要素 $t$ は $c<t<v_k$ を満たし、逆に、$c<t<v_k$ を満たす $[-1,1]$ の要素 $t$ は、$u_k<c<t$ なので $H_k$ に属します。そのため、$H_k=(c,v_k)\cap[-1,1]$ で、開区間と $[-1,1]$ の共通部分についての主張から、$\lambda^*(H_k)\le v_k-c$ です。

$G_k$ の要素 $t$ は、$t<c$ なら $(u_k,c)\cap[-1,1]$ に属し、$t=c$ なら $\{c\}$ に属します。$c\in[-1,1]$ なので、$\{c\}$ は $[-1,1]$ の部分集合で、外測度は $0$ です。単調性、2つの集合の和集合についての不等式、開区間と $[-1,1]$ の共通部分についての主張を順に使うと、次のとおりです。

$$
\lambda^*(G_k)\le\lambda^*\Big(\big((u_k,c)\cap[-1,1]\big)\cup\{c\}\Big)\le\lambda^*\big((u_k,c)\cap[-1,1]\big)+\lambda^*(\{c\})\le(c-u_k)+0
$$

2つを足すと、$\lambda^*(G_k)+\lambda^*(H_k)\le(c-u_k)+(v_k-c)=v_k-u_k$ です。前の2つの場合も、$\lambda^*(G_k)+\lambda^*(H_k)$ は、$0$ と、$v_k-u_k$ 以下の値の和なので、$v_k-u_k$ 以下です。そのため、どの場合も次が成り立ちます。

$$
\lambda^*(G_k)+\lambda^*(H_k)\le v_k-u_k
$$

次に、$E\cap[-1,c]$ の要素 $t$ は、ある $(u_k,v_k)$ に属し、$[-1,1]$ に属し、$t\le c$ を満たすので、$G_k$ に属します。そのため、$E\cap[-1,c]$ は $G_1,G_2,\dots$ の和集合に含まれます。$E\setminus[-1,c]$ の要素 $t$ は、ある $(u_k,v_k)$ に属し、$[-1,1]$ に属し、$t>c$ を満たすので、$H_k$ に属します。そのため、$E\setminus[-1,c]$ は $H_1,H_2,\dots$ の和集合に含まれます。単調性と、[§3-a](#p16-3a) の和集合の不等式（集合の列の和集合の外測度は、各集合の外測度の和以下）を順に使うと、次のとおりです。

$$
\lambda^*(E\cap[-1,c])\le\lambda^*\Big(\bigcup_{k=1}^\infty G_k\Big)\le\sum_{k=1}^\infty\lambda^*(G_k),\qquad\lambda^*(E\setminus[-1,c])\le\lambda^*\Big(\bigcup_{k=1}^\infty H_k\Big)\le\sum_{k=1}^\infty\lambda^*(H_k)
$$

用意した1つ目の性質（どの $k$ でも $p_k+q_k\le w_k$ で、$\sum_{k=1}^\infty w_k$ が実数なら、$\sum_{k=1}^\infty p_k+\sum_{k=1}^\infty q_k\le\sum_{k=1}^\infty w_k$）を、$p_k=\lambda^*(G_k)$、$q_k=\lambda^*(H_k)$、$w_k=v_k-u_k$ として使います。どれも $0$ 以上の実数で、$p_k+q_k\le w_k$ で、幅の和 $\sum_{k=1}^\infty(v_k-u_k)$ は実数のものをとったので、性質が使えます。前の2つの不等式を足してつなぐと、次のとおりです。

$$
\lambda^*(E\cap[-1,c])+\lambda^*(E\setminus[-1,c])\le\sum_{k=1}^\infty\lambda^*(G_k)+\sum_{k=1}^\infty\lambda^*(H_k)\le\sum_{k=1}^\infty(v_k-u_k)
$$

$E$ を覆う開区間の列で幅の和が実数のものは、どれもこうなるので、左辺は $\mathcal W(E)$ の下界です。下限はどの下界以上でもあるので、$\lambda^*(E)$ は左辺以上で、$[-1,c]$ についての逆向きの不等式が成り立ちます。したがって、$[-1,c]$ は可測です。

区間を、$[-1,c]$ の形の閉区間と1点の集合から、差と和集合で作ります。右端だけを含む区間 $(a,b]$ は、$[-1,b]\setminus[-1,a]$ です。$[-1,b]$ の要素 $t$ が $[-1,a]$ に属さないことは、$-1\le t$ なので $t>a$ と同じで、このとき $a<t\le b$ です。逆に、$a<t\le b$ なら、$-1\le a<t$ なので、$t$ は $[-1,b]$ に属し、$[-1,a]$ に属しません。2つの可測集合の差なので、$(a,b]$ は可測です。

残りの3つは、$(a,b]$ と端の点で書けます。$[a,b]=(a,b]\cup\{a\}$、$(a,b)=(a,b]\setminus\{b\}$、$[a,b)=[a,b]\setminus\{b\}$ です。1点だけからなる集合は外測度が $0$ なので可測で、可測集合の和集合と差は可測なので、3つとも可測です。

可測集合 $A$ の外測度を、$A$ の**ルベーグ測度**と呼び、$\lambda(A)$ と書きます。

$$
\lambda(A)=\lambda^*(A)\tag{XVI-0c}
$$

このルベーグ測度を集合の長さとします。[§3-b](#p16-3b) から、区間の長さはその幅です。[§1-b](#p16-1b) の二つの区間は重なりのない可測集合なので、その和集合の長さは $1+1=2$ です。一点だけの集合も可測で、長さは $0$ です。<a id="cite16-12"></a><sup>[＊12](#ref16-12)</sup>

区間で幅に一致し、重なりのない集合の列について加法的で、平行移動で変わらない長さを、実数直線のすべての部分集合に定めることは、選択公理のもとではできません。<a id="cite16-13"></a><sup>[＊13](#ref16-13)</sup>この既知の結果はここでは証明せず、以下の議論にも使いません。

ルベーグ測度の「測度」は、次の意味の一般的な言葉です。集合 $X$ の部分集合の集まりで、空集合を含み、補集合（$X$ から除いた差）をとる操作と、列の和集合をとる操作で閉じているもの（集まりに属する集合から、これらの操作で作った集合が、また集まりに属するもの）を、**完全加法族**（σ-加法族とも呼びます）といいます。完全加法族に属する集合に、$0$ 以上の実数か $\infty$ を割り当てる関数で、空集合には $0$ を割り当て、重なりのない列の和集合には、各集合に割り当てた値の和（値に $\infty$ があれば、和は $\infty$ とします）を割り当てるものを、**測度**といいます。<a id="cite16-14"></a><sup>[＊14](#ref16-14)</sup>この節で示したことから、$[-1,1]$ の可測集合の集まりは、$X=[-1,1]$ の完全加法族で、ルベーグ測度は、この完全加法族に属する集合に値を割り当てる測度です。

ここまでの主張に、例をはめます。区間の外測度は、[§3-b](#p16-3b) の主張から、区間の幅です。まず、可測集合を選ぶ条件では、$A=[-1,0]$、$E=\big[-\frac12,\frac12\big]$ とすると、$E\cap A=\big[-\frac12,0\big]$、$E\setminus A=\big(0,\frac12\big]$ です。外測度は $\frac12$ と $\frac12$ で、和は $1=\lambda^*(E)$ なので、この $E$ では、条件の式が成り立っています。一方の向きの不等号についての主張も、この $E$ では等号で成り立っています。

外測度が $0$ の集合の主張では、[§3-a](#p16-3a) の $Q_1$（$[-1,1]$ に入る有理数の集合）は、外測度が $0$ なので可測です。$E=[0,1]$ として条件の式を使うと、$E\cap Q_1$ は $Q_1$ に含まれるので外測度が $0$ で、次のとおりです。

$$
1=\lambda^*([0,1])=0+\lambda^*([0,1]\setminus Q_1)
$$

$[0,1]\setminus Q_1$ は、$[0,1]$ に入る無理数（有理数でない実数）の集合で、外測度は $1$ です。2つの実数の間には有理数があるので、この集合は、幅が正のどの区間も含みませんが、外測度は $[0,1]$ と同じ $1$ です。

補集合の主張では、$Q_1$ の補集合 $Q_1^c$、つまり $[-1,1]$ に入る無理数の集合は、可測です。

2つの集合の和集合の主張では、$A=[-1,0]$、$B=\big[0,\frac12\big]$、$E=\big[-\frac12,1\big]$ とします。証明の手順の集合は、$E\cap A=\big[-\frac12,0\big]$、$E\setminus A=(0,1]$、$(E\setminus A)\cap B=\big(0,\frac12\big]$、$(E\setminus A)\setminus B=\big(\frac12,1\big]$ で、外測度は $\frac12,1,\frac12,\frac12$ です。$\lambda^*(E)=\frac32$ を3つの項に分けた式は、$\frac32=\frac12+\frac12+\frac12$ となっています。

$A\cup B=\big[-1,\frac12\big]$ なので、$E\cap(A\cup B)=\big[-\frac12,\frac12\big]$ で、外測度は $1$ です。これは $\frac12+\frac12$ 以下です。$E\setminus(A\cup B)=\big(\frac12,1\big]$ は、$(E\setminus A)\setminus B$ と同じ集合です。

差と共通部分の主張では、$A=\big[-1,\frac12\big]$、$B=[0,1]$ とすると、$A^c=\big(\frac12,1\big]$、$A^c\cup B=[0,1]$ で、その補集合は $[-1,0)$ です。これは $A\setminus B=[-1,0)$ と一致します。また、$B^c=[-1,0)$ で、$A\setminus B^c=\big[0,\frac12\big]$ は $A\cap B$ と一致します。

重なりのない有限個の可測集合の主張では、$A_1=[-1,0)$、$A_2=\big[0,\frac12\big)$、$A_3=\big[\frac12,1\big]$、$E=\big[-\frac12,\frac34\big]$ とします。$E\cap A_1=\big[-\frac12,0\big)$、$E\cap A_2=\big[0,\frac12\big)$、$E\cap A_3=\big[\frac12,\frac34\big]$ の外測度は $\frac12,\frac12,\frac14$ で、和は $\frac54$ です。

$U_3=[-1,1]$ なので $E\cap U_3=E$ で、その外測度は $\frac34-\big(-\frac12\big)=\frac54$ です。帰納法の段の集合 $(E\cap U_3)\setminus A_3$ は $\big[-\frac12,\frac12\big)=E\cap U_2$ で、外測度は $1=\frac12+\frac12$ です。

$E=[-1,1]$ の場合として、$Q_1$ と $Q_1^c$ は重なりのない可測集合で、和集合は $[-1,1]$ なので、$2=\lambda^*(Q_1)+\lambda^*(Q_1^c)=0+\lambda^*(Q_1^c)$ です。$[-1,1]$ に入る無理数の集合の外測度は $2$ です。

可測集合の列の主張では、$k=1,2,\dots$ に対して $A_k=\big[0,1-\frac1{k+1}\big]$ とします。$A_1=\big[0,\frac12\big]$、$A_2=\big[0,\frac23\big]$、$A_3=\big[0,\frac34\big]$ のように、$k$ が大きいほど右端が大きく、$A_1\subseteq A_2\subseteq A_3\subseteq\cdots$ なので、$U_{k-1}=A_{k-1}$ です。そのため、$B_1=\big[0,\frac12\big]$ で、$k\ge2$ では $B_k=\big(1-\frac1k,1-\frac1{k+1}\big]$ です（$B_2=\big(\frac12,\frac23\big]$、$B_3=\big(\frac23,\frac34\big]$）。

和集合 $A$ は $[0,1)$ です。$A_k$ の要素は $0$ 以上 $1$ 未満です。逆に、$0\le t<1$ なら、アルキメデスの性質から $k>\frac1{1-t}$ となる正の整数 $k$ があり、$\frac1{k+1}<\frac1k<1-t$ なので $t<1-\frac1{k+1}$ で、$t\in A_k$ です。

外測度は、$\lambda^*(B_1)=\frac12$、$k\ge2$ で $\lambda^*(B_k)=\big(1-\frac1{k+1}\big)-\big(1-\frac1k\big)=\frac1k-\frac1{k+1}$ です。$N\ge2$ での部分和は、$\frac12+\big(\frac12-\frac13\big)+\big(\frac13-\frac14\big)+\cdots+\big(\frac1N-\frac1{N+1}\big)$ で、$-\frac13$ と $+\frac13$ のように、隣り合う括弧の項が打ち消し合うので、$1-\frac1{N+1}$ です。$B_1,B_2,\dots$ は重なりのない可測集合の列で、和集合は $A=[0,1)$ なので、主張の和の式から、和は $\lambda^*([0,1))=1$ で、部分和 $1-\frac1{N+1}$ はどれも $1$ 以下です。

項ごとに足した和と比べる性質では、$p_k=q_k=\frac1{2^{k+1}}$、$w_k=\frac1{2^k}$ とすると、$p_k+q_k=w_k$ です。[§3-a](#p16-3a) の最初の主張（$c\ge0$ に対して、$\sum_{k=1}^\infty\frac c{2^k}=c$）を $c=\frac12$ と $c=1$ で使うと、$\sum_{k=1}^\infty p_k=\sum_{k=1}^\infty q_k=\frac12$、$\sum_{k=1}^\infty w_k=1$ で、$\frac12+\frac12\le1$ が等号で成り立ちます。

開区間と $[-1,1]$ の共通部分の主張では、$u=\frac12$、$v=3$ とすると、$(u,v)\cap[-1,1]=\big(\frac12,1\big]$ で、$x=\frac12$、$y=1$ です。外測度は $\frac12$ で、$v-u=\frac52$ 以下です。

区間が可測であることの主張では、$c=0$、$E=\big[-\frac12,\frac12\big]$ とし、$E$ を覆う開区間の列の最初の3つを、$\big(\frac15,\frac35\big)$、$\big(-\frac35,-\frac15\big)$、$\big(-\frac3{10},\frac3{10}\big)$ とします。$E$ の要素 $t$ は、$t>\frac15$ なら1つ目に、$t<-\frac15$ なら2つ目に、$-\frac15\le t\le\frac15$ なら3つ目に属します。$k\ge4$ では、$k$ 番目を $\big(-\frac1{2^k},\frac1{2^k}\big)$ とします。

幅の和は実数です。$N\ge4$ のとき、4番目から $N$ 番目までの幅 $\frac2{2^k}$ の和は、$\sum_{k=1}^N\frac2{2^k}$ から $0$ 以上の3つの項を除いたものなので、$\sum_{k=1}^N\frac2{2^k}$ 以下です。[§3-a](#p16-3a) の最初の主張から $\sum_{k=1}^\infty\frac2{2^k}=2$ なので、性質1から、$\sum_{k=1}^N\frac2{2^k}$ は $2$ 以下です。そのため、$N\ge4$ の部分和は、$\frac25+\frac25+\frac35+2$ 以下です。$N\le3$ の部分和は、最初の3つの幅のうち $N$ 個の和なので、残りの $0$ 以上の幅を足した $\frac25+\frac25+\frac35$ 以下で、これも $\frac25+\frac25+\frac35+2$ 以下です。どの部分和もこの値以下なので、性質2から、幅の和は実数です。

$k=1$ では、$c=0\le\frac15=u_1$ なので、$G_1$ は空集合で、$H_1=\big(\frac15,\frac35\big)$ の外測度は $\frac25=v_1-u_1$ です。$k=2$ では、$v_2=-\frac15\le0=c$ なので、$H_2$ は空集合で、$G_2=\big(-\frac35,-\frac15\big)$ の外測度は $\frac25=v_2-u_2$ です。

$k=3$ では、$u_3<0<v_3$ なので、$G_3=\big(-\frac3{10},0\big]$、$H_3=\big(0,\frac3{10}\big)$ で、外測度の和は $\frac3{10}+\frac3{10}=\frac35=v_3-u_3$ です。$k\ge4$ でも $u_k<0<v_k$ で、$G_k=\big(-\frac1{2^k},0\big]$ と $H_k=\big(0,\frac1{2^k}\big)$ の外測度の和は、幅 $\frac2{2^k}$ に等しくなります。

$E\cap[-1,0]=\big[-\frac12,0\big]$ と $E\setminus[-1,0]=\big(0,\frac12\big]$ の外測度の和は $1$ です。この列の幅の和は、性質1から、最初の3つの幅の和 $\frac75$ 以上なので、$1$ はこの幅の和以下です。証明では、$E$ を覆う列で幅の和が実数のものは、どれもこうなることを示したので、$1$ は $\mathcal W(E)$ の下界で、$\lambda^*(E)\ge1$ です。実際、$\lambda^*(E)=1$ で、等号です。

区間を作る段では、$\big(0,\frac12\big]=\big[-1,\frac12\big]\setminus[-1,0]$、$\big[0,\frac12\big]=\big(0,\frac12\big]\cup\{0\}$、$\big(0,\frac12\big)=\big(0,\frac12\big]\setminus\big\{\frac12\big\}$、$\big[0,\frac12\big)=\big[0,\frac12\big]\setminus\big\{\frac12\big\}$ です。

ルベーグ測度では、たとえば $\lambda\big(\big[0,\frac12\big)\big)=\frac12$、$\lambda(Q_1)=0$、$\lambda(Q_1^c)=2$ です。

**出典**

出典に挙げる Mathlib は、定義や定理を記述した Lean の数学ライブラリです。本書では区間 $[-1,1]$ に話を絞り、積分や $L^2$ の性質を順に導きます。

<a id="ref16-11"></a>[＊11](#cite16-11)　Mathlib の [IsCaratheodory](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/OuterMeasure/Caratheodory.lean#L55-L60)。任意の集合を内側と外側に分けたときの外測度の等式です。

<a id="ref16-12"></a>[＊12](#cite16-12)　Mathlib の[区間の測度](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean#L79-L113)と[一点の測度](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean#L126)。[§3-a](#p16-3a) で一点について、[§3-b](#p16-3b) で区間について導いた値と照合しています。

<a id="ref16-13"></a>[＊13](#cite16-13)　原注　英語版 Wikipedia「[Non-measurable set](https://en.wikipedia.org/wiki/Non-measurable_set)」の Historical constructions と「[Vitali set](https://en.wikipedia.org/wiki/Vitali_set)」。選択公理のもとでの反例です。

<a id="ref16-14"></a>[＊14](#cite16-14)　Mathlib の [MeasurableSpace](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/MeasurableSpace/Defs.lean#L48-L59) と [Measure](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean#L78-L81)。可測集合の閉性と、重なりのない可測集合の列に対する加法性を参照。

<!-- 出典（可測集合とルベーグ測度）：カラテオドリの条件による可測集合の定義と、ルベーグ測度を可測集合の外測度とすること：英語版 Wikipedia "Lebesgue measure" の Carathéodory characterization の節（"A set E satisfies Carathéodory's criterion whenever, for every A⊆ℝn, we have: λ∗(A)=λ∗(A∩E)+λ∗(A∩E∁)."、"Sets E satisfying the Carathéodory criterion are said to be Lebesgue-measurable. The set of all such E forms a σ-algebra."、"The Lebesgue measure of such a set is defined as its Lebesgue outer measure:" λ(E)=λ∗(E)）。同じ記事の Construction of the Lebesgue measure の節は、差の形 λ∗(S)=λ∗(S∩A)+λ∗(S∖A) で書いている。同じ記事の Properties の節（"If A is Lebesgue-measurable, then so is its complement."、"Countable unions and intersections of Lebesgue-measurable sets are Lebesgue-measurable."、重なりのない可測集合の列の和集合は可測で、測度は各集合の測度の和になること）。条件の名前と、カラテオドリが最初に述べたこと：英語版 Wikipedia "Carathéodory's criterion"（"It was first formulated by Constantin Carathéodory."、"S is not required to be a measurable set."）、日本語版 Wikipedia「ルベーグ測度」（「カラテオドリの条件」）、日本語版 Wikipedia「コンスタンティン・カラテオドリ」（「ギリシアの数学者。測度論の研究で知られる。」）。外測度が 0 の集合は可測であること、可測集合の全体が σ-加法族をなし、外測度をそこに制限すると測度になること、可測性の証明では "≥" の向きだけを示せばよいこと：英語版 Wikipedia "Outer measure"（"Every subset A⊆X such that μ(A)=0 is μ-measurable."、"Given any outer measure μ on a set X, the collection of all μ-measurable subsets of X is a σ-algebra. The restriction of μ to this σ-algebra is a measure."、"So it is only necessary to prove the "≥" inequality."）。完全加法族の定義と名前：英語版 Wikipedia "σ-algebra"（全体を含み、補集合と可算個の和集合で閉じる）、日本語版 Wikipedia「完全加法族」（「空集合を元に持ち補演算と可算合併に関して閉じた集合の集合である」、別名「σ-加法族」）。測度の定義：英語版 Wikipedia "Measure (mathematics)"（"μ(∅)=0"、"Countable additivity (or σ-additivity): For all countable collections {Ek} of pairwise disjoint sets in Σ, μ(⋃Ek)=∑μ(Ek)"）、日本語版 Wikipedia「測度論」（「空集合の測度は 0 である。」、完全加法性）。重なりがないこと（互いに素）：英語版 Wikipedia "Disjoint sets"（"two sets are said to be disjoint sets if they have no element in common."、"A collection of two or more sets is called disjoint if any two distinct sets of the collection are disjoint."）、日本語版 Wikipedia「測度論」（「互いに素な集合」）。区間が可測であることの証明（覆う開区間を c で2つに分け、項ごとの和で押さえる）は、[-1,1] の部分集合に限るために、こちらで組んだもの。Claude が 2026-12-12 に確かめた。 -->

<a id="p16-5"></a>

## 5. 可測関数

[§1-b](#p16-1b) のように同じ値をとる点をまとめるには、その集合に長さが必要です。さらに、$f(t)=t^2$ のように値が無限にある場合には、[§8-a](#p16-8a) で値の範囲を細かく区切ります。そのときには、値が二つの数の間に入る点の集合にも長さが必要です。

どちらの場合も、値が一つの境目を超える点の集合から出発できます。この節では $[-1,1]$ 上の実数値関数 $f$ を考え、実数 $c$ に対して次のように書きます。

$$
\{f>c\}=\{\,t\in[-1,1]\mid f(t)>c\,\}
$$

不等号を $\ge$、$<$、$\le$ に替えた集合と、等号にした集合も、$\{f\ge c\}$、$\{f<c\}$、$\{f\le c\}$、$\{f=c\}$ と書きます。また、実数 $c,d$ について、$c<f(t)\le d$ となる $[-1,1]$ の点 $t$ をすべて集めた集合を、$\{c<f\le d\}$ と書きます。

どんな実数 $c$ についても $\{f>c\}$ が可測集合であるとき、$f$ を**可測関数**と呼びます。<a id="cite16-15"></a><sup>[＊15](#ref16-15)</sup>関数の和とスカラー倍は、これまでと同じく、各点の値の和と、各点の値に掛けたもので定めます。関数 $f,g$ の積 $fg$ は、各点で値の積 $f(t)g(t)$ をとった関数です。$f$ の2乗 $f^2$ は $ff$ で、絶対値 $|f|$ は、各点で値の絶対値 $|f(t)|$ をとった関数です。

次に、可測集合の列の共通部分を考えます。集合の列 $A_1,A_2,\dots$ のすべてに属する要素をすべて集めた集合を、列の**共通部分**と呼び、$\bigcap_{k=1}^\infty A_k$ と書きます（2つの集合の共通部分 $A\cap B$ を、列に広げたものです）。

> $A_1,A_2,\dots$ が可測なら、共通部分 $\bigcap_{k=1}^\infty A_k$ も可測である。

補集合と和集合で書き直します。$[-1,1]$ の要素 $t$ について、$t$ が $A_k$ に属さないことは、$t$ が $A_k^c$ に属することと同じです。そのため、$t$ がすべての $A_k$ に属することは、$t$ がどの $A_k^c$ にも属さないこと、つまり、$t$ が和集合 $\bigcup_{k=1}^\infty A_k^c$ に属さないことと同じです。各 $A_k$ は $[-1,1]$ の部分集合なので、共通部分の要素も $[-1,1]$ の要素で、次の式が成り立ちます。

$$
\bigcap_{k=1}^\infty A_k=\Big(\bigcup_{k=1}^\infty A_k^c\Big)^c
$$

[§4](#p16-4) の主張から、補集合 $A_k^c$ は可測で、可測集合の列の和集合は可測で、その補集合も可測です。したがって、共通部分は可測です。

ここから、可測関数についての4つの主張を、順に示します。1つ目は、値の条件を替えた集合についての主張です。

> $f$ が可測関数なら、どんな実数 $c,d$ についても、$\{f\le c\}$、$\{f\ge c\}$、$\{f<c\}$、$\{f=c\}$、$\{c<f\le d\}$ は可測集合である。

$[-1,1]$ の点 $t$ で $f(t)\le c$ となることは、$f(t)>c$ とならないことと同じなので、$\{f\le c\}=\{f>c\}^c$ です。$\{f>c\}$ は可測なので、[§4](#p16-4) の補集合の主張（可測集合の補集合は可測）から、$\{f\le c\}$ は可測です。

$\{f\ge c\}$ は、正の整数 $m$ ごとに $\big\{f>c-\frac1m\big\}$ をとった列の共通部分です。

$$
\{f\ge c\}=\bigcap_{m=1}^\infty\Big\{f>c-\frac1m\Big\}\tag{XVI-0d}
$$

$f(t)\ge c$ なら、どの正の整数 $m$ でも $f(t)\ge c>c-\frac1m$ なので、$t$ は右辺に属します。逆に、$f(t)<c$ なら、$c-f(t)>0$ です。[§2-a](#p16-2a) のアルキメデスの性質から、$\frac1{c-f(t)}$ より大きい整数 $m$ があります。$\frac1{c-f(t)}>0$ なので $m$ は正の整数で、$m\big(c-f(t)\big)>1$ から $\frac1m<c-f(t)$、つまり $f(t)<c-\frac1m$ です。そのため、$t$ は $\big\{f>c-\frac1m\big\}$ に属さず、右辺に属しません。$f$ は可測関数なので、各 $\big\{f>c-\frac1m\big\}$ は可測で、列の共通部分の主張から、$\{f\ge c\}$ は可測です。

$f(t)<c$ となることは、$f(t)\ge c$ とならないことと同じなので、$\{f<c\}=\{f\ge c\}^c$ で、補集合の主張から可測です。$f(t)=c$ となることは、$f(t)\ge c$ と $f(t)\le c$ が両方成り立つことと同じなので、$\{f=c\}=\{f\ge c\}\cap\{f\le c\}$ で、2つの可測集合の共通部分なので可測です。$c<f(t)\le d$ となることは、$f(t)>c$ と $f(t)\le d$ が両方成り立つことと同じなので、$\{c<f\le d\}=\{f>c\}\cap\{f\le d\}$ で、可測です。

2つ目は、定数関数と連続関数についての主張です。

> 定数関数（$[-1,1]$ のすべての点で同じ値をとる関数）と、$C([-1,1];\mathbb R)$ の関数（$[-1,1]$ で定義された実数値の連続関数）は、可測関数である。

値 $a$ の定数関数では、実数 $c$ について、$a>c$ なら、すべての点で値が $c$ より大きいので、値が $c$ より大きい点の集合は $[-1,1]$ です。$a\le c$ なら、そのような点はないので、空集合です。[§4](#p16-4) で示したとおり、$[-1,1]$ と空集合は可測なので、定数関数は可測関数です。

連続関数に進む前に、(XV-3) の $\chi_k(t)=t^k$ の $k=1$ の関数 $\chi_1(t)=t$ が可測関数であることを、直接確かめます。連続関数の証明で、区間を可測集合として扱うのに使います。実数 $c$ について、$\{\chi_1>c\}$ は、$t>c$ となる $[-1,1]$ の点 $t$ の集合です。$c<-1$ なら、$[-1,1]$ のすべての点が $t\ge-1>c$ を満たすので、$[-1,1]$ です。$-1\le c<1$ なら、右端だけを含む区間 $(c,1]$ で、[§4](#p16-4) の区間についての主張（$a=c$、$b=1$ とした場合）から、可測です。$c\ge1$ なら、$t\le1\le c$ なので、空集合です。どの場合も可測なので、$\chi_1$ は可測関数です。

このことから、実数 $p<q$ について、$(p,q)\cap[-1,1]$ は可測です。$[-1,1]$ の点 $t$ が $(p,q)$ に属することは、$\chi_1(t)=t$ が $p$ より大きく $q$ より小さいことなので、$(p,q)\cap[-1,1]=\{\chi_1>p\}\cap\{\chi_1<q\}$ です。$\{\chi_1>p\}$ は可測で、$\{\chi_1<q\}$ は1つ目の主張から可測なので、2つの可測集合の共通部分として、可測です。

ここから、$h\in C([-1,1];\mathbb R)$ と実数 $c$ をとり、$U=\{h>c\}$ とおきます。まず、$U$ のどの点のまわりにも、$U$ に含まれる区間があることを示します。$t_0\in U$ とすると、$h(t_0)-c>0$ です。連続であることの定義（どんな正の数を与えても、$t_0$ との距離がある正の数より小さい $[-1,1]$ の点 $t$ では、$h(t)$ と $h(t_0)$ の差の絶対値が、与えた数より小さくなること）を、与える数を $h(t_0)-c$ として使います。

すると、ある $\delta>0$ があり、$|t-t_0|<\delta$ を満たす $[-1,1]$ の点 $t$ では、$|h(t)-h(t_0)|<h(t_0)-c$ です。このとき、$h(t)-h(t_0)>-\big(h(t_0)-c\big)$ なので、$h(t_0)$ を移項して、$h(t)>h(t_0)-\big(h(t_0)-c\big)=c$ で、$t$ は $U$ に属します。

[§2-b](#p16-2b) の最初の主張（実数 $a<b$ に対して、$a<r<b$ となる有理数 $r$ がある）から、$t_0-\delta<p<t_0$ となる有理数 $p$ と、$t_0<q<t_0+\delta$ となる有理数 $q$ があります。$(p,q)\cap[-1,1]$ の要素 $t$ は、$t_0-\delta<p<t<q<t_0+\delta$ を満たすので $|t-t_0|<\delta$ で、前の段落で示したとおり、$U$ に属します。したがって、$U$ のどの点 $t_0$ についても、$p<t_0<q$ と $(p,q)\cap[-1,1]\subseteq U$ を満たす有理数 $p,q$ があります。

次に、このような区間を、列に集めます。[§2-b](#p16-2b) で示したとおり、有理数の集合 $\mathbb Q$ は列に並べられ、正の整数の組 $(k,l)$ は、どの組もちょうど1回ずつ出てくる列に並べられます。有理数の列を $r_1,r_2,\dots$、組の列を $(k_1,l_1),(k_2,l_2),\dots$ とし、正の整数 $i$ について、$p_i=r_{k_i}$、$q_i=r_{l_i}$ とおきます。$p_i<q_i$ と $(p_i,q_i)\cap[-1,1]\subseteq U$ が両方成り立つとき、$C_i=(p_i,q_i)\cap[-1,1]$ とし、そうでないとき、$C_i=\emptyset$ とします。$\chi_1$ を使って、実数 $p<q$ について示したとおり、$(p_i,q_i)\cap[-1,1]$ は可測で、空集合も可測なので、どの $C_i$ も可測です。

$U=\bigcup_{i=1}^\infty C_i$ を示します。どの $C_i$ も $U$ に含まれるので、和集合は $U$ に含まれます。逆に、$t_0\in U$ とすると、$p<t_0<q$ と $(p,q)\cap[-1,1]\subseteq U$ を満たす有理数 $p,q$ があります。有理数の列にはどの有理数も出てくるので、$p=r_k$、$q=r_l$ となる正の整数 $k,l$ があり、組 $(k,l)$ は組の列に出てくるので、$(k,l)=(k_i,l_i)$ となる $i$ があります。この $i$ では、$p_i=p<q=q_i$ で、$(p_i,q_i)\cap[-1,1]\subseteq U$ なので、$C_i=(p,q)\cap[-1,1]$ で、$t_0$ は $C_i$ に属します。そのため、$t_0$ は和集合に属します。

[§4](#p16-4) の主張から、可測集合の列の和集合は可測なので、$U=\{h>c\}$ は可測です。$c$ はどの実数でもよいので、$h$ は可測関数です。

3つ目は、可測関数から作った関数についての主張です。

> $f,g$ が可測関数で、$a$ が実数なら、$af$、$f+g$、$|f|$、$f^2$、$fg$ は可測関数である。

スカラー倍、和、絶対値、2乗では、実数 $c$ を1つとり、値が $c$ より大きい点の集合が可測であることを示します。$c$ はどの実数でもよいので、それで可測関数であることが示せます。積は、それらを組み合わせて示します。

スカラー倍 $af$ では、$a>0$ なら、$af(t)>c$ は、両辺を $a$ で割った $f(t)>\frac ca$ と同じなので、$\{af>c\}=\big\{f>\frac ca\big\}$ で、可測です。$a<0$ なら、負の数で割ると不等号の向きが変わるので、$af(t)>c$ は $f(t)<\frac ca$ と同じで、$\{af>c\}=\big\{f<\frac ca\big\}$ は、1つ目の主張から可測です。$a=0$ なら、$af$ はどの点でも値が $0$ なので、$\{af>c\}$ は、$c<0$ なら $[-1,1]$、$c\ge0$ なら空集合で、可測です。

和 $f+g$ では、連続関数の証明と同じ有理数の列 $r_1,r_2,\dots$ を使って、次の式を示します。

$$
\{f+g>c\}=\bigcup_{j=1}^\infty\Big(\{f>r_j\}\cap\{g>c-r_j\}\Big)
$$

右辺の集合の要素 $t$ では、ある $j$ で $f(t)>r_j$ と $g(t)>c-r_j$ が成り立つので、辺ごとに足すと $f(t)+g(t)>c$ です。逆に、$f(t)+g(t)>c$ なら、$g(t)$ を移項して $c-g(t)<f(t)$ です。[§2-b](#p16-2b) の最初の主張から、$c-g(t)<r<f(t)$ となる有理数 $r$ があり、有理数の列には $r$ が出てくるので、$r=r_j$ となる $j$ があります。この $j$ で $f(t)>r_j$ で、$c-g(t)<r_j$ を移項して $g(t)>c-r_j$ なので、$t$ は右辺の集合に属します。$f,g$ は可測関数なので、$\{f>r_j\}$ と $\{g>c-r_j\}$ は可測で、その共通部分も可測です。可測集合の列の和集合なので、$\{f+g>c\}$ は可測です。

絶対値 $|f|$ では、$c<0$ なら、どの点でも $|f(t)|\ge0>c$ なので、$\{|f|>c\}=[-1,1]$ で、可測です。$c\ge0$ なら、$|f(t)|>c$ は、$f(t)>c$ または $f(t)<-c$ と同じなので、$\{|f|>c\}=\{f>c\}\cup\{f<-c\}$ です。$\{f<-c\}$ は1つ目の主張から可測なので、2つの可測集合の和集合として、可測です。

2乗 $f^2$ では、$c<0$ なら、どの点でも $f(t)^2\ge0>c$ なので、$\{f^2>c\}=[-1,1]$ で、可測です。$c\ge0$ なら、$c=(\sqrt c)^2$、$f(t)^2=|f(t)|^2$ です。$0$ 以上の数どうしでは、2乗の大小ともとの数の大小は同じなので、$f(t)^2>c$、つまり $|f(t)|^2>(\sqrt c)^2$ は、$|f(t)|>\sqrt c$ と同じです。そのため、$\{f^2>c\}=\{|f|>\sqrt c\}$ で、前の段落で示したとおり $|f|$ は可測関数なので、可測です。

積 $fg$ は、和と2乗で書き直します。各点 $t$ で、2つの2乗をそれぞれ展開します（1つ目の等号）。後ろの括弧を外すと、括弧の中の各項の符号が変わります（2つ目の等号）。$f(t)^2$ と $-f(t)^2$、$g(t)^2$ と $-g(t)^2$ が打ち消し合い、$2f(t)g(t)$ が2つ残ります（3つ目の等号）。残った2つを足します（4つ目の等号）。

$$
\begin{aligned}
\big(f(t)+g(t)\big)^2-\big(f(t)-g(t)\big)^2&=\big(f(t)^2+2f(t)g(t)+g(t)^2\big)-\big(f(t)^2-2f(t)g(t)+g(t)^2\big)\\
&=f(t)^2+2f(t)g(t)+g(t)^2-f(t)^2+2f(t)g(t)-g(t)^2\\
&=2f(t)g(t)+2f(t)g(t)\\
&=4f(t)g(t)
\end{aligned}
$$

この式を使って、$f(t)g(t)$ を2乗で書きます。1つ目の等号では、$\frac14\cdot4=1$ なので、$f(t)g(t)$ を $\frac14\cdot4f(t)g(t)$ と書きます。2つ目の等号では、$4f(t)g(t)$ を、それに等しい展開の式の左辺に置き換えます。3つ目の等号では、$\frac14$ を括弧の中の2つの項に掛けます。

$$
f(t)g(t)=\frac14\cdot4f(t)g(t)=\frac14\Big(\big(f(t)+g(t)\big)^2-\big(f(t)-g(t)\big)^2\Big)=\frac14\big(f(t)+g(t)\big)^2-\frac14\big(f(t)-g(t)\big)^2
$$

各点でこの式が成り立ち、$\frac14\big(f(t)-g(t)\big)^2$ を引くことは、それに $-1$ を掛けたもの $\big(-\frac14\big)\big(f(t)-g(t)\big)^2$ を足すことと同じなので、関数として $fg=\frac14(f+g)^2+\big(-\frac14\big)(f-g)^2$ です。

$f-g=f+(-1)g$ は、スカラー倍と和なので可測関数です。$f+g$ と $f-g$ の2乗、そのスカラー倍、その和も、ここまでで示したことから可測関数なので、$fg$ は可測関数です。

4つ目は、関数の列の極限についての主張です。数列が収束することは、[§2-a](#p16-2a) で、次のように定めました。数列 $a_1,a_2,\dots$ と実数 $\alpha$ について、どんな $\varepsilon>0$ に対しても、ある正の整数 $N$ があり、$k\ge N$ を満たすどの整数 $k$ でも $|a_k-\alpha|<\varepsilon$ となるとき、数列は $\alpha$ に収束するといい、$\alpha$ を極限と呼びます。

> 可測関数の列 $f_1,f_2,\dots$ について、$[-1,1]$ のどの点 $t$ でも、数列 $f_1(t),f_2(t),\dots$ が収束するとし、その極限を $f(t)$ とする。このとき、関数 $f$ は可測関数である。

実数 $c$ をとります。正の整数 $m,N$ について、$\big\{f_N>c+\frac1m\big\},\big\{f_{N+1}>c+\frac1m\big\},\dots$ の共通部分を、$B_{m,N}$ と書きます。

$$
B_{m,N}=\bigcap_{n=N}^\infty\Big\{f_n>c+\frac1m\Big\}\tag{XVI-0e}
$$

$B_{m,N}$ は、$n\ge N$ を満たすすべての整数 $n$ で $f_n(t)>c+\frac1m$ となる $[-1,1]$ の点 $t$ の集合です。各 $f_n$ は可測関数なので、列の共通部分の主張から、$B_{m,N}$ は可測です。次の式を示します。

$$
\{f>c\}=\bigcup_{m=1}^\infty\bigcup_{N=1}^\infty B_{m,N}\tag{XVI-0f}
$$

まず、$f(t)>c$ とします。アルキメデスの性質から、$\frac2{f(t)-c}$ より大きい整数 $m$ があります。$\frac2{f(t)-c}>0$ なので $m$ は正の整数で、$m\big(f(t)-c\big)>2$ から $\frac2m<f(t)-c$ です。数列 $f_1(t),f_2(t),\dots$ は $f(t)$ に収束するので、$\varepsilon=\frac1m$ に対して、ある正の整数 $N$ があり、$n\ge N$ なら $|f_n(t)-f(t)|<\frac1m$ です。このとき、$f_n(t)>f(t)-\frac1m$ で、$f(t)>c+\frac2m$ なので、$f_n(t)>c+\frac2m-\frac1m=c+\frac1m$ です。そのため、$t$ は $B_{m,N}$ に属し、右辺に属します。

逆に、$t$ がある $B_{m,N}$ に属するとし、$f(t)\ge c+\frac1m$ を示します。$f(t)<c+\frac1m$ だとすると、$\varepsilon=c+\frac1m-f(t)>0$ です。収束の定義から、ある正の整数 $N'$ があり、$n\ge N'$ なら $|f_n(t)-f(t)|<\varepsilon$ です。$n$ を $N$ と $N'$ の大きい方にとると、$f_n(t)<f(t)+\varepsilon=c+\frac1m$ ですが、$n\ge N$ なので $f_n(t)>c+\frac1m$ でもあり、矛盾です。したがって、$f(t)\ge c+\frac1m>c$ で、$t$ は $\{f>c\}$ に属します。

正の整数 $m$ ごとに、$B_{m,1},B_{m,2},\dots$ の和集合 $\bigcup_{N=1}^\infty B_{m,N}$ は、可測集合の列の和集合なので可測です。その $m=1,2,\dots$ についての和集合も、可測集合の列の和集合なので可測で、それが $\{f>c\}$ です。$c$ はどの実数でもよいので、$f$ は可測関数です。

ここまでの主張に、例をはめます。まず、列の共通部分では、正の整数 $k$ について $A_k=\big[0,\frac1k\big]$ とすると、どれも区間なので可測で、共通部分は $\{0\}$ です。$0$ はすべての $A_k$ に属します。$t>0$ なら、アルキメデスの性質から $k>\frac1t$ となる正の整数 $k$ があり、$\frac1k<t$ なので、$t$ は $A_k$ に属しません。$t<0$ なら、どの $A_k$ にも属しません。補集合で書き直すと、$A_k^c=[-1,0)\cup\big(\frac1k,1\big]$（$k=1$ では、$1<t\le1$ となる $t$ はないので、$\big(\frac1k,1\big]$ の部分は空集合です）、$\bigcup_{k=1}^\infty A_k^c=[-1,0)\cup(0,1]$ で、その補集合は $\{0\}$ です。

可測関数の定義と、値の条件を替えた集合の主張では、(XV-27) の符号関数を使います。

$$
\operatorname{sgn}(t)=\begin{cases}-1&(-1\le t<0)\\ 0&(t=0)\\ 1&(0<t\le1)\end{cases}\qquad\text{(XV-27) の再掲}
$$

$\operatorname{sgn}$ の値が $c$ より大きい点の集合は、$c$ の範囲ごとに、次のとおりです。

$$
\{\operatorname{sgn}>c\}=\begin{cases}[-1,1]&(c<-1)\\ [0,1]&(-1\le c<0)\\ (0,1]&(0\le c<1)\\ \emptyset&(c\ge1)\end{cases}
$$

どれも可測なので、$\operatorname{sgn}$ は可測関数です。$\operatorname{sgn}$ は $t=0$ で連続ではない（連続であることの定義で与える数を $\frac12$ とすると、どんな正の数 $\delta$ をとっても、$0<t<\delta$ を満たす $(0,1]$ の点 $t$（たとえば、$\delta$ と $1$ の小さい方の半分）では $|\operatorname{sgn}(t)-\operatorname{sgn}(0)|=1$ で、$\frac12$ より小さくならない）ので、連続でない関数にも可測関数があります。

値の条件を替えた集合では、$\{\operatorname{sgn}\le0\}=(0,1]^c=[-1,0]$ です。どの正の整数 $m$ でも $-1\le-\frac1m<0$ なので $\big\{\operatorname{sgn}>-\frac1m\big\}=[0,1]$ で、その共通部分 $\{\operatorname{sgn}\ge0\}$ は $[0,1]$ です。$\{\operatorname{sgn}=0\}=[0,1]\cap[-1,0]=\{0\}$、$\{0<\operatorname{sgn}\le1\}=(0,1]\cap[-1,1]=(0,1]$ です。

定数関数と連続関数の主張では、$\{\chi_1>\frac12\}=\big(\frac12,1\big]$ です。$(p,q)\cap[-1,1]$ を $\chi_1$ の集合で書く段で、$p=-2$、$q=0$ とすると、$(-2,0)\cap[-1,1]=\{\chi_1>-2\}\cap\{\chi_1<0\}=[-1,1]\cap[-1,0)=[-1,0)$ です。

連続関数 $h(t)=t^2$（$h=\chi_2$ です。$\chi_k$ を定めた所で、微分できるので連続、と述べました）と $c=\frac14$ では、$U=\big[-1,-\frac12\big)\cup\big(\frac12,1\big]$ です。$t_0=\frac34$ とすると、$h(t_0)-c=\frac9{16}-\frac4{16}=\frac5{16}$ です。

$\delta=\frac18$ とすると、$|t-\frac34|<\frac18$ を満たす $[-1,1]$ の点 $t$ は $\frac58<t<\frac78$ を満たし、どれも正の数なので、2乗しても大小は変わらず、$\frac{25}{64}<t^2<\frac{49}{64}$ です。$h(t_0)=\frac{36}{64}$ を引くと、$-\frac{11}{64}<h(t)-h(t_0)<\frac{13}{64}$ で、$\frac{11}{64}<\frac{13}{64}$ なので、$|h(t)-h(t_0)|<\frac{13}{64}<\frac{20}{64}=\frac5{16}$ です。このとき、$h(t)-h(t_0)>-\frac5{16}$ から、$h(t)>\frac{36}{64}-\frac{20}{64}=\frac{16}{64}=\frac14$ で、$t$ は $U$ に属します。

$\frac58<\frac23<\frac34$ と $\frac34<\frac45<\frac78$ から、$p=\frac23$、$q=\frac45$ がとれます。$\big(\frac23,\frac45\big)$ の点 $t$ は $\frac58<\frac23<t<\frac45<\frac78$ を満たすので $|t-\frac34|<\frac18$ で、前の段落で確かめたとおり、$U$ に属します。

組の列に集める段では、$p=\frac23$、$q=\frac45$ が有理数の列のどこに出てくるかを、[§2-b](#p16-2b) の並べ方で求めます。そこで示したとおり、組 $(k,l)$ は、$n=k+l$ として $T_n+k$ 番目に来ます（$T_n=\frac{(n-2)(n-1)}2$）。有理数の列では、正の整数 $m$ について、$m$ 番目の組 $(k_m,l_m)$ から、正の有理数の項 $r_{2m}=\frac{k_m}{l_m}$ を作りました（ほかの項は、$r_1=0$ と $r_{2m+1}=-\frac{k_m}{l_m}$ です）。

組 $(2,3)$ は $T_5+2=6+2=8$ 番目なので、$r_{16}=\frac23$ です。組 $(4,5)$ は $T_9+4=28+4=32$ 番目なので、$r_{64}=\frac45$ です。

組 $(16,64)$ は $T_{80}+16=3081+16=3097$ 番目なので、$i=3097$ では、$p_i=r_{16}=\frac23$、$q_i=r_{64}=\frac45$ です。$p_i<q_i$ で、$\big(\frac23,\frac45\big)\cap[-1,1]=\big(\frac23,\frac45\big)$ は、$p=\frac23$、$q=\frac45$ をとった段落で確かめたとおり $U$ に含まれるので、$C_{3097}=\big(\frac23,\frac45\big)$ で、$t_0=\frac34$ はこれに属します。

可測関数から作った関数の主張では、$c=1$ のとき $\{(-2)\operatorname{sgn}>1\}=\big\{\operatorname{sgn}<-\frac12\big\}=[-1,0)$ です。和 $\chi_1+\operatorname{sgn}$ と $c=\frac12$ では、$t>0$ なら $t+1>\frac12$、$t=0$ なら値は $0$、$t<0$ なら $t-1<-1$ なので、$\{\chi_1+\operatorname{sgn}>\frac12\}=(0,1]$ です。有理数の列は $r_1=0$ から始まるので、$j=1$ の項は $\{\chi_1>0\}\cap\{\operatorname{sgn}>\frac12\}=(0,1]\cap(0,1]=(0,1]$ で、和集合のどの項も $\{\chi_1+\operatorname{sgn}>\frac12\}$ に含まれるので、和集合は $(0,1]$ です。

絶対値では、$\{|\chi_1|>\frac12\}=\big\{\chi_1>\frac12\big\}\cup\big\{\chi_1<-\frac12\big\}=\big(\frac12,1\big]\cup\big[-1,-\frac12\big)$ です。2乗では、$c=\frac12$ として、2乗の段の式を使い（1つ目の等号）、絶対値の段の式を $c=\sqrt{\frac12}$ で使います（2つ目の等号）。最後に、$\operatorname{sgn}$ の値は $-1,0,1$ のどれかで、$0<\sqrt{\frac12}<1$ なので、$\sqrt{\frac12}$ より大きい値は $1$ だけ、$-\sqrt{\frac12}$ より小さい値は $-1$ だけであることを使います（3つ目の等号）。

$$
\Big\{\operatorname{sgn}^2>\frac12\Big\}=\Big\{|\operatorname{sgn}|>\sqrt{\tfrac12}\Big\}=\Big\{\operatorname{sgn}>\sqrt{\tfrac12}\Big\}\cup\Big\{\operatorname{sgn}<-\sqrt{\tfrac12}\Big\}=(0,1]\cup[-1,0)
$$

これは [§1-b](#p16-1b) の表で $\operatorname{sgn}(t)^2$ が $1$ をとる点の集合です。

積 $\chi_1\operatorname{sgn}$ を和と2乗で書いた式を、$t=-\frac12$ で確かめます。$\chi_1\big(-\frac12\big)+\operatorname{sgn}\big(-\frac12\big)=-\frac32$、$\chi_1\big(-\frac12\big)-\operatorname{sgn}\big(-\frac12\big)=\frac12$ なので、次のとおりです。

$$
\frac14\Big(-\frac32\Big)^2-\frac14\Big(\frac12\Big)^2=\frac14\cdot\frac94-\frac14\cdot\frac14=\frac9{16}-\frac1{16}=\frac12
$$

これは、$\chi_1\big(-\frac12\big)\operatorname{sgn}\big(-\frac12\big)=\big(-\frac12\big)(-1)=\frac12$ と一致します。

列の極限の主張では、(XV-26) の連続関数の列を使います。

$$
f_j(t)=\begin{cases}-1&(-1\le t\le-\frac1j)\\ jt&(-\frac1j<t<\frac1j)\\ 1&(\frac1j\le t\le1)\end{cases}\qquad\text{(XV-26) の再掲}
$$

各 $f_j$ は連続なので、2つ目の主張から可測関数です。$t=0$ ではどの $j$ でも $f_j(0)=0=\operatorname{sgn}(0)$ です。$t>0$ では、アルキメデスの性質から $N>\frac1t$ となる正の整数 $N$ があり、$j\ge N$ なら $\frac1j<t$ なので $f_j(t)=1=\operatorname{sgn}(t)$ です。$t<0$ でも、$N>-\frac1t$ となる $N$ をとると、$j\ge N$ なら $\frac1j<-t$、つまり $t<-\frac1j$ なので、$f_j(t)=-1=\operatorname{sgn}(t)$ です。

どの点 $t$ でも、ある $N$ から先のすべての $j$ で $|f_j(t)-\operatorname{sgn}(t)|=0$ なので、どんな $\varepsilon>0$ に対しても、収束の定義の $N$ として、この $N$ がとれます。そのため、どの点でも $f_j(t)$ は $\operatorname{sgn}(t)$ に収束し、主張から $\operatorname{sgn}$ は可測関数で、直接求めた結果と合います。

主張の $f_n$ は、この $f_j$ の $j$ を $n$ と書いたもので、極限 $f$ は $\operatorname{sgn}$ です。$c=\frac12$ で、主張の証明の右辺の集合を求めます。正の整数 $m$ について、$c+\frac1m=\frac12+\frac1m$ です。$m=1,2$ では $\frac12+\frac1m\ge1$ で、$f_n$ の値は $1$ 以下なので、$\big\{f_n>\frac12+\frac1m\big\}$ は空集合で、$B_{m,N}$ も空集合です。

$m\ge3$ では、$\beta=\frac12+\frac1m$ とおくと、$\frac12<\beta\le\frac56<1$ です。$t\le0$ では $f_n(t)\le0<\beta$ なので、$f_n(t)>\beta$ となるのは、$t>0$ のうち、$\frac1n\le t$ のとき（値は $1$）と、$\frac\beta n<t<\frac1n$ のとき（値 $nt$ が $\beta$ より大きい）です。$\beta<1$ から $\frac\beta n<\frac1n$ なので、2つを合わせて、$\{f_n>\beta\}=\big(\frac\beta n,1\big]$ です。

$n\ge N$ では $\frac\beta n\le\frac\beta N$ なので、$\big(\frac\beta n,1\big]$ は $\big(\frac\beta N,1\big]$ を含みます。$n=N$ の区間が $\big(\frac\beta N,1\big]$ なので、共通部分 $B_{m,N}$ は $\big(\frac\beta N,1\big]$ です。

どの $B_{m,N}$ も $(0,1]$ に含まれます。また、$(0,1]$ の点 $t$ では、アルキメデスの性質から $N>\frac\beta t$ となる正の整数 $N$ があり、$\frac\beta N<t$ なので $t$ は $B_{m,N}$ に属します。そのため、$m\ge3$ では、$N=1,2,\dots$ についての和集合は $(0,1]$ です。$m=1,2$ では $B_{m,N}$ は空集合なので、$m$ についての和集合もとった右辺は、$(0,1]=\big\{\operatorname{sgn}>\frac12\big\}$ です。

$t=\frac1{10}$ では、$f(t)-c=\operatorname{sgn}\big(\frac1{10}\big)-\frac12=\frac12$ で、$\frac2{f(t)-c}=4$ より大きい整数 $m$ として、$m=5$ がとれます。$n\ge10$ では $\frac1n\le\frac1{10}$ なので $f_n\big(\frac1{10}\big)=1=f\big(\frac1{10}\big)$ です。$N=10$ とすると、$n\ge N$ で $|f_n(t)-f(t)|=0<\frac15$ で、$f_n(t)=1>\frac12+\frac15$ です。

**出典**

<a id="ref16-15"></a>[＊15](#cite16-15)　Mathlib の [measurable_of_Ioi](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Constructions/BorelSpace/Order.lean#L651-L654)。実数値の場合、区間 $(c,\infty)$ の逆像が本文の $\{f>c\}$ です。

<!-- 出典（可測関数）：実数値の関数 f が（ルベーグ）可測であることは、どの実数 α についても {f>α} が可測であることと同じで、不等号を ≥・<・≤ に替えても同じであること、連続関数はルベーグ可測であること：英語版 Wikipedia "Measurable function" の Notable classes of measurable functions の節、日本語版 Wikipedia「可測関数」の「ルベーグ可測関数」の節。2つの複素数値可測関数の和と積は可測であること、実数値可測関数の列の各点の上限・下限・上極限・下極限は可測であること、距離空間に値をとる可測関数の列が各点で収束すれば極限も可測であること：同じ2つの記事の Properties of measurable functions（「性質」）の節。スカラー倍・2乗・絶対値が可測であることは、2つの記事には書かれておらず、この項目で示した。この項目の証明（列の共通部分を補集合と和集合で書くこと、{f≥c} を {f>c−1/m} の共通部分で書くこと、連続関数で端が有理数の区間を集めること、和で間に有理数をはさむこと、積を和と2乗で書くこと、極限で 1/m の幅をとること）は、2つの記事には書かれておらず、こちらで組んだもの。Claude が 2026-12-12 に確かめた。 -->

<a id="p16-6"></a>

## 6. 単関数とその積分

<a id="p16-6a"></a>

### 6-a. 値の表から積分を定める

[§1-b](#p16-1b) の表では、各行の値と集合の長さを掛けて足しました。[§5](#p16-5) でこの集合が可測になる条件が分かったので、値が有限個の可測関数に対して、表の計算を積分の定義にできます。

まず [§1-c](#p16-1c) の例を記号で書きます。$[-1,1]$ の部分集合 $A$ に対して、次の関数を $A$ の**指示関数**と呼びます。

$$
\mathbf 1_A(t)=\begin{cases}1&(t\in A)\\ 0&(t\in[-1,1],\ t\notin A)\end{cases}
$$

指示関数は $\chi_A$ とも書かれます。<a id="cite16-16"></a><sup>[＊16](#ref16-16)</sup>本書では (XV-3) で $\chi_k(t)=t^k$ と書いたので、指示関数には $\mathbf 1_A$ を使います。

$\mathbf 1_A$ が可測関数であることは、$A$ が可測集合であることと同じです。実数 $c$ について、$\{\mathbf 1_A>c\}$ を求めます。$c<0$ なら、$\mathbf 1_A$ の値 $0$ と $1$ はどちらも $c$ より大きいので、$\{\mathbf 1_A>c\}=[-1,1]$ です。$0\le c<1$ なら、値が $c$ より大きいのは値が $1$ の点、つまり $A$ の点だけなので、$\{\mathbf 1_A>c\}=A$ です。$c\ge1$ なら、どちらの値も $c$ 以下なので、$\{\mathbf 1_A>c\}=\emptyset$ です。

[§4](#p16-4) で示したとおり、$[-1,1]$ と空集合は可測なので、$A$ が可測なら、どの $c$ でも $\{\mathbf 1_A>c\}$ は可測で、$\mathbf 1_A$ は可測関数です。逆に、$\mathbf 1_A$ が可測関数なら、$c=\frac12$ の場合の $\{\mathbf 1_A>\frac12\}=A$ が可測です。

可測関数で、とる値が有限個のものを、**単関数**と呼びます。単関数を $s$ と書き、$s$ がとる値を、互いに異なる実数 $c_1,\dots,c_m$ とします（$m$ は正の整数です）。$i=1,\dots,m$ に対して、値が $c_i$ になる点の集合を $A_i$ とします。

$$
A_i=\{s=c_i\}\qquad(i=1,\dots,m)
$$

$A_1,\dots,A_m$ の性質を確かめます。[§5](#p16-5) の1つ目の主張から、$\{s=c_i\}$ は可測集合です。$c_i$ は $s$ がとる値なので、$A_i$ は空集合ではありません。$[-1,1]$ の各点 $t$ で、$s(t)$ は $c_1,\dots,c_m$ のどれか1つだけに等しいので、$t$ はちょうど1つの $A_i$ に属します。そのため、$A_1,\dots,A_m$ には重なりがなく、和集合は $[-1,1]$ です。

各点 $t$ で、$t$ が属する $A_i$ をとると、$\mathbf 1_{A_i}(t)=1$ で、$i'\neq i$ となる $i'$ では $\mathbf 1_{A_{i'}}(t)=0$ なので、$\sum_{i'=1}^mc_{i'}\mathbf 1_{A_{i'}}(t)=c_i=s(t)$ です。したがって、$s$ は、指示関数のスカラー倍の和で書けます。

$$
s=\sum_{i=1}^mc_i\mathbf 1_{A_i}
$$

逆に、可測集合 $B_1,\dots,B_n$（$n$ は正の整数で、重なりがあってもよい）と実数 $d_1,\dots,d_n$ について、$\sum_{j=1}^nd_j\mathbf 1_{B_j}$ は単関数です。各 $\mathbf 1_{B_j}$ は可測関数なので、[§5](#p16-5) の3つ目の主張（スカラー倍と和）を、項の数だけくり返し使うと、可測関数です。各点 $t$ での値は、$t$ が属する $B_j$ の $d_j$ をすべて足した数（どの $B_j$ にも属さなければ $0$）で、$t$ がどの $B_j$ に属するかで決まります。各 $j$ について、属するか属さないかの2通りなので、組み合わせは $2^n$ 通りで、とる値は $2^n$ 個以下です。

単関数 $s$ がとる互いに異なる値を $c_1,\dots,c_m$、$A_i=\{s=c_i\}$ とします。[§1-b](#p16-1b) の表の各行に当たる積を足し、次の和を $s$ の**積分**と定めます。<a id="cite16-17"></a><sup>[＊17](#ref16-17)</sup>

$$
\int s\,d\lambda=\sum_{i=1}^mc_i\lambda(A_i)\tag{XVI-0g}
$$

$\lambda(A_i)$ は (XVI-0c) で定めた集合 $A_i$ の長さです。$d\lambda$ は、長さにルベーグ測度を使うことを表します。このあと積分を単関数から広げ、[§9-b](#p16-9b) で、連続関数についてはリーマン和の極限と一致することを示します。

$c_1,\dots,c_m$ を並べる順を替えても、有限個の和は足す順によらないので、和は変わりません。そのため、積分は、値に添え字を付ける順によらずに決まります。また、$\lambda(A_i)=\lambda^*(A_i)$ で、[§3-a](#p16-3a) で示したとおり、外測度は、どの集合でも $0$ 以上の実数です。そのため、この和は実数です。

積分を [§7](#p16-7) と [§8](#p16-8) で広げるために、単関数の積分の性質を三つ示します。

一つ目は、ある値をとる集合をいくつかに分けても積分は変わらないことです。二つの単関数を足すとき、両方が一定になるように細かく分けると、別々の部分で和が同じ値をとることがあります。そのまま計算できるようにしておきます。

> $s$ が単関数で、$B_1,\dots,B_n$ が重なりのない可測集合で、和集合が $[-1,1]$ であるとする。実数 $d_1,\dots,d_n$ について、各 $j=1,\dots,n$ で、$B_j$ のどの点でも $s$ の値が $d_j$ であるなら（$B_j$ が空集合なら、$d_j$ はどんな実数でもよい）、次の式が成り立つ。
>
> $$
> \int s\,d\lambda=\sum_{j=1}^nd_j\lambda(B_j)
> $$

$s$ がとる互いに異なる値を $c_1,\dots,c_m$、$A_i=\{s=c_i\}$ とします。示すことは、右辺の和から空集合の $B_j$ の項を除き、$d_j$ が等しい項ごとにまとめると、積分の定義の和 $\sum_{i=1}^mc_i\lambda(A_i)$ になることです。

空集合の $B_j$ の項は、[§3-a](#p16-3a) で示したとおり、空集合の外測度は $0$ なので、$d_j\lambda(\emptyset)=d_j\cdot0=0$ で、右辺の和から除いても、和は変わりません。空集合でない $B_j$ では、その点 $t$ を1つとると $s(t)=d_j$ なので、$d_j$ は $s$ がとる値で、$c_1,\dots,c_m$ のちょうど1つに等しくなります（$c_1,\dots,c_m$ は互いに異なるため）。$i=1,\dots,m$ に対して、$B_j$ が空集合でなく $d_j=c_i$ となる $j$ をすべて集めた集合を、$J_i$ とします。また、$B_j$ が空集合でない $j$ をすべて集めた集合を、$J$ とします。$J$ の各要素は、ちょうど1つの $J_i$ に属し、$J_1,\dots,J_m$ は $J$ に含まれます。

$A_i$ が、$j\in J_i$ となる $B_j$ すべての和集合であることを示します。$A_i$ の点 $t$ は、$B_1,\dots,B_n$ の和集合が $[-1,1]$ なので、ある $B_j$ に属します。その $B_j$ は $t$ を含むので空集合でなく、$d_j=s(t)=c_i$ なので、$j\in J_i$ です。逆に、$j\in J_i$ となる $B_j$ の点 $t$ では、$s(t)=d_j=c_i$ なので、$t\in A_i$ です。

[§4](#p16-4) で、重なりのない有限個の可測集合の和集合も可測で、その長さは各集合の長さの和に等しいことを示しました。ここでは $A_i$ を値 $c_i$ ごとの集合に使っているので、重なりのない可測集合を $D_1,\dots,D_q$ と書きます。

$$
\lambda^*\Big(\bigcup_{k=1}^qD_k\Big)=\sum_{k=1}^q\lambda^*(D_k)
$$

可測集合では、ルベーグ測度 $\lambda$ は外測度 $\lambda^*$ に等しいので、重なりのない有限個の可測集合の和集合の長さは、各集合の長さの和です。$j\in J_i$ となる $B_j$ は、重なりのない可測集合です。$A_i$ は空集合でなく、$j\in J_i$ となる $B_j$ の和集合なので、$J_i$ は空集合ではありません。$J_i$ の要素の個数を $q$（$q\ge1$）とし、これらの $B_j$ を $D_1,\dots,D_q$ と並べてこの性質を使うと、次の式が成り立ちます。ここで、$\sum_{j\in J_i}$ は、$J_i$ に属するすべての $j$ についての和です。

$$
\lambda(A_i)=\sum_{j\in J_i}\lambda(B_j)
$$

この式の両辺に $c_i$ を掛け、右辺では $c_i$ を和の各項に掛けて、$j\in J_i$ では $c_i=d_j$ であることを使うと、$c_i\lambda(A_i)=\sum_{j\in J_i}d_j\lambda(B_j)$ です。次の式の1つ目の等号は、積分の定義です。2つ目の等号は、この式を $i=1,\dots,m$ について足したものです。3つ目の等号は、$J$ の各要素がちょうど1つの $J_i$ に属し、$J_1,\dots,J_m$ は $J$ に含まれるので、2重の和は、$J$ に属するすべての $j$ についての和を、足す順を替えて書いたものであることからです（$\sum_{j\in J}$ も、$J$ に属するすべての $j$ についての和です）。4つ目の等号は、$J$ に属さない $j$ では $B_j$ が空集合で、項 $d_j\lambda(B_j)$ が $0$ なので、その項を足しても和が変わらないことからです。

$$
\int s\,d\lambda=\sum_{i=1}^mc_i\lambda(A_i)=\sum_{i=1}^m\sum_{j\in J_i}d_j\lambda(B_j)=\sum_{j\in J}d_j\lambda(B_j)=\sum_{j=1}^nd_j\lambda(B_j)
$$

二つ目は**線形性**です。和を積分するときは、一つ目の性質を使って二つの単関数を同じ分け方で表します。

> $s,u$ が単関数で、$a$ が実数なら、$as$ と $s+u$ は単関数で、次の2つの式が成り立つ。
>
> $$
> \int(as)\,d\lambda=a\int s\,d\lambda,\qquad\int(s+u)\,d\lambda=\int s\,d\lambda+\int u\,d\lambda
> $$

$s$ がとる互いに異なる値を $c_1,\dots,c_m$、$A_i=\{s=c_i\}$ とし、$u$ がとる互いに異なる値を $c'_1,\dots,c'_{m'}$、$A'_k=\{u=c'_k\}$ とします（$m'$ は正の整数です）。

スカラー倍 $as$ は、[§5](#p16-5) の3つ目の主張から可測関数で、各点の値は $ac_1,\dots,ac_m$ のどれかなので、とる値は有限個で、単関数です。$A_i$ の点では、$as$ の値は $ac_i$ です。$A_1,\dots,A_m$ は重なりのない可測集合で、和集合は $[-1,1]$ なので、1つ目の主張を、主張の $s$ を $as$ に替え、$n=m$ とし、$j=1,\dots,m$ で $B_j=A_j$、$d_j=ac_j$ として使えます（$a=0$ のときのように、$ac_1,\dots,ac_m$ の中に等しいものがあっても使えます）。次の式の1つ目の等号は1つ目の主張、2つ目の等号は $a$ を和の外に出したもの、3つ目の等号は積分の定義です。

$$
\int(as)\,d\lambda=\sum_{i=1}^mac_i\lambda(A_i)=a\sum_{i=1}^mc_i\lambda(A_i)=a\int s\,d\lambda
$$

和 $s+u$ は、[§5](#p16-5) の3つ目の主張から可測関数で、各点の値は $c_i+c'_k$ の形の数のどれかなので、とる値は $mm'$ 個以下で、単関数です。

$s+u$ が一定の値をとる集合に分けます。$i=1,\dots,m$、$k=1,\dots,m'$ の組ごとに、共通部分 $A_i\cap A'_k$ を考えます。[§4](#p16-4) で示したとおり、2つの可測集合の共通部分なので、可測集合です。$A_i\cap A'_k$ の点 $t$ では、$s(t)=c_i$、$u(t)=c'_k$ なので、$s+u$ の値は $c_i+c'_k$ です。$[-1,1]$ の各点は、ちょうど1つの $A_i$ と、ちょうど1つの $A'_k$ に属するので、ちょうど1つの $A_i\cap A'_k$ に属します。そのため、これらの $mm'$ 個の集合には重なりがなく、和集合は $[-1,1]$ です（空集合のものがあってもかまいません）。

1つ目の主張は、集合に1列の添え字 $j$ を付けて述べたので、組 $(i,k)$ を1列に並べて使います。たとえば $j=(i-1)m'+k$ とすると、$i$ を1つ決めたとき、$k=1,\dots,m'$ で $j$ は $(i-1)m'+1$ から $im'$ までを動くので、$j=1,\dots,mm'$ に組がちょうど1回ずつ対応します。

1つ目の主張は、$s$ が単関数で、$B_1,\dots,B_n$ が重なりのない可測集合で、和集合が $[-1,1]$ で、各 $B_j$ のどの点でも $s$ の値が $d_j$ なら、$\int s\,d\lambda=\sum_{j=1}^nd_j\lambda(B_j)$ となることでした。これを、主張の $s$ を $s+u$ に替え、$n=mm'$ とし、組 $(i,k)$ に対応する $j$ で $B_j=A_i\cap A'_k$、$d_j=c_i+c'_k$ として使います。次の式の1つ目の等号は、1つ目の主張です。2つ目の等号では、$j=(i-1)m'+k$ によって、$j$ についての和を、組 $(i,k)$ についての2重の和に書き直します。$i$ が同じ $m'$ 個の項（$j=(i-1)m'+1,\dots,im'$）を、$k$ についての和にまとめたもので、有限個の和は、足す順と、まとめ方によりません。

$$
\int(s+u)\,d\lambda=\sum_{j=1}^{mm'}d_j\lambda(B_j)=\sum_{i=1}^m\sum_{k=1}^{m'}(c_i+c'_k)\lambda(A_i\cap A'_k)
$$

右辺の2重の和を、$c_i$ の項と $c'_k$ の項に分けます。次の式の1つ目の等号では、括弧を分配します。2つ目の等号では、$2mm'$ 個の項を、$c_i\lambda(A_i\cap A'_k)$ の形の $mm'$ 個と、$c'_k\lambda(A_i\cap A'_k)$ の形の $mm'$ 個に分け、それぞれを2重の和にします（有限個の和は、足す順と、まとめ方によりません）。3つ目の等号では、後ろの2重の和の、$i$ と $k$ についての和の順を入れ替えます（同じく、足す順によりません）。4つ目の等号では、前の和で、$c_i$ を $k$ についての和の外に出します。5つ目の等号では、後ろの和で、$c'_k$ を $i$ についての和の外に出します。

$$
\begin{aligned}
\sum_{i=1}^m\sum_{k=1}^{m'}(c_i+c'_k)\lambda(A_i\cap A'_k)&=\sum_{i=1}^m\sum_{k=1}^{m'}\big(c_i\lambda(A_i\cap A'_k)+c'_k\lambda(A_i\cap A'_k)\big)\\
&=\sum_{i=1}^m\sum_{k=1}^{m'}c_i\lambda(A_i\cap A'_k)+\sum_{i=1}^m\sum_{k=1}^{m'}c'_k\lambda(A_i\cap A'_k)\\
&=\sum_{i=1}^m\sum_{k=1}^{m'}c_i\lambda(A_i\cap A'_k)+\sum_{k=1}^{m'}\sum_{i=1}^mc'_k\lambda(A_i\cap A'_k)\\
&=\sum_{i=1}^mc_i\sum_{k=1}^{m'}\lambda(A_i\cap A'_k)+\sum_{k=1}^{m'}\sum_{i=1}^mc'_k\lambda(A_i\cap A'_k)\\
&=\sum_{i=1}^mc_i\sum_{k=1}^{m'}\lambda(A_i\cap A'_k)+\sum_{k=1}^{m'}c'_k\sum_{i=1}^m\lambda(A_i\cap A'_k)
\end{aligned}
$$

$i$ を1つ決めると、$A_i$ は、$k=1,\dots,m'$ の $A_i\cap A'_k$ の和集合です。$A_i$ の点は、ちょうど1つの $A'_k$ に属し、逆に、$A_i\cap A'_k$ は $A_i$ に含まれるためです。これらには重なりがないので、重なりのない有限個の可測集合の和集合の長さの性質から、$\sum_{k=1}^{m'}\lambda(A_i\cap A'_k)=\lambda(A_i)$ です。

$k$ を1つ決めると、$A'_k$ は、$i=1,\dots,m$ の $A_i\cap A'_k$ の和集合です。$A'_k$ の点は、ちょうど1つの $A_i$ に属し、逆に、$A_i\cap A'_k$ は $A'_k$ に含まれるためです。これらにも重なりがないので、$\sum_{i=1}^m\lambda(A_i\cap A'_k)=\lambda(A'_k)$ です。

$\int(s+u)\,d\lambda$ は、2重の和で書いた式と、その2重の和を5つの等号で変形した式から、最後の辺 $\sum_{i=1}^mc_i\sum_{k=1}^{m'}\lambda(A_i\cap A'_k)+\sum_{k=1}^{m'}c'_k\sum_{i=1}^m\lambda(A_i\cap A'_k)$ に等しくなります。この最後の辺の、$k$ についての和に $\sum_{k=1}^{m'}\lambda(A_i\cap A'_k)=\lambda(A_i)$ を入れると、次の式の1つ目の等号になり、$i$ についての和に $\sum_{i=1}^m\lambda(A_i\cap A'_k)=\lambda(A'_k)$ を入れると、2つ目の等号になります。3つ目の等号は、積分の定義です。

$$
\int(s+u)\,d\lambda=\sum_{i=1}^mc_i\lambda(A_i)+\sum_{k=1}^{m'}c'_k\sum_{i=1}^m\lambda(A_i\cap A'_k)=\sum_{i=1}^mc_i\lambda(A_i)+\sum_{k=1}^{m'}c'_k\lambda(A'_k)=\int s\,d\lambda+\int u\,d\lambda
$$

三つ目は**単調性**です。これは [§7-b](#p16-7b) で、関数を下から近似したときの積分を比べるために使います。

> $s,u$ が単関数で、$[-1,1]$ のどの点 $t$ でも $s(t)\le u(t)$ なら、$\int s\,d\lambda\le\int u\,d\lambda$ である。

$(-1)s$ は、2つ目の主張の $as$ で $a=-1$ としたものなので、単関数です。$u-s=u+(-1)s$ は、2つ目の主張の $s+u$ で、$s$ を $u$ に、$u$ を $(-1)s$ に替えたものなので、単関数です。次の式の1つ目の等号は、2つ目の主張の和の式で、$s$ を $u$ に、$u$ を $(-1)s$ に替えたもの、2つ目の等号は、スカラー倍の式で $a=-1$ としたものです。

$$
\int(u-s)\,d\lambda=\int u\,d\lambda+\int(-1)s\,d\lambda=\int u\,d\lambda-\int s\,d\lambda
$$

一方、どの点でも $u(t)-s(t)\ge0$ なので、$u-s$ がとる値は、どれも $0$ 以上です。$\int(u-s)\,d\lambda$ は、積分の定義から、$0$ 以上の値と $0$ 以上の長さの積の和なので、$0$ 以上です。したがって、$\int u\,d\lambda-\int s\,d\lambda\ge0$ で、$\int s\,d\lambda\le\int u\,d\lambda$ です。

最後に、指示関数と、指示関数のスカラー倍の和の積分を求めます。可測集合 $A$ の指示関数 $\mathbf 1_A$ は、可測関数で（$\mathbf 1_A$ が可測関数であることは、$A$ が可測集合であることと同じでした）、とる値は $0$ と $1$ のうちにあるので、単関数です。

$\mathbf 1_A$ は、$A$ の点で $1$、補集合 $A^c$ の点で $0$ をとり、$A$ と $A^c$ は重なりのない可測集合で（[§4](#p16-4) で示したとおり、可測集合の補集合は可測です）、和集合は $[-1,1]$ です。1つ目の主張（$s$ が単関数で、$B_1,\dots,B_n$ が重なりのない可測集合で、和集合が $[-1,1]$ で、各 $B_j$ のどの点でも $s$ の値が $d_j$ なら、$\int s\,d\lambda=\sum_{j=1}^nd_j\lambda(B_j)$）を、主張の $s$ を $\mathbf 1_A$ に替え、$n=2$、$B_1=A$、$d_1=1$、$B_2=A^c$、$d_2=0$ として使うと（$A$ や $A^c$ が空集合でも使えます）、次の式が成り立ちます。

$$
\int\mathbf 1_A\,d\lambda=1\cdot\lambda(A)+0\cdot\lambda(A^c)=\lambda(A)\tag{XVI-0h}
$$

可測集合 $B_1,\dots,B_n$（重なりがあってもよい）と実数 $d_1,\dots,d_n$ について、$\sum_{j=1}^nd_j\mathbf 1_{B_j}$ は単関数でした。$n=1$ なら、和の項は1つなので、次の式の1つ目の等号はそのまま成り立ちます。$n\ge2$ なら、$l=1,\dots,n-1$ のそれぞれで、$\sum_{j=1}^{l+1}d_j\mathbf 1_{B_j}$ を、単関数 $\sum_{j=1}^ld_j\mathbf 1_{B_j}$ と単関数 $d_{l+1}\mathbf 1_{B_{l+1}}$ の和と見て、2つ目の主張の和の式を使うと、$\int\sum_{j=1}^{l+1}d_j\mathbf 1_{B_j}\,d\lambda=\int\sum_{j=1}^ld_j\mathbf 1_{B_j}\,d\lambda+\int d_{l+1}\mathbf 1_{B_{l+1}}\,d\lambda$ です。

$n=2$ なら、$l=1$ のこの式が、次の式の1つ目の等号です。$n\ge3$ なら、$l=n-1$ のこの式の右辺の初めの積分に、$l=n-2$ の式を入れ、同じように $l=1$ の式まで順に入れると、次の式の1つ目の等号になります。2つ目の等号は、スカラー倍の式、3つ目の等号は、$\int\mathbf 1_{B_j}\,d\lambda=\lambda(B_j)$ です。

$$
\int\Big(\sum_{j=1}^nd_j\mathbf 1_{B_j}\Big)\,d\lambda=\sum_{j=1}^n\int(d_j\mathbf 1_{B_j})\,d\lambda=\sum_{j=1}^nd_j\int\mathbf 1_{B_j}\,d\lambda=\sum_{j=1}^nd_j\lambda(B_j)
$$

そのため、単関数を指示関数のスカラー倍の和で書けば、集合に重なりがあっても、各係数に集合の長さを掛けて足した和が、積分になります。

ここまでの主張に、例をはめます。まず、指示関数の可測性では、$A=\big[0,\frac12\big)$ とし、証明の3つの場合（$c<0$、$0\le c<1$、$c\ge1$）から $c$ を1つずつ選ぶと、$c=-\frac12$ では $\{\mathbf 1_A>-\frac12\}=[-1,1]$、$c=\frac12$ では $\{\mathbf 1_A>\frac12\}=\big[0,\frac12\big)$、$c=1$ では $\{\mathbf 1_A>1\}=\emptyset$ です。$[-1,1]$ と $\big[0,\frac12\big)$ は区間、もう1つは空集合なので、[§4](#p16-4) で示したとおり、どれも可測です。

単関数の例として、(XV-27) の $\operatorname{sgn}$ をとります。

$$
\operatorname{sgn}(t)=\begin{cases}-1&(-1\le t<0)\\ 0&(t=0)\\ 1&(0<t\le1)\end{cases}\qquad\text{(XV-27) の再掲}
$$

$\operatorname{sgn}$ は、[§5](#p16-5) の例で可測関数であることを確かめ、とる値は $-1,0,1$ の3つなので、単関数です。$c_1=-1$、$c_2=0$、$c_3=1$ とすると、$A_1=[-1,0)$、$A_2=\{0\}$、$A_3=(0,1]$ で、重なりがなく、和集合は $[-1,1]$ です。指示関数の和で書くと $\operatorname{sgn}=(-1)\mathbf 1_{[-1,0)}+0\cdot\mathbf 1_{\{0\}}+1\cdot\mathbf 1_{(0,1]}$ で、たとえば $t=-\frac12$ では、右辺は $(-1)\cdot1+0\cdot0+1\cdot0=-1=\operatorname{sgn}\big(-\frac12\big)$ です。

逆向きの例として、$B_1=\big[-1,\frac12\big]$、$B_2=[0,1]$（どちらも区間なので、[§4](#p16-4) で示したとおり可測で、重なりがあります）、$d_1=d_2=1$ とすると、$\mathbf 1_{B_1}+\mathbf 1_{B_2}$ の値は、$[-1,0)$ で $1$、$\big[0,\frac12\big]$ で $2$、$\big(\frac12,1\big]$ で $1$ です。とる値は $1,2$ の2つで、$2^2=4$ 個以下です。

区間と一点だけの集合は可測です。[§4](#p16-4) で確かめた長さを (XVI-0g) に入れます。

$$
\int\operatorname{sgn}\,d\lambda=(-1)\cdot\lambda([-1,0))+0\cdot\lambda(\{0\})+1\cdot\lambda((0,1])=(-1)\cdot1+0\cdot0+1\cdot1=0
$$

[§1-b](#p16-1b) の $\operatorname{sgn}(t)^2$ も、[§5](#p16-5) で示した可測関数の2乗の性質から可測で、値は $0,1$ の二つだけです。値 $1$ をとる集合の長さは $\lambda\big([-1,0)\cup(0,1]\big)=1+1=2$、値 $0$ をとる集合の長さは $\lambda(\{0\})=0$ です。(XVI-0g) から積分は $1\cdot2+0\cdot0=2$ となり、表の計算と一致します。

1つ目の主張では、$s=\operatorname{sgn}^2$ を、$B_1=[-1,0)$、$B_2=\{0\}$、$B_3=\big(0,\frac12\big]$、$B_4=\big(\frac12,1\big]$、$B_5=\emptyset$、$d_1=1$、$d_2=0$、$d_3=d_4=1$、$d_5=7$ と書き表します。$B_1,\dots,B_5$ は重なりのない可測集合で、和集合は $[-1,1]$ です。空集合の $B_5$ の $d_5$ はどんな実数でもよいので、$7$ としました。

証明の手順では、まず、空集合の $B_5$ の項 $7\cdot0=0$ を除きます。$c_1=1$、$c_2=0$ とすると、$J_1=\{1,3,4\}$、$J_2=\{2\}$、$J=\{1,2,3,4\}$ です。$\{s=1\}=B_1\cup B_3\cup B_4$ なので $\lambda(\{s=1\})=\lambda(B_1)+\lambda(B_3)+\lambda(B_4)=1+\frac12+\frac12=2$ で、$\{s=0\}=B_2$ なので $\lambda(\{s=0\})=\lambda(B_2)=0$ です。

これらの値を、証明の最後の式に、等号の順に入れます。1つ目の等号は積分の定義、2つ目の等号は $J_1$、$J_2$ ごとの和、3つ目の等号は $J$ の要素 $1,2,3,4$ の順に並べ直したもの、4つ目の等号は $B_5$ の項 $7\cdot0$ を足したものです。

$$
\int s\,d\lambda=1\cdot2+0\cdot0=\Big(1\cdot1+1\cdot\frac12+1\cdot\frac12\Big)+0\cdot0=1\cdot1+0\cdot0+1\cdot\frac12+1\cdot\frac12=1\cdot1+0\cdot0+1\cdot\frac12+1\cdot\frac12+7\cdot0
$$

どの辺も $2$ で、右辺の和 $\sum_{j=1}^5d_j\lambda(B_j)$ は、積分に一致します。

2つ目の主張のスカラー倍では、$a=-2$、$s=\operatorname{sgn}$ とすると、単関数の例のとおり $A_1=[-1,0)$、$A_2=\{0\}$、$A_3=(0,1]$ で、$(-2)\operatorname{sgn}$ の値は $A_1,A_2,A_3$ の上で $2,0,-2$ です。スカラー倍の式の3つの等号の順に値を入れると、$\int\big((-2)\operatorname{sgn}\big)\,d\lambda=2\cdot1+0\cdot0+(-2)\cdot1=(-2)\big((-1)\cdot1+0\cdot0+1\cdot1\big)=(-2)\cdot0$ で、どの辺も $0$ です。

和では、$s=\operatorname{sgn}$（$c_1=-1$、$c_2=0$、$c_3=1$、$A_1=[-1,0)$、$A_2=\{0\}$、$A_3=(0,1]$）、$u=\operatorname{sgn}^2$ とし、$c'_1=1$、$c'_2=0$、$A'_1=[-1,0)\cup(0,1]$、$A'_2=\{0\}$ とします（$m=3$、$m'=2$）。共通部分は、$A_1\cap A'_1=[-1,0)$、$A_2\cap A'_2=\{0\}$、$A_3\cap A'_1=(0,1]$ で、残りの $A_1\cap A'_2$、$A_2\cap A'_1$、$A_3\cap A'_2$ は空集合です。組 $(1,1),(1,2),(2,1),(2,2),(3,1),(3,2)$ には、$j=(i-1)\cdot2+k$ で $j=1,2,3,4,5,6$ が対応します。

$s+u$ の値は、$[-1,0)$ で $-1+1=0$、$\{0\}$ で $0+0=0$、$(0,1]$ で $1+1=2$ です。値 $0$ をとる点の集合 $[-1,0]$ は、2つの共通部分 $A_1\cap A'_1=[-1,0)$ と $A_2\cap A'_2=\{0\}$ に分かれていて、一つ目の性質を使う理由として挙げた、異なる共通部分の上で和の値が等しい場合です。積分の定義では、$\int(s+u)\,d\lambda=0\cdot\lambda([-1,0])+2\cdot\lambda((0,1])=0\cdot1+2\cdot1=2$ です。

1つ目の主張の和では、$j=1,\dots,6$ の $d_j=c_i+c'_k$ は $0,-1,1,0,2,1$、$\lambda(B_j)$ は $1,0,0,0,1,0$ なので、和は $0\cdot1+(-1)\cdot0+1\cdot0+0\cdot0+2\cdot1+1\cdot0=2$ です。2重の和は、同じ項を $i$ ごとにまとめた $\big(0\cdot1+(-1)\cdot0\big)+\big(1\cdot0+0\cdot0\big)+\big(2\cdot1+1\cdot0\big)$ で、値は $2$ です。

長さの和の性質では、$i=1,2,3$ について、$\lambda(A_i\cap A'_1)+\lambda(A_i\cap A'_2)$ は $1+0=1$、$0+0=0$、$1+0=1$ で、それぞれ $\lambda(A_1),\lambda(A_2),\lambda(A_3)$ に等しくなります。$k=1,2$ について、$\lambda(A_1\cap A'_k)+\lambda(A_2\cap A'_k)+\lambda(A_3\cap A'_k)$ は $1+0+1=2$、$0+0+0=0$ で、それぞれ $\lambda(A'_1),\lambda(A'_2)$ に等しくなります。

そのため、$\sum_{i=1}^3c_i\lambda(A_i)+\sum_{k=1}^2c'_k\lambda(A'_k)$ は $(-1)\cdot1+0\cdot0+1\cdot1+1\cdot2+0\cdot0=2$ で、2重の和の値 $2$ と、$\int\operatorname{sgn}\,d\lambda+\int\operatorname{sgn}^2\,d\lambda=0+2$ に一致します。

3つ目の主張では、$s=\operatorname{sgn}$、$u=\operatorname{sgn}^2$ とすると、$[-1,0)$ で $-1\le1$、$t=0$ で $0\le0$、$(0,1]$ で $1\le1$ なので、どの点でも $s(t)\le u(t)$ です。2つ目の主張から、$\int(u-s)\,d\lambda=\int u\,d\lambda-\int s\,d\lambda=2-0=2$ です。一方、$u-s$ の値は、$[-1,0)$ で $2$、$[0,1]$ で $0$ で、どれも $0$ 以上なので、積分の定義から $\int(u-s)\,d\lambda=2\cdot1+0\cdot1$ は $0$ 以上です。この値も $2$ で、2つ目の主張から求めた値と一致します。したがって、$\int s\,d\lambda=0\le2=\int u\,d\lambda$ です。

指示関数の積分では、$\int\mathbf 1_{[0,\frac12)}\,d\lambda=\lambda\big(\big[0,\frac12\big)\big)=\frac12$ です。[§3-a](#p16-3a) の $Q_1$（$[-1,1]$ に入る有理数の集合）では、[§4](#p16-4) の例で $\lambda(Q_1)=0$、$\lambda(Q_1^c)=2$ を求めたので、$\int\mathbf 1_{Q_1}\,d\lambda=0$、$\int\mathbf 1_{Q_1^c}\,d\lambda=2$ です。

重なりのある和では、逆向きの例の $\mathbf 1_{[-1,\frac12]}+\mathbf 1_{[0,1]}$ の積分を、まず積分の定義に当てはめます。値 $1$ をとる点の集合は $[-1,0)\cup\big(\frac12,1\big]$ で、長さは $1+\frac12=\frac32$、値 $2$ をとる点の集合は $\big[0,\frac12\big]$ で、長さは $\frac12$ なので、積分は $1\cdot\frac32+2\cdot\frac12=\frac52$ です。係数に長さを掛けた和は $\lambda\big(\big[-1,\frac12\big]\big)+\lambda([0,1])=\frac32+1=\frac52$ で、一致します。

<a id="p16-6b"></a>

### 6-b. リーマン和が一つの値に近づかない例

[§1-d](#p16-1d) の放物線ではどちらの積分も使えます。ここで、$[-1,1]$ の有理数全体 $Q_1$ の指示関数を、同じ二通りの方法で調べます。有理数で $1$、無理数で $0$ となるこの関数をディリクレ関数といいます。<a id="cite16-18"></a><sup>[＊18](#ref16-18)</sup>

幅が正の小区間を一つとります。[§2-b](#p16-2b) から、両端の間に有理数があります。無理数もあるでしょうか。

もし小区間の点がすべて有理数なら、その区間は $Q_1$ に含まれます。長さの単調性と [§4](#p16-4) の $\lambda(Q_1)=0$ から区間の長さは $0$ になり、幅が正であることに反します。したがって、どの小区間でも有理数と無理数の両方を選べます。

そこで、(XVI-0r) の標本点 $\xi_k$ を、各小区間で有理数にそろえた場合と、無理数にそろえた場合を比べます。小区間の幅の和は $1-(-1)=2$ です。

$$
\begin{aligned}
\text{すべて有理数}\quad&
\sum_{k=1}^n 1\cdot\Delta t_k=2,\\
\text{すべて無理数}\quad&
\sum_{k=1}^n 0\cdot\Delta t_k=0.
\end{aligned}
$$

幅をいくら小さくしても、同じ分割でこの二つの和ができます。標本点によらず一つの値に近づくという [§1-b](#p16-1b) の条件を満たさないので、リーマン積分は存在しません。

一方、値ごとに点を集めると、$1$ をとる集合の長さは $0$、$0$ をとる集合の長さは $2$ です。(XVI-0g) にこの二行を入れると、

$$
\int\mathbf 1_{Q_1}\,d\lambda
=1\cdot\lambda(Q_1)+0\cdot\lambda(Q_1^c)
=1\cdot0+0\cdot2=0.
$$

どの小区間にも値 $1$ の点があることと、それらをすべて集めた集合の長さが $0$ であることは両立します。

**出典**

<a id="ref16-16"></a>[＊16](#cite16-16)　原注　英語版 Wikipedia「[Indicator function](https://en.wikipedia.org/wiki/Indicator_function)」。指示関数を表す二つの記号を参照。

<a id="ref16-17"></a>[＊17](#cite16-17)　Mathlib の [SimpleFunc](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Function/SimpleFunc.lean#L42-L49) と [SimpleFunc.lintegral](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Function/SimpleFunc.lean#L945-L947)。後者は (XVI-0g) のうち値が非負の場合に対応します。

<a id="ref16-18"></a>[＊18](#cite16-18)　Lebl, *Basic Analysis I* の[ディリクレ関数の例](https://github.com/jirilebl/ra/blob/e6b8e692c1bddb48612a92ac6d1a503a744f02a3/ch-riemann.tex#L151-L166)では $[0,1]$ の下和と上和を比較しています。ここでは $[-1,1]$ で標本点を選び、二つのリーマン和を作ります。

<!-- 出典（単関数とその積分）：指示関数の定義（A の点で 1、それ以外で 0）と、記号 1_A のほかに χ_A も使われること、characteristic function とも呼ばれること：英語版 Wikipedia "Indicator function"（"the indicator function of A is the function 𝟏A defined by 𝟏A(x)=1 if x∈A, and 𝟏A(x)=0 otherwise."、"Other common notations are 𝟙_A and χA."）、日本語版 Wikipedia「指示関数」（記号として χA(x)、1A(x) などが用いられる。特性関数ともよぶ）。単関数を、有限個の値をとる（可測な）関数とする言い方と、可測集合の指示関数の有限個の線形結合とする言い方があること、単関数の積分を Σ a_k μ(A_k) で定めること、単関数の和・差・積・スカラー倍が単関数であること：英語版 Wikipedia "Simple function"（"Formally, a simple function is a finite linear combination of indicator functions of measurable sets."、"simple functions attain only a finite number of values. Some authors also require simple functions to be measurable"、"The sum, difference, and product of two simple functions are again simple functions, and multiplication by constant keeps a simple function simple"）、日本語版 Wikipedia「単関数」（「有限個の値しか取らないものをいう」「単関数は可測であることが要求されることもある」「可測集合の指示関数の有限な線型結合」）。積分が書き表し方によらないこと、線形性、単調性は、2つの記事には書かれておらず、この項目の証明（とる値ごとにまとめ直す、共通部分で分ける、差の積分が 0 以上）は、こちらで組んだもの。Claude が 2026-12-12 に確かめた。 -->

<a id="p16-7"></a>

## 7. 非負関数の積分と単調収束定理

<a id="p16-7a"></a>

### 7-a. 増加する集合の測度

以下、積分の範囲は $D=[-1,1]$、測度はルベーグ測度 $\lambda$ です。$\int h$ は $\int_D h\,d\lambda$ を表します。$A_1\subseteq A_2\subseteq\cdots$ が可測集合で、$A=\bigcup_{n\ge1}A_n$ とします。$A_0=\varnothing$、$B_n=A_n\setminus A_{n-1}$ と置くと、各点が初めて入る回ごとに分かれるので $B_n$ は互いに素です。有限加法性、非負級数の定義、可算加法性を順に使います。

$$
\lim_{n\to\infty}\lambda(A_n)
=\lim_{n\to\infty}\sum_{j=1}^n\lambda(B_j)
=\sum_{j=1}^\infty\lambda(B_j)
=\lambda(A).\tag{XVI-1}
$$

ここで使うのは集合の測度の性質だけです。たとえば $A_n=[-1,1-1/n]$ なら和集合は $[-1,1)$ で、$\lambda(A_n)=2-1/n$ は $2$ に近づきます。

<a id="p16-7b"></a>

### 7-b. 下から近づける

非負の可測関数 $h$ には、値 $+\infty$ も許します。可測性は引き続き実数 $c$ に対する $\{h>c\}$ で判定します。非負の有限値単関数 $s$ による次の上限を**定義**にします。<a id="cite16-19"></a><sup>[＊19](#ref16-19)</sup>

$$
\int h:=\sup\left\{\int s:0\le s\le h,\ s\text{ は単関数}\right\}.\tag{XVI-2}
$$

零関数が候補です。上に有界でない場合の上限は $+\infty$ です。$h$ 自身が非負の単関数なら、§6 の単調性でどの候補の積分も $\int h$ 以下で、$s=h$ で到達します。したがって元の定義と一致します。$h\le g$ なら $h$ の候補はすべて $g$ の候補になるので積分も同じ順序です。

$h_n\uparrow h$ は各点で $0\le h_n\le h_{n+1}$ かつ $\sup_n h_n=h$ を意味します。各 $h_n$ が可測なら $\{h>c\}=\bigcup_n\{h_n>c\}$ から $h$ も可測です。積分は増加するので、その極限 $L$ は上限に等しく、単調性で $L\le\int h$ です。

逆の不等式を見るため、(XVI-2) の候補 $s$ を一つ固定します。$h_n$ がずっと $s$ 未満の点もあり得ます。たとえば $s=h=1$、$h_n=1-1/n$ です。そこで実数 $0<c<1$ を選んで比較の相手を $cs$ に下げます。

$$
A_n=\{t:h_n(t)\ge c s(t)\}.
$$

![高さ1には届かない単調増加列。4番目から比較する高さの4分の3以上になる](figures/mp34_monotone_threshold.png)

*上の定数関数で $c=3/4$ としました。$n\le3$ では $A_n$ は空です。$n=4$ で等号が成り立つので、そのときから区間全体が入ります。一般の関数では、集合に入る時期は点ごとに違ってかまいません。*

$s$ の異なる値を $a_i$、その値を取る集合を $D_i$（$1\le i\le l$）とすると、$A_n$ は $D_i\cap\{h_n\ge ca_i\}$ の有限和集合なので可測です。(XVI-0d) は $h_n(t)=+\infty$ のときも両辺に $t$ が入るので、$\{h_n\ge b\}=\bigcap_{k\ge1}\{h_n>b-1/k\}$ と書けます。$s(t)=0$ なら最初から、$s(t)>0$ なら $cs(t)<s(t)\le h(t)$ なのでいつか $A_n$ に入ります。したがって $A_n$ は増加して $D$ を尽くします。

$cs\mathbf1_{A_n}\le h_n$ を (XVI-2) に使い、次に単関数の積分 (XVI-0g) を使います。

$$
\int h_n\ge\int cs\mathbf1_{A_n}
=c\sum_{i=1}^l a_i\lambda(D_i\cap A_n).
$$

各 $D_i\cap A_n$ に (XVI-1) を使います。右辺は**有限和**なので項ごとに極限を取れます。よって $L\ge c\sum_i a_i\lambda(D_i)=c\int s$ です。$D$ の測度は $2$ で $s$ は有界なので $\int s$ は有限です。$c$ を $1$ に近づけて $L\ge\int s$、最後に $s$ 全体で上限を取って $L\ge\int h$ を得ます。これで **単調収束定理** が示せました。<a id="cite16-20"></a><sup>[＊20](#ref16-20)</sup>

$$
0\le h_n\uparrow h
\quad\Longrightarrow\quad \lim_{n\to\infty}\int h_n=\int h.\tag{XVI-3}
$$

右辺が無限大でも、上の議論は無限大どうしを引いていません。例えば各 $h_n$ を $\sum_{k=1}^n 2^k\mathbf1_{(2^{-k},2^{1-k}]}$ とすると、各区間の幅が $2^{-k}$ なので $\int h_n=n$ です。極限は各点で有限でも積分は無限大です。

**出典**

<a id="ref16-19"></a>[＊19](#cite16-19)　Mathlib の [lintegral_eq_nnreal](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Integral/Lebesgue/Basic.lean#L155-L160)。下から近似する単関数の値を有限の非負実数に限っても、積分の上限は同じです。

<a id="ref16-20"></a>[＊20](#cite16-20)　Mathlib の [lintegral_iSup](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Integral/Lebesgue/Add.lean#L34-L35)。非負の可測関数の増加列について、(XVI-3) の $h$ を各点での上限で、積分の極限を積分の上限で表しています。値は $+\infty$ でもかまいません。

<a id="p16-8"></a>

## 8. 単関数近似と積分の線形性

<a id="p16-8a"></a>

### 8-a. 同じ刻みで二つの関数を近似する

実数 $x$ に対して $\lfloor x\rfloor$ は $x$ 以下の最大の整数です。非負可測関数 $h$ を高さ $n$ で切り、下へ $2^{-n}$ 刻みに丸めます。

$$
s_n(h)=2^{-n}\lfloor 2^n\min(h,n)\rfloor.\tag{XVI-4}
$$

値 $k/2^n$ の集合は $0\le k<n2^n$ なら $\{k/2^n\le h<(k+1)/2^n\}$、上端では $\{h\ge n\}$ です。有限個の可測集合に分かれるので単関数です。次の段階では上限が上がり、以前の格子点もすべて使えるため、小さくなることはありません。$h(t)<\infty$ なら $n>h(t)$ で差は $2^{-n}$ 未満、$h(t)=\infty$ なら $s_n(h)(t)=n$ です。従って $s_n(h)\uparrow h$ です。<a id="cite16-21"></a><sup>[＊21](#ref16-21)</sup>

非負可測関数 $g,h$ について $s_n(g)+s_n(h)$ は非負単関数で、$g+h$ に向かい増加します。(XVI-3)、単関数の加法性、非負数の増加列の和の極限の順で、

$$
\int(g+h)=\lim_n\int(s_n(g)+s_n(h))
=\lim_n\left(\int s_n(g)+\int s_n(h)\right)=\int g+\int h.\tag{XVI-5}
$$

(XVI-5) は非負可測関数の積分の加法性です。<a id="cite16-22"></a><sup>[＊22](#ref16-22)</sup>どちらかの積分が無限大なら、その関数だけを積分した値以上になるので、和の積分も無限大です。実数 $a>0$ についても $a s_n(h)\uparrow ah$ と単関数のスカラー倍の性質から $\int ah=a\int h$ です。$a=0$ なら零関数とし、その積分は零とします。

<a id="p16-8b"></a>

### 8-b. 符号のある関数と複素数値の関数

実数値の可測関数 $f$ について $f^+=\max(f,0)$、$f^-=\max(-f,0)$ とします。$f=f^+-f^-$、$|f|=f^++f^-$ です。(XVI-5) により $\int|f|<\infty$ は両部分の積分が有限であることと同値です。このとき可積分といい、

$$
\int f:=\int f^+-\int f^-.\tag{XVI-6}
$$

$u,v$ が非負で積分が有限、$f=u-v$ なら $|f|\le u+v$ から可積分です。$f^++v=f^-+u$ に (XVI-5) を使い、有限の数を移項すれば $\int f=\int u-\int v$ です。したがって $f+g=(f^++g^+)-(f^-+g^-)$ で正負をまとめてもよく、(XVI-5) から積分は和に分かれます。負の定数倍では正負が入れ替わります。また $f\le g$ なら $\int(g-f)\ge0$ より $\int f\le\int g$ です。

複素数値の $f=u+iv$ では実部 $u$ と虚部 $v$ が可測であることを可測の定義とします。$|u|,|v|\le|f|\le|u|+|v|$ なので、両方の可積分性は $\int|f|<\infty$ と同値です。$\int f:=\int u+i\int v$ と定めます。$if=-v+iu$ から $\int if=i\int f$ で、実数についての線形性と合わせて複素線形です。虚部の符号を変えると $\int f^\ast=(\int f)^\ast$ も分かります。

**出典**

<a id="ref16-21"></a>[＊21](#cite16-21)　Mathlib の [eapprox](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Function/SimpleFunc.lean#L867-L888) も、非負可測関数を単関数の増加列で下から近似します。(XVI-4) では刻みを $2^{-n}$ としました。

<a id="ref16-22"></a>[＊22](#cite16-22)　Mathlib の [lintegral_add_left](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Integral/Lebesgue/Add.lean#L291-L292) は二つの非負関数のうち左の関数に可測性を仮定します。本文では両方を可測としました。

<a id="p16-9"></a>

## 9. 長さ零の集合と連続関数の積分

<a id="p16-9a"></a>

### 9-a. どの違いを無視できるか

測度零の可測集合を零集合と呼びます。可算個の零集合の和集合は可算劣加法性で測度零です。零集合 $Z$ の部分集合 $B$ も外測度が零です。任意の $A\subseteq D$ について $\lambda^\ast(A\cap B)=0$ かつ $\lambda^\ast(A\setminus B)\le\lambda^\ast(A)$ です。逆向きの不等式は劣加法性で出るので、(XVI-0b) の可測性の条件を満たします。

非負の可測関数 $h$ が $Z$ の外で零なら、下にある非負単関数の正の値の集合はすべて $Z$ に含まれます。(XVI-2) の候補の積分はすべて零で、$\int h=0$ です。$Z$ 上で無限大でも成り立ちます。逆に $\int h=0$ なら正の整数 $n$ ごとに、積分の単調性と (XVI-0h) から

$$
0=\int h\ge\int \frac1n\mathbf1_{\{h\ge1/n\}}
=\frac1n\lambda(\{h\ge1/n\})\ge0.
$$

両端が $0$ なので、どの正の整数 $n$ についても $\lambda(\{h\ge1/n\})=0$ です。$\{h>0\}=\bigcup_{n\ge1}\{h\ge1/n\}$ は可算個の零集合の和集合です。従って $h$ は零集合の外で零です。このことを「ほとんど至る所で零」といいます。

これで次の同値が示せました。<a id="cite16-23"></a><sup>[＊23](#ref16-23)</sup>

$$
h\ge0:\qquad \int h=0\quad\Longleftrightarrow\quad h=0\ \text{ほとんど至る所}.\tag{XVI-7}
$$

零集合だけで値を変えても、非負関数をその集合の内と外に分ければ (XVI-5) で積分は変わりません。可積分な関数では実部・虚部の正負に同じ議論を使えます。一点だけの集合は長さ零の区間です。これで [§1-c](#p16-1c) に挙げた (XV-28) の原点での置き換えも正当化できました。

<a id="p16-9b"></a>

### 9-b. リーマン和との一致

実数値の連続関数 $f$ は §5 から可測で、Part XV の有界性の証明から $|f|\le M$ となる有限な $M$ があります。$\int |f|\le 2M$ で可積分です。$\varepsilon>0$ に対し一様連続性から、距離が $\delta$ 未満なら値の差が $\varepsilon/2$ 未満となる $\delta>0$ を取ります。幅がすべて $\delta$ 未満の分割で、端点の重複を避けるよう小区間 $I_j$ を左閉右開とし、最後だけ右端も入れます。各小区間の閉包で標本点 $\xi_j$ を選びます。

単関数 $s=\sum_j f(\xi_j)\mathbf1_{I_j}$ には $s-\varepsilon/2\le f\le s+\varepsilon/2$ が成り立ちます。積分の単調性と $\lambda(D)=2$ から

$$
\left|\int f-\sum_j f(\xi_j)\lambda(I_j)\right|
=\left|\int f-\int s\right|\le\frac{\varepsilon}{2}\cdot2=\varepsilon.
$$

任意の標本点で成り立つのでリーマン和の極限がルベーグ積分です。区間を分けても同じ評価が使え、有限個の端点の値は §9-a で無視できます。これで Part XV の連続関数の内積と、区間ごとに連続な式に分けた符号関数の例を同じ積分で扱えます。

**出典**

<a id="ref16-23"></a>[＊23](#cite16-23)　Mathlib の [lintegral_eq_zero_iff](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Integral/Lebesgue/Basic.lean#L337-L338)。非負可測関数について、積分が零であることと、ほとんど至る所で零であることの同値です。

<a id="p16-10"></a>

## 10. L² の定義と内積

<a id="p16-10a"></a>

### 10-a. 零集合での違いを同一視する

$D$ 上の有限な複素数値可測関数 $f$ で $\int |f|^2<\infty$ となるものを集めます。ここで「有限」は各点で値が複素数であるという意味で、有界性は求めません。$f=u+iv$ なら $|f|^2=u^2+v^2$ は §5 の実数値関数の性質から可測です。$|f|$ も $c\ge0$ では $\{|f|>c\}=\{|f|^2>c^2\}$、$c<0$ では集合全体になるので可測です。

$f\sim g$ を「$\{t:f(t)\ne g(t)\}$ が零集合」と定めます。自分自身との差の集合は空、左右の交換でも集合は同じです。$f\ne h$ となる点は $f\ne g$ または $g\ne h$ となる点なので、零集合の和集合の性質から推移律も成り立ちます。この同値関係でまとめた一つの組を同値類と呼び、同値類の全体を $L^2(D;\mathbb C)$ と定義します。<a id="cite16-24"></a><sup>[＊24](#ref16-24)</sup>実数値に限れば $L^2(D;\mathbb R)$ です。以下、代表元と同値類に同じ文字を使います。

積分と空間の名は、数学者アンリ・ルベーグ（Henri Lebesgue）に由来します。<a id="cite16-25"></a><sup>[＊25](#ref16-25)</sup>$L^2$ はルベーグ空間の一つで、肩の $2$ は絶対値の2乗を積分することを表します。

代表元を変えても和やスカラー倍が変わるのは例外集合の和集合の中だけです。複素数の三角不等式と $(|f|-|g|)^2\ge0$ から

$$
|f+g|^2\le (|f|+|g|)^2\le 2|f|^2+2|g|^2,\qquad
|af|^2=|a|^2|f|^2\quad(a\in\mathbb C).
$$

右辺の積分は有限なので和とスカラー倍で閉じます。ベクトル空間の規則は各点の演算から受け継ぎます。

<a id="p16-10b"></a>

### 10-b. 内積から三角不等式まで

$2|f^\ast g|=2|f||g|\le |f|^2+|g|^2$ から $f^\ast g$ は可積分です。§9-a により次の値は代表元に依存しません。

$$
\langle f,g\rangle:=\int f^\ast g,\qquad
\|f\|_2:=\sqrt{\langle f,f\rangle}=\left(\int |f|^2\right)^{1/2}.\tag{XVI-8}
$$

積分の線形性と共役の性質から、第2引数について線形で、引数を入れ替えると複素共役になります。$\|f\|_2^2\ge0$ で、(XVI-7) を $|f|^2$ に使うと、零になるのは零関数の同値類だけです。これが同値類に移った理由です。

$f\ne0$ のとき $c=\langle f,g\rangle/\|f\|_2^2$ と置きます。第1引数の係数は共役になるので

$$
\begin{aligned}
0\le\|g-cf\|_2^2
&=\|g\|_2^2-c\langle g,f\rangle-c^\ast\langle f,g\rangle+|c|^2\|f\|_2^2\\
&=\|g\|_2^2-\frac{|\langle f,g\rangle|^2}{\|f\|_2^2}.
\end{aligned}
$$

負の2項と正の最終項が同じ絶対値を持ちます。移項して $\|f\|_2^2$ を掛け、両辺の非負の平方根を取ります。$f=0$ の場合も両辺が零です。これでコーシー・シュワルツの不等式が得られます。

$$
|\langle f,g\rangle|\le\|f\|_2\|g\|_2 .\tag{XVI-8a}
$$

$$
\begin{aligned}
\|f+g\|_2^2
&=\|f\|_2^2+2\operatorname{Re}\langle f,g\rangle+\|g\|_2^2\\
&\le\|f\|_2^2+2\|f\|_2\|g\|_2+\|g\|_2^2
=(\|f\|_2+\|g\|_2)^2 .
\end{aligned}
$$

実部は絶対値以下なので (XVI-8a) が使えます。両辺の非負の平方根を取れば三角不等式です。

$$
\|f+g\|_2\le\|f\|_2+\|g\|_2.\tag{XVI-9}
$$

**出典**

<a id="ref16-24"></a>[＊24](#cite16-24)　Mathlib の [Lp](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Function/LpSpace/Basic.lean#L87-L90) と [toLp_eq_toLp_iff](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Function/LpSpace/Basic.lean#L117-L118)。ほとんど至る所で等しい関数が $L^p$ の同じ元を表します。

<a id="ref16-25"></a>[＊25](#cite16-25)　原注　英語版 Wikipedia「[Lp space](https://en.wikipedia.org/wiki/Lp_space)」。ルベーグ空間の名称を参照。

<a id="p16-11"></a>

## 11. L² の完備性

<a id="p16-11a"></a>

### 11-a. 差のノルムの和を小さくする

$L^2$ のコーシー列 $(f_n)_{n\ge1}$ を取り、可算選択公理を使って各項の代表元を一つずつ固定します。代表元を別のものに替えても、各項で違いが出るのは零集合上だけです。列全体でそのような集合を合わせても測度は零です。元の列が各点で収束するとは仮定しません。

正の整数 $k$ を固定します。コーシー列の定義から、$n,m\ge N_k$ なら $\|f_n-f_m\|_2<2^{-k}$ となる最小の正の整数 $N_k$ を取れます。二つの添字をこの範囲に入れたまま、抜き出す項の添字を必ず増やします。$n_1=N_1$、$n_{k+1}=\max(N_{k+1},n_k+1)$ とすれば、両添字が $N_k$ 以上なので

$$
d_k:=f_{n_{k+1}}-f_{n_k},\qquad \|d_k\|_2<2^{-k}.\tag{XVI-10}
$$

部分和 $G_m=\sum_{k=1}^m |d_k|$ は非負で増加します。$\||d_k|\|_2=\|d_k\|_2$ なので、(XVI-9) を有限回使います。

$$
\|G_m\|_2\le\sum_{k=1}^m\|d_k\|_2
\le\sum_{k=1}^m 2^{-k}=1-2^{-m}\le1 .
$$

ここでの $G=\sup_m G_m$ は各点で取った上限で、まだ $L^2$ での極限ではありません。$G_m^2\uparrow G^2$ に (XVI-3) を適用します。

$$
\int G^2=\lim_m\int G_m^2=\lim_m\|G_m\|_2^2\le1.\tag{XVI-11}
$$

$Z=\{G=\infty\}$ は $\bigcap_{l\ge1}\{G>l\}$ なので可測です。任意の正の整数 $l$ に対し $l^2\mathbf1_Z\le G^2$ なので、$l^2\lambda(Z)\le1$ です。$l$ に上限はなく、$\lambda(Z)=0$ です。

<a id="p16-11b"></a>

### 11-b. 点ごとに候補を作り、ノルムで確かめる

$D\setminus Z$ では $\sum_k|d_k(t)|<\infty$ です。複素級数の部分和どうしの差は対応する絶対値の尾和以下なのでコーシー列です。ここで使う完備性は**複素数**のものです。実部・虚部のコーシー列はそれぞれ実数の中で収束します。実数については、有界なコーシー列の第 $n$ 項以降の下限と上限を両端にした閉区間が入れ子になり、幅はコーシー条件で零に近づきます。有界性は、十分先のすべての項が一つの項から距離 $1$ 以内に入り、それ以前は有限個だからです。区間縮小法の原理で得る共通点に各項が収束します。

$$
f(t):=\begin{cases}
f_{n_1}(t)+\displaystyle\sum_{k=1}^\infty d_k(t)&(t\notin Z),\\
0&(t\in Z).
\end{cases}\tag{XVI-12}
$$

(XVI-10) の差を有限個足すと、$j\ge2$ について途中の項が相殺します。

$$
f_{n_1}+\sum_{k=1}^{j-1}d_k
=f_{n_1}+(f_{n_2}-f_{n_1})+\cdots+(f_{n_j}-f_{n_{j-1}})
=f_{n_j}.\tag{XVI-12a}
$$

$Z$ の外では左辺が (XVI-12) の $f$ に各点で近づきます。$Z$ 上でも収束するように、右辺に $\mathbf1_{D\setminus Z}$ を掛けます。すると $f$ は可測関数 $f_{n_j}\mathbf1_{D\setminus Z}$ の各点極限です。実部と虚部それぞれの各点極限に (XVI-0e)、(XVI-0f) を使えば、極限も可測です。$Z$ の外では $|f|\le |f_{n_1}|+G$ です。従って $|f|^2\le 2|f_{n_1}|^2+2G^2$ がほとんど至る所で成り立ち、(XVI-11) と §9-a より $f\in L^2$ です。

$n_j$ からの差には、$Z$ の外で $|f-f_{n_j}|\le\sum_{k=j}^\infty|d_k|$ が成り立ちます。(XVI-12a) から残るのは $k=j$ 以降の項です。非負の有限和の二乗は項を増やすと小さくならないので、(XVI-3) を適用できます。零集合上の違いは (XVI-7) により積分に影響しません。$m\ge j$ として

$$
\begin{aligned}
\|f-f_{n_j}\|_2^2
&\le\lim_{m\to\infty}\int\Big(\sum_{k=j}^m|d_k|\Big)^2\\
&\le\lim_{m\to\infty}\Big(\sum_{k=j}^m2^{-k}\Big)^2
=(2^{1-j})^2 .
\end{aligned}\tag{XVI-13}
$$

2行目は (XVI-9)、(XVI-10) によります。最後は初項 $2^{-j}$、公比 $1/2$ の等比級数なので、和は $2^{-j}/(1-1/2)=2^{1-j}$ です。これで部分列がノルムで $f$ に収束します。

$\varepsilon>0$ に対し、元の列のコーシー条件から、$n,m\ge N$ で差のノルムが $\varepsilon/2$ 未満になる $N$ を取ります。$n_j\ge N$ かつ $2^{1-j}<\varepsilon/2$ となる $j$ を一つ固定すれば、すべての $n\ge N$ で

$$
\|f_n-f\|_2\le\|f_n-f_{n_j}\|_2+\|f_{n_j}-f\|_2
<\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon.
$$

したがって元の列が $L^2$ の元に収束します。実数値の列なら (XVI-12) の和も実数値で、[§1-a の目標1](#p16-1a) の完備性が示せました。<a id="cite16-26"></a><sup>[＊26](#ref16-26)</sup>

部分列や代表元の選び方で別の極限 $g$ も得られたとすると、(XVI-9) より $\|f-g\|_2\le\|f-f_n\|_2+\|f_n-g\|_2$ です。右辺が零に近づくので、(XVI-7) と (XVI-8) により $f,g$ は同じ同値類です。

完備な内積空間をヒルベルト空間と呼びます。ここまでに直交展開やパーセバルの等式は使っていません。

<a id="p16-11c"></a>

### 11-c. 原点でだけ和が無限大になる例

(XVI-11) で積分が有限なら、$Z$ は空でしょうか。この小節では $k=1,2,\ldots$ について、入れ子になった区間の指示関数を差に選びます。

$$
a_k=4^{-(k+1)},\quad d_k=\mathbf1_{[0,a_k]},\quad
f_1=0,\quad f_{n+1}=f_n+d_n .\tag{XVI-13a}
$$

$d_k^2=d_k$ なので、(XVI-0h) から $\|d_k\|_2^2=a_k$ です。従って $\|d_k\|_2=2^{-k-1}<2^{-k}$ です。$m>n$ なら

$$
\|f_m-f_n\|_2
\le\sum_{k=n}^{m-1}\|d_k\|_2
=\sum_{k=n}^{m-1}2^{-k-1}
=2^{-n}-2^{-m}<2^{-n}.
$$

この列はコーシー列で、(XVI-10) には $n_k=k$ を使えます。ところが $G_m(0)=m$ です。$t<0$ では常に零、$t>0$ では $a_k<t$ となった後は和は増えません。従って $Z=\{0\}$ です。原点では (XVI-12) に従い $f(0)=0$ と置きます。

差の大きさも求めてみます。正の整数 $j$ と $m\ge j$ に対し、$H_{j,m}=\sum_{k=j}^m d_k$、$H_j=\sup_{m\ge j}H_{j,m}$ とします。原点の外では $f-f_j=H_j$ です。有限和に (XVI-9) を使い、$H_{j,m}^2\uparrow H_j^2$ に (XVI-3) を使うと、

$$
\int H_j^2
=\lim_{m\to\infty}\|H_{j,m}\|_2^2
\le\left(\sum_{k=j}^\infty 2^{-k-1}\right)^2=4^{-j}.\tag{XVI-13b}
$$

区間の重なりを数えれば、積分の値を正確に求められます。$k>j$ では $[0,a_k]\subset[0,a_j]$ なので $d_jd_k=d_k$ です。$m>j$ のとき

$$
\begin{aligned}
H_{j,m}^2
&=d_j^2+2d_jH_{j+1,m}+H_{j+1,m}^2\\
&=d_j+2H_{j+1,m}+H_{j+1,m}^2 .
\end{aligned}
$$

各項を積分してから $m$ を増やします。第2項では (XVI-0h) と公比 $1/4$ の等比級数から

$$
\lim_{m\to\infty}\int H_{j+1,m}
=\sum_{k=j+1}^\infty a_k
=\frac{a_j/4}{1-1/4}=\frac{a_j}{3}.
$$

両辺の二乗の項には (XVI-3) が使えます。従って

$$
\int H_j^2
=a_j+2\frac{a_j}{3}+\int H_{j+1}^2
=\frac53 a_j+\int H_{j+1}^2 .
$$

この等式を $j$ から $m$ まで順に使うと、最後に残る $\int H_{m+1}^2$ は (XVI-13b) より $4^{-(m+1)}$ 以下です。$m\to\infty$ とし、原点だけの違いは (XVI-7) で除くと、

$$
\|f-f_j\|_2^2
=\int H_j^2
=\frac53\sum_{k=j}^\infty a_k
=\frac53\frac{4^{-(j+1)}}{1-1/4}
=\frac59\,4^{-j}.\tag{XVI-13c}
$$

$j=1$ では $f_1=0$ なので $\|f\|_2^2=5/36$ です。ノルムでの誤差は零に近づきますが、選んだ代表元では $f_j(0)=j-1$ です。測度零の例外を処理する箇所がここにあります。

**出典**

<a id="ref16-26"></a>[＊26](#cite16-26)　Mathlib の [instCompleteSpace](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Function/LpSpace/Complete.lean#L393-L396)。値域が完備で $1\le p$ の場合の定理です。ここでは値域を実数または複素数とし、$p=2$ としました。

<a id="p16-12"></a>

## 12. 連続関数による近似

<a id="p16-12a"></a>

### 12-a. 単関数まで近づける

任意の $f\in L^2$ と $\varepsilon>0$ に対し、連続関数 $h$ で $\|f-h\|_2<\varepsilon$ とできることを、連続関数が $L^2$ で**稠密**であるといいます。ここでは複素数値の $f$ に対しては複素数値の $h$ を許します。実部と虚部はそれぞれ連続なので、§9-b からどちらも有界で、区間 $D$ は有限の長さを持つので $h$ は $L^2$ に属します。

値域をそろえる理由を確認します。たとえば $f(t)=i$ とし、$h$ を実数値に限ると、

$$
\|f-h\|_2^2=\int_D |i-h(t)|^2\,d\lambda
=\int_D(1+h(t)^2)\,d\lambda\ge\lambda(D)=2.
$$

これでは任意の精度の近似はできません。

最初に、$f$ の値が非負の実数の場合を考えます。(XVI-4) の $s_n=s_n(f)$ は $0\le s_n\le f$ を満たすので、

$$
0\le(f-s_n)^2\le(f-s_n)(f+s_n)=f^2-s_n^2 .
$$

$s_n^2\uparrow f^2$ なので、(XVI-3) より $\int s_n^2\to\int f^2<\infty$ です。上の不等式を積分するとき、右辺の二つの積分は有限です。従って

$$
0\le\|f-s_n\|_2^2\le\int f^2-\int s_n^2\longrightarrow0.\tag{XVI-13d}
$$

複素数値なら、実部と虚部をそれぞれ正負の部分に分けます。各部分は $|f|$ 以下なので $L^2$ に属し、(XVI-13d) により一つずつノルムの誤差を $\varepsilon/8$ 未満にできます。符号と $i$ を戻して足せば、(XVI-9) で誤差は $4\varepsilon/8=\varepsilon/2$ 未満です。各部分で値が一定の集合を四つずつ交差させると、有限個の可測集合に分かれます。その各集合で和も一定なので、得た関数 $s$ は複素数値の単関数です。

<a id="p16-12b"></a>

### 12-b. 可測集合の指示関数を連続関数で近似する

まず、区間 $D$ の中で「開いている」とは、その集合の各点 $t$ に対し、ある $r>0$ で $(t-r,t+r)\cap D$ が集合に含まれることとします。補集合が $D$ の中で開いている集合を、$D$ の中で閉じているといいます。たとえば $(0,1]$ は $D=[-1,1]$ の中では開いています。右端 $1$ で右側にはみ出した部分は $D$ に入らないからです。

可測集合 $A\subseteq D$ と $\eta>0$ を取ります。(XVI-0c) により $\lambda(A)=\lambda^\ast(A)$ です。外測度は (XVI-0a) の下限なので、$A$ を覆う開区間 $(a_k,b_k)$ の列で、幅の和が $\lambda(A)+\eta$ 未満になるものを選べます。

$$
O=\bigcup_{k=1}^\infty\big((a_k,b_k)\cap D\big).
$$

各点 $t\in O$ には $a_k<t<b_k$ を満たす $k$ があり、$r=\min(t-a_k,b_k-t)>0$ を使えます。よって $O$ は $D$ の中で開いています。各区間と $D$ の共通部分は可測で、長さは元の幅以下です。その可算和集合 $O$ も可測です。$A\subseteq O$ と可算劣加法性から

$$
\lambda(A)\le\lambda(O)
\le\sum_{k=1}^\infty\lambda((a_k,b_k)\cap D)
\le\sum_{k=1}^\infty(b_k-a_k)<\lambda(A)+\eta .
$$

$O$ は $A$ と $O\setminus A$ の互いに素な和集合で、どちらの測度も有限です。従って $\lambda(O\setminus A)=\lambda(O)-\lambda(A)<\eta$ です。

$D\setminus A$ に同じ手順を使って開いた集合 $V$ で覆い、$F=D\setminus V$ とします。$F$ は $D$ の中で閉じ、$F\subseteq A$、$\lambda(A\setminus F)=\lambda(V\setminus(D\setminus A))<\eta$ です。従って

$$
F\subseteq A\subseteq O,\qquad
\lambda(O\setminus F)=\lambda(O\setminus A)+\lambda(A\setminus F)<2\eta.\tag{XVI-14}
$$

$F$ と $B=D\setminus O$ がともに空でないとします。これらはどちらも $D$ の中で閉じています。空でない閉集合 $C\subseteq D$ への距離を $d(t,C)=\inf_{z\in C}|t-z|$ とします。この下限は、空でない集合の下限で、$0$ 以上 $2$ 以下です。

任意の $z\in C$ について $d(t,C)\le |t-z|\le |t-u|+|u-z|$ です。左端が $z$ によらないので右端の下限を取れます。次に $t,u$ を入れ替えると、

$$
\begin{aligned}
d(t,C)-d(u,C)&\le |t-u|,\\
d(u,C)-d(t,C)&\le |u-t| .
\end{aligned}
$$

従って $|d(t,C)-d(u,C)|\le |t-u|$ が成り立ち、距離は連続です。$t\in C$ なら $z=t$ を選べるので距離は零です。$t\notin C$ なら補集合が開いていて、$(t-r,t+r)\cap D$ が $C$ と交わらない $r>0$ があります。このときどの $z\in C$ に対しても $|t-z|\ge r$ なので距離は正です。

$F$ と $B$ は交わらないので二つの距離は同時に零になりません。そこで

$$
h_A(t)=\frac{d(t,B)}{d(t,B)+d(t,F)}.\tag{XVI-15}
$$

これは連続で $0\le h_A\le1$、$F$ 上で $1$、$B$ 上で $0$ です。$F$ が空なら定数 $0$、$F$ が空でなく $B$ が空なら定数 $1$ にすれば、同じ条件を満たします。差があるのは $O\setminus F$ の中だけで、絶対値は高々 $1$ です。(XVI-0h) と (XVI-14) から

$$
\|\mathbf1_A-h_A\|_2^2\le\int\mathbf1_{O\setminus F}
=\lambda(O\setminus F)<2\eta.\tag{XVI-16}
$$

<a id="p16-12c"></a>

### 12-c. 係数を戻す

(XVI-13d) を使って作った単関数を $s=\sum_{i=1}^l c_i\mathbf1_{A_i}$ と書き、$C_0=\sum_i|c_i|$ とします。$C_0=0$ なら係数はすべて零なので、連続関数 $h=0$ を選べます。$C_0>0$ の場合は、各集合に (XVI-16) を $\eta=\varepsilon^2/(8C_0^2)$ で使います。すると

$$
\|\mathbf1_{A_i}-h_{A_i}\|_2
<\sqrt{2\eta}=\sqrt{\frac{\varepsilon^2}{4C_0^2}}=\frac{\varepsilon}{2C_0}.
$$

$h=\sum_i c_i h_{A_i}$ は有限和なので連続です。(XVI-9) を使い、少なくとも一つは $|c_i|>0$ であることに注意すると、

$$
\|s-h\|_2\le\sum_i |c_i|\|\mathbf1_{A_i}-h_{A_i}\|_2
<C_0\frac{\varepsilon}{2C_0}=\frac{\varepsilon}{2}.
$$

どちらの場合も $\|s-h\|_2<\varepsilon/2$ です。単関数までの誤差と合わせて

$$
\|f-h\|_2\le\|f-s\|_2+\|s-h\|_2
<\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon.\tag{XVI-16a}
$$

実数値の $f$ には実部の正負だけで進めれば $h$ も実数値です。[§1-a の目標2](#p16-1a) で指定したのは二乗誤差です。$\delta>0$ に対して (XVI-16a) で $\varepsilon=\sqrt\delta$ とすれば、ノルムの定義から

$$
\int_{-1}^1\big(f(t)-h(t)\big)^2\,dt
=\|f-h\|_2^2<(\sqrt\delta)^2=\delta.
$$

これが (XVI-0) です。<a id="cite16-27"></a><sup>[＊27](#ref16-27)</sup>

<a id="p16-12d"></a>

### 12-d. 段差をどの程度近似できるか

$A=[0,1]$ の指示関数で、(XVI-15) の距離を実際に求めます。$0<\delta<1$ とし、(XVI-14) で $\eta=2\delta$ として

$$
F=[\delta,1],\qquad O=(-\delta,1],\qquad B=D\setminus O=[-1,-\delta]
$$

を使います。$O\setminus A$ と $A\setminus F$ の長さはそれぞれ $\delta<\eta$ です。$-\delta<t<\delta$ のとき、$B$ の最も近い点は $-\delta$、$F$ の最も近い点は $\delta$ です。従って二つの距離は $t+\delta$ と $\delta-t$、その和は $2\delta$ です。両側の定数部分も合わせると、

$$
h_A(t)=\begin{cases}
0 &(-1\le t\le-\delta),\\
\displaystyle\frac{t+\delta}{2\delta} &(-\delta<t<\delta),\\
1 &(\delta\le t\le1).
\end{cases}\tag{XVI-16b}
$$

誤差が生じるのは中央の区間だけです。負の側で $t$ を $-t$ に置き換えると、両側の積分は同じになります。原点の値は (XVI-7) により積分に影響しません。

$$
\begin{aligned}
\|\mathbf1_A-h_A\|_2^2
&=\int_{-\delta}^0\left(\frac{t+\delta}{2\delta}\right)^2 dt
 +\int_0^\delta\left(\frac{\delta-t}{2\delta}\right)^2 dt\\
&=\frac{2}{4\delta^2}\int_0^\delta(\delta-t)^2\,dt\\
&=\frac{1}{2\delta^2}\left[-\frac{(\delta-t)^3}{3}\right]_{0}^{\delta}
=\frac{\delta}{6}.
\end{aligned}\tag{XVI-16c}
$$

ここで $\delta=1/j$（整数 $j\ge2$）とすると、(XVI-16b) は (XV-26) の $(1+f_j)/2$ です。$\mathbf1_A$ も原点以外では (XV-27) の $(1+\operatorname{sgn})/2$ です。従って (XV-28) の二乗積分の $1/4$ 倍、すなわち $(2/(3j))/4=1/(6j)$ となり、(XVI-16c) と一致します。

一方、原点では $h_A(0)=1/2$ で、$\mathbf1_A(0)=1$ です。実は、ほかの連続関数を使っても、区間全体の誤差の上限を $1/2$ 未満にはできません。連続な $h$ は有界なので誤差にも有限の上限があります。これを $M=\sup_{t\in D}|\mathbf1_A(t)-h(t)|$ とします。$t<0$ なら $|h(t)|\le M$ なので、左から原点に近づけると連続性から $|h(0)|\le M$ です。原点では $|1-h(0)|\le M$ です。三角不等式で

$$
1=|(1-h(0))+h(0)|\le |1-h(0)|+|h(0)|\le2M .
$$

この例で任意に小さくできたのは、(XVI-16c) で求めた二乗積分です。

**出典**

<a id="ref16-27"></a>[＊27](#cite16-27)　Mathlib の [ContinuousMap.toLp_denseRange](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/MeasureTheory/Function/ContinuousMapDense.lean#L358-L366)。コンパクトな定義域と弱正則な有限測度のもとで、$1\le p<\infty$ の場合の定理です。本文では区間上で連続関数を構成しました。

<a id="p16-13"></a>

## 13. 各点収束とノルム収束の二つの反例

各点収束は選んだ代表元についての主張です。ノルムは零集合上での変更を検出しません。ここでは零集合上の取り方だけでは解消しない違いも調べます。

**各点で零に近づいてもノルムは減らない例**。$n\ge1$ で $g_n=\sqrt n\,\mathbf1_{(0,1/n]}$ とします。$t\le0$ なら常に零、$t>0$ なら $n>1/t$ で零です。一方で

$$
\|g_n\|_2^2=n\,\lambda((0,1/n])=n\cdot\frac1n=1.
$$

$g_n^2$ の高さは増え、支えの区間は縮むので、これは (XVI-3) の増加列ではありません。

**ノルムが零に近づいても各点で収束しない例**。$k=0,1,\ldots$ の各段で、$[0,1)$ を長さ $2^{-k}$ の区間に分け、左から順に指示関数を並べます。$0\le j<2^k$ に対し

$$
u_{2^k+j}=\mathbf1_{[j2^{-k},(j+1)2^{-k})},\qquad
\|u_{2^k+j}\|_2^2=2^{-k}.
$$

添字が大きくなると段 $k$ も大きくなるので、列はノルムで零に収束します。しかし $[0,1)$ の各点で、各段にちょうど1回は値が $1$、$k\ge1$ ならほかの区間で $0$ です。両方が無限回現れ、測度 $1$ の集合で収束しません。各項の代表元を変えても変更した零集合の可算和の外ではこの事実が残ります。§11 で各点の極限を作ったのは選び出した部分列です。

<a id="p16-14"></a>

## 14. 実数値の連続関数でのパーセバルの等式

**パーセバルの等式**：完全性を、係数の言葉で書き直します。$C([-1,1];\mathbb R)$ の関数 $f$ と $s_N$ の離れ具合は、(XV-7) の両端で次のように書けました。

$$
\langle f-s_N,f-s_N\rangle=\langle f,f\rangle-\sum_{k=0}^N\langle e_k,f\rangle^2
$$

組 $e_0,e_1,e_2,\dots$ は完全なので、左辺は $N\to\infty$ で $0$ に近づきます。したがって、右辺の係数の2乗の和は $\langle f,f\rangle$ に近づき、無限個の和として次の式が成り立ちます。これを**パーセバルの等式**と呼びます。

$$
\sum_{k=0}^\infty\langle e_k,f\rangle^2=\langle f,f\rangle\tag{XVI-17}
$$

有限次元で $v=\sum_k c_k u_k$ と正規直交基底で展開したとき、$\langle v,v\rangle=\sum_{j,k}c_j^\ast c_k\delta_{jk}=\sum_k|c_k|^2$ です。(XVI-17) はこの等式を実数値の連続関数で無限和に広げたものです。有限次元で組が空間を張ることに対応する条件が、ノルムでの近似による完全性です。

完全でない組では、等式が成り立たない関数があります。偶数次の $\chi_0,\chi_2,\chi_4,\dots$ だけから作った組の関数は、どれも偶関数です（偶関数の組から作る $r$ は偶関数で、$y=\chi_k-r$ も偶関数だからです）。$\chi_1$ を規格化した $\sqrt{3/2}\,\chi_1$（$\langle\chi_1,\chi_1\rangle=\int_{-1}^1t^2\,dt=\frac23$ なので、ノルムの2乗は $\frac32\cdot\frac23=1$）は奇関数なので、組の各関数との積は奇関数で、その $[-1,1]$ での積分、つまり内積はどれも $0$ です。そのため、係数の2乗の和は $0$ で、ノルムの2乗 $1$ に届きません。

**ここで読み分けます。** [Part XV §5](#p15-5) から来た場合は [Part XV §6](#p15-6) に戻ります。ここまでで使った無限和は、有限和の極限です。以下では [§2-c](#p16-2c) で調べた非負の数の和を使い、任意の正規直交系について考えます。

このことは、[Part IV §2](#p4-2) のボルン則と関係します。ボルン則では、計算基底で測ったときに、ある結果が出る確率は、状態をその基底で展開した係数の絶対値の2乗です。その確率の和が $1$ になることは、(IX-2) で、射影演算子の和が恒等演算子になること (IX-1) と、状態が規格化されていることから示しました。有限次元では、正規直交基底は空間全体を張るので、係数の絶対値の2乗の和は、いつも状態のノルムの2乗 $1$ に等しくなります。

正規直交な組の要素を1つずつ測定の結果に対応させ、その組が無限個の要素を持つ場合は、組が完全でなければ、係数の絶対値の2乗の和が $1$ に届かない状態があります（上の $\sqrt{3/2}\,\chi_1$ では $0$ です）。一般の正規直交な組 $\varphi_0,\varphi_1,\varphi_2,\dots$ で、このことを確かめます。この項目の初めの式で、$e_k$ を $\varphi_k$ に、$s_N$ を $p_N$（組の最初の $N+1$ 本と $f$ との内積を係数にして足した和）に替えると（完全性を定めたところで述べたとおり、使うのは、組が正規直交であることと内積の性質だけです）、次の式になります。

$$
\langle f-p_N,f-p_N\rangle=\langle f,f\rangle-\sum_{k=0}^N\langle\varphi_k,f\rangle^2
$$

組が完全でなければ、完全性を定めたところで述べた条件（どんな正の数に対しても、ある $N$ で離れ具合がその数より小さくなる）が成り立たない $f$ と正の数があります。その $f$ では、どの $N$ でも、左辺はその正の数以上です。そのため、係数の2乗の和は、どの $N$ でも $\langle f,f\rangle$ からその正の数を引いた値以下で、無限個の和も $\langle f,f\rangle$ に届きません。

左辺が正なので、$f$ は $0$ ではなく、$\langle f,f\rangle>0$ です。$f$ を $\sqrt{\langle f,f\rangle}$ で割って規格化すると、係数の2乗の和も $\langle f,f\rangle$ も $\frac1{\langle f,f\rangle}$ 倍になるので、規格化した状態では、係数の2乗の和は $1$ に届きません。その状態では、組の要素に対応させた結果だけでは、確率の和が $1$ にならず、測定の結果を尽くしていません。どの規格化された状態についても、組の要素に対応させた結果の確率の和が $1$ になるには、組が完全で、パーセバルの等式が成り立つことが要ります。

(IX-1) の「完全性」（射影演算子の和が恒等演算子になること）は、組の要素への射影演算子でいえば、組の完全性にあたります。$\mathbb C^n$ で $|u\rangle\langle u|$ が $|x\rangle$ を $\langle u|x\rangle\,|u\rangle$ に移すのと同じく、$e_k$ への射影演算子は $f$ を $\langle e_k,f\rangle\,e_k$ に移すので、$k=0,\dots,N$ の和は $f$ を $s_N$ に移します。組が完全なら、どの $f$ でも、$s_N$ は $N\to\infty$ で $f$ に近づく（離れ具合が $0$ に近づく）ので、この和は、関数ごとに作用させた結果で見ると、$f$ を $f$ に移す恒等演算子に近づきます。

ここで示したのは実数値の連続関数についての等式です。複素数値の関数では内積の第1引数に共役が入るので、係数を扱う箇所を改めて確かめます。

<a id="p16-15"></a>

## 15. 複素 L² での直交展開と量子測定

<a id="p16-15a"></a>

### 15-a. 近似を連続関数から移す

Part XV の実数値の組 $e_0,e_1,\ldots$ を複素数値関数と見ます。実数値なら共役で変わらず、§9-b で積分も一致するので、(XVI-8) でも正規直交です。以下、$N$ は候補数とは独立な打ち切り次数です。

$f\in L^2(D;\mathbb C)$ と $\varepsilon>0$ を選びます。(XVI-16a) から連続な $h=u+iv$ で $\|f-h\|_2<\varepsilon/2$ となるものを取ります。$u,v$ は実数値の連続関数です。(XV-20) で各々の有限展開の誤差が零に近づくことを示したので、同じ $N$ までで両方の誤差を $\varepsilon/4$ 未満にできます。二つの有限展開を $a,b$ と書くと $w=a+ib$ は $e_0,\ldots,e_N$ の複素線形結合です。三角不等式と $|i|=1$ から

$$
\|f-w\|_2\le\|f-h\|_2+\|u-a\|_2+\|v-b\|_2
<\frac\varepsilon2+\frac\varepsilon4+\frac\varepsilon4=\varepsilon.\tag{XVI-18}
$$

ここで使ったのは (XV-20) の連続関数での近似と (XVI-16a) の稠密性です。空間が完備というだけでは、選んだ組が全方向を近似できるとはいえません。

<a id="p16-15b"></a>

### 15-b. 複素共役と残差

$c_k=\langle e_k,f\rangle$、$s_N=\sum_{k=0}^N c_ke_k$ と置きます。$0\le j\le N$ なら第2引数の線形性と正規直交性から

$$
\langle e_j,f-s_N\rangle
=c_j-\sum_{k=0}^N c_k\langle e_j,e_k\rangle
=c_j-c_j=0.
$$

$w$ を同じ範囲の任意の線形結合とすると、$s_N-w$ もそうです。従って $\langle s_N-w,f-s_N\rangle=0$ で、引数を入れ替えた内積も零です。$f-w=(f-s_N)+(s_N-w)$ に対し内積を展開すれば交差項が消えて

$$
\|f-w\|_2^2=\|f-s_N\|_2^2+\|s_N-w\|_2^2.\tag{XVI-19}
$$

(XVI-18) の $w$ は $M\ge N$ でも $e_0,\ldots,e_M$ の線形結合です。従って (XVI-19) を $M$ で使えば $\|f-s_M\|_2\le\|f-w\|_2<\varepsilon$ です。これで部分和の**ノルム収束**が分かりました。

一方、(XVI-8) の第1引数で係数に共役が付くので、

$$
\|s_N\|_2^2
=\sum_{j,k=0}^N c_j^\ast c_k\langle e_j,e_k\rangle
=\sum_{k=0}^N c_k^\ast c_k
=\sum_{k=0}^N|c_k|^2.
$$

(XVI-19) に $w=0$ を入れてこの式を代入し、残差が零に近づくことを使います。

$$
\|f\|_2^2-\sum_{k=0}^N|\langle e_k,f\rangle|^2=\|f-s_N\|_2^2
\ \longrightarrow\ 0,\qquad
\boxed{\sum_{k=0}^\infty|\langle e_k,f\rangle|^2=\|f\|_2^2}.\tag{XVI-20}
$$

これが複素 $L^2$ でのパーセバルの等式です。<a id="cite16-28"></a><sup>[＊28](#ref16-28)</sup>有限和の等式はどの正規直交系でも成り立つので、逆にすべての $f$ で無限和の等式が成り立てば残差が零に近づき、組は完全です。

では、空間の完備性が役立つのはどこでしょうか。今度は関数を与えずに、$\sum_k|a_k|^2<\infty$ を満たす複素数列から始めます。$S_N=\sum_{k=0}^N a_ke_k$、$M>N$ とすると、先ほどの有限和の計算で

$$
\|S_M-S_N\|_2^2=\sum_{k=N+1}^M |a_k|^2
\le\sum_{k>N}|a_k|^2\longrightarrow0 .
$$

このコーシー列が $L^2$ の元 $g$ に収束することを保証するのが §11 です。固定した $j$ と $N\ge j$ では $\langle e_j,S_N\rangle=a_j$ です。(XVI-8a) で $|\langle e_j,g\rangle-a_j|\le\|e_j\|_2\|g-S_N\|_2\to0$ なので、得られた $g$ は指定した係数を持ちます。

<a id="p16-15c"></a>

### 15-c. 数えられる結果と、位置の区間を分ける

**物理的仮定**。規格化した $f$ を状態として、完全な正規直交系の各方向への射影を結果とする測定にボルン則を適用します。$P_k f=\langle e_k,f\rangle e_k$ と置くと、結果 $k$ の確率は $\|P_k f\|_2^2=|\langle e_k,f\rangle|^2$ です。(XVI-20) が保証するのはその和が $1$ になることです。内積の恒等式から確率の解釈自体は導けません。

$\sum_{k=0}^N P_k$ を $Q_N$ と書けば、$Q_N f=s_N$ なので任意の固定した $f$ について $\|(I-Q_N)f\|_2\to0$ です。これを強収束と呼びます。しかし、各 $N$ で単位ベクトル $e_{N+1}$ を選ぶと $Q_N e_{N+1}=0$ です。単位ベクトル全体での誤差の上限（作用素ノルム）は少なくとも $1$ です。(XVI-19) で $w=0$ とすると誤差は $\|f\|_2$ 以下なので、この上限は常に $1$ です。全状態に共通する打ち切り次数で誤差を一様に小さくすることはできません。

**例**。$g(t)=1+it$ では $|g(t)|^2=1+t^2$ なので $\|g\|_2^2=2+2/3=8/3$ です。Part XV §2 の $e_0=1/\sqrt2$、$e_1=\sqrt{3/2}\,t$ を使います。定数項と1次の項をそれぞれ書き換えると、

$$
f=\sqrt{3/8}\,g
=\sqrt{3/8}\left(\sqrt2\,e_0+i\sqrt{2/3}\,e_1\right)
=\frac{\sqrt3}{2}e_0+\frac i2 e_1 .
$$

正規直交性から確率は $3/4,1/4,0,\ldots$ です。第2係数を共役なしに二乗すれば $-1/4$ になってしまいます。

同じ $f$ で、位置が可測集合 $A\subseteq D$ に入るかを測るモデルを考えます。$h\in L^2(D;\mathbb C)$ に対して $P_A h=\mathbf1_A h$ とします。$h$ の代表元を零集合上で変えても積は同じ零集合の外で変わりません。$|\mathbf1_A h|^2\le |h|^2$ なので $P_Ah$ は $L^2$ の元で、$\|P_Ah\|_2\le\|h\|_2$ です。

$\mathbf1_A^2=\mathbf1_A$ なので $P_A^2=P_A$、$\mathbf1_A^\ast=\mathbf1_A$ と (XVI-8) から $\langle P_Au,v\rangle=\langle u,P_Av\rangle$ です。さらに $\mathbf1_A+\mathbf1_{D\setminus A}=1$、$\mathbf1_A\mathbf1_{D\setminus A}=0$ なので、$P_A+P_{D\setminus A}=I$、$P_AP_{D\setminus A}=0$ です。この二択の射影測定にボルン則を適用すると、

$$
P(A)=\|P_Af\|_2^2=\int_D\mathbf1_A|f|^2\,d\lambda
=\int_A|f|^2\,d\lambda.\tag{XVI-21}
$$

最後の等号は集合上の積分の定義です。互いに素な $A_j$ なら $\sum_{j=1}^n\mathbf1_{A_j}|f|^2$ は和集合の指示関数と $|f|^2$ の積に向かい増加します。有限和の線形性と (XVI-3) から $P(\bigcup_j A_j)=\sum_jP(A_j)$ です。

直前の例の $f$ で $A=[0,1]$ とします。(XVI-21) より $P(A)=(3/8)\int_0^1(1+t^2)\,dt=(3/8)(1+1/3)=1/2$ です。

![同じ関数の基底への射影確率と、位置が左右の区間に入る確率](figures/mp32_basis_position.png)

*毎回、同じ $f$ を準備します。上段では (XVI-20) の各項を読みます。下段では (XVI-21) で $|f(t)|^2$ を積分します。左右の確率が等しいのは、この密度が偶関数で、一点の積分は零だからです。上下は別々の測定なので、上下に並んだ部分の重なりは同時確率を表しません。*

<a id="p16-15d"></a>

### 15-d. 同じ区間を二通りの装置で測る

**条件付き確率と状態更新**。まず一般の単位ベクトル $f$ と可測集合 $A,B\subseteq D$ で考えます。ここでは最初の測定と次の測定の間に時間発展がないとします。$P(A)>0$ の場合、(IX-3) と同じリューダースの状態更新を仮定します。これは確率 (XVI-21) に加える物理的仮定です。

$$
u_A=\frac{P_Af}{\sqrt{P(A)}}=\frac{\mathbf1_A f}{\sqrt{P(A)}},
\qquad
\|u_A\|_2^2=\frac{\|P_A f\|_2^2}{P(A)}=1 .\tag{XVI-21a}
$$

$\mathbf1_B\mathbf1_A=\mathbf1_{A\cap B}$ なので $P_BP_A=P_{A\cap B}=P_AP_B$ です。続けて位置が $B$ に入るかを測ると、(XVI-21) を $u_A$ に使って

$$
P(B\mid A)=\|P_Bu_A\|_2^2
=\frac{\|P_{A\cap B}f\|_2^2}{P(A)}
=\frac{P(A\cap B)}{P(A)} .\tag{XVI-21b}
$$

特に $B=A$ なら $1$ です。$P(A)=0$ なら $P_Af$ は $L^2$ の零ベクトルなので、(XVI-21a) も (XVI-21b) も使いません。

**区間の中の区別を記録する装置**。$A$ を互いに素な二つの可測集合 $A_1,A_2$ に分けます。どちらの装置も表示は「$A$ に入った」「入らなかった」の二通りです。

| 装置 | 内部で区別する結果 | 「入った」と表示した後に使う情報 |
|---|---|---|
| 1 | $A$ とその補集合 | (XVI-21a) の状態 |
| 2 | $A_1,A_2$ と $A$ の補集合 | $A_1,A_2$ のどちらかを記録し、その記録を読み出さずに捨てる |

装置2でも、個々の結果への更新にはリューダースの規則を仮定します。$P_{A_1}+P_{A_2}=P_A$ は指示関数の和から、$P(A_1)+P(A_2)=P(A)$ は (XVI-21) の加法性から従います。補集合側の射影も同じです。したがって任意の入力で表示の確率が一致し、表示に対応する POVM は同じです。

ここからは、どちらかの装置で「入った」と表示された試行だけを考えます。$q_j=P(A_j)/P(A)$ とし、$q_j>0$ のときだけ $u_j=P_{A_j}f/\sqrt{P(A_j)}$ とします。$u_1,u_2$ がともに定まる場合、積分の中で $\mathbf1_{A_1}\mathbf1_{A_2}=0$ となるので直交します。$P_A f$ を二つの射影の和に分け、零ベクトルを除いて $\sqrt{P(A)}$ で割ると

$$
u_A=\sum_{j:q_j>0}\sqrt{q_j}\,u_j,\qquad
\langle u_A,u_j\rangle=\sqrt{q_j}\quad(q_j>0).\tag{XVI-21c}
$$

もう一度位置の区間 $B$ を調べると、装置2では全確率の法則と (XVI-21b) によって

$$
\sum_{j:q_j>0}q_j P(B\mid A_j)
=\sum_{j:q_j>0}\frac{P(A_j)}{P(A)}\frac{P(B\cap A_j)}{P(A_j)}
=\frac{P(B\cap A)}{P(A)} .
$$

最後は $P(A_j)=0$ なら $P(B\cap A_j)=0$ であることと、互いに素な集合での加法性を使いました。これは装置1と同じ値です。

**干渉が見える測定を選ぶ**。今度は準備する $f$ と区間 $A$ を決め、(XVI-21a) の方向を試行前に固定します。次に測るのはこの方向への射影 $Qh=\langle u_A,h\rangle u_A$ です。装置1では $Qu_A=u_A$ です。装置2では $A_j$ ごとに確率を求めてから平均します。(XVI-21c) とボルン則から

$$
\begin{aligned}
P_1(Q\mid A)&=|\langle u_A,u_A\rangle|^2=1,\\
P_2(Q\mid A)&=\sum_{j:q_j>0}q_j|\langle u_A,u_j\rangle|^2
=q_1^2+q_2^2 .
\end{aligned}\tag{XVI-21d}
$$

両者の差は $(q_1+q_2)^2-(q_1^2+q_2^2)=2q_1q_2$ です。一方の確率が零なら差も零です。両方が正なら、装置1で残った二つの成分の干渉をこの測定で区別できます。これは (XI-9) で記録を捨てたときに現れた確率の二乗和と同じ計算です。

**数値例**。$f(t)=\sqrt{3/8}\,(1+it)$、$A=[0,1]$ に戻り、$A_1=[0,1/2)$、$A_2=[1/2,1]$ とします。1点の確率は零なので積分の値は端点を含めるかどうかによりません。(XVI-21) より

$$
P(A_1)=\frac38\left[t+\frac{t^3}{3}\right]_0^{1/2}
=\frac38\left(\frac12+\frac1{24}\right)=\frac{13}{64},\qquad
P(A_2)=\frac12-\frac{13}{64}=\frac{19}{64}.
$$

$P(A)=1/2$ で割ると $q_1=13/32$、$q_2=19/32$ です。位置が $A_2$ に入る確率はどちらの装置でも $19/32$ です。これに対し、(XVI-21d) の方向を測ると装置1の確率 $1$ に対して装置2では

$$
P_2(Q\mid A)=\left(\frac{13}{32}\right)^2+\left(\frac{19}{32}\right)^2
=\frac{169+361}{1024}=\frac{265}{512} .\tag{XVI-21e}
$$

**2量子ビットでの検算**。この例の $u_1,u_2$ をそれぞれ $|0\rangle,|1\rangle$ に対応させ、(XVI-21c) の2次元部分空間と記録だけを扱います。$a=\sqrt{q_1}$、$b=\sqrt{q_2}$ とします。$a^2+b^2=1$ なので、次の行列は列が正規直交し、逆行列は転置です。

$$
R=\begin{pmatrix}a&-b\\b&a\end{pmatrix},\qquad
R|0\rangle=a|0\rangle+b|1\rangle .
$$

装置1では系に $R^\dagger$ を掛けると $|0\rangle$ に戻ります。装置2では記録用の $|0\rangle$ を加え、系を制御とする制御 NOT で $a|00\rangle+b|11\rangle$ を作ります。ここでは左が系、右が記録です。$R^\dagger|0\rangle=a|0\rangle-b|1\rangle$、$R^\dagger|1\rangle=b|0\rangle+a|1\rangle$ なので、

$$
(R^\dagger\otimes I)(a|00\rangle+b|11\rangle)
=|0\rangle(a^2|0\rangle+b^2|1\rangle)+|1\rangle ab(-|0\rangle+|1\rangle).
$$

記録を読まず系で $0$ を得る確率は、記録の二つの方向が直交するため $a^4+b^4=q_1^2+q_2^2$ です。(XVI-21e) を別の手順で確認できました。Qiskit では系を量子ビット 0、記録を 1 に取り、$\cos(\theta/2)=a$、$\sin(\theta/2)=b$ として $R_y(\theta)$ と $R_y(-\theta)$ を使います。

<a id="p16-15e"></a>

### 15-e. 区間を一点に縮めたとき、条件付き状態は収束するか

(XVI-21) により $P(\{t_0\})=0$ です。1点は零集合なので、$P_{\{t_0\}}f$ は $L^2$ の零ベクトルです。代表元の $t_0$ での値を変更しても積分は変わりません。密度の一点での値を、その点が出る確率とは解釈できません。

それでは正の確率を持つ区間ごとに先に規格化してから、幅を零に近づけるとどうなるでしょうか。この小節では $A_n,u_n$ を新たな列に使います。$f(t)=1/\sqrt2$ とし、$n=0,1,\ldots$ に対して $A_n=[0,4^{-n}]$ とします。$P(A_n)=4^{-n}/2$ なので、規格化前の射影はノルムが零に近づきます。(XVI-21a) によって規格化した関数は $u_n=2^n\mathbf1_{A_n}$ です。二乗ノルムは $4^n4^{-n}=1$ です。

$A_n\cap A_{n+1}=A_{n+1}$ なので、内積は二つの高さの積にこの区間の長さを掛けた値です。実数値であることを使って差の二乗ノルムを展開すると、

$$
\begin{aligned}
\langle u_n,u_{n+1}\rangle
&=2^n2^{n+1}4^{-(n+1)}=\frac12,\\
\|u_n-u_{n+1}\|_2^2
&=\|u_n\|_2^2+\|u_{n+1}\|_2^2-2\langle u_n,u_{n+1}\rangle
=1+1-2\cdot\frac12=1 .
\end{aligned}\tag{XVI-21f}
$$

したがってこの列はコーシー列にならず、$L^2$ のノルムでは収束しません。指定した代表元は $t\ne0$ でやがて零になり、$t=0$ で発散します。ほとんど至る所での零への収束と、ノルムでの収束の違いです。正の確率の結果で毎回規格化できることは、確率零の一点に対する状態の存在を保証しません。

**測定の問いに戻ると**　規格化した状態について、基底を測る確率の和が $1$ になる根拠は (XVI-20) です。位置を区間で測る場合は (XVI-21) を使います。同じ区間を表示しても、内部でどこまで区別したかによって次の結果が変わることは (XVI-21d)、(XVI-21e) で確かめました。

測定についてはここで一区切りです。[§16-a〜c](#p16-16a) は直交化した多項式をルジャンドル多項式と照合する補足です。測定との関係は [§16-d](#p16-16d) の最終段落と [全体のまとめ](#summary) で振り返れます。

**出典**

<a id="ref16-28"></a>[＊28](#cite16-28)　Mathlib の [HilbertBasis.tsum_inner_mul_inner](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/Analysis/InnerProductSpace/l2Space.lean#L470-L472) で二つの引数を同じ $f$ にすると、(XVI-20) の形になります。

<a id="p16-16"></a>

## 16. ルジャンドル多項式との対応

<a id="p16-16a"></a>

### 16-a. 低い次数の多項式に直交する方向を作る

この節の $P_k$ はルジャンドル多項式を表します。§15-c の射影演算子はここでは使いません。変数を $t\in[-1,1]$、次数を $k=0,1,2,\ldots$ とし、(XV-1) の実数値の内積を使います。

$t^k$ を直交化するとき、(XV-22) で引くのは、それまでに得た $e_0,\ldots,e_{k-1}$ の線形結合です。(XV-24)、(XV-25) から、次数が $k$ 未満の多項式はどれもこの組の線形結合です。そこで、初めから次数が $k$ 未満のすべての多項式に直交する $k$ 次多項式を作り、直交化で残る方向と比べます。

実数係数の多項式 $q$ に対し、$q^{(j)}$ を $j$ 階微分、$q^{(0)}=q$ とします。$q$ の次数が $k$ 未満なら $q^{(k)}=0$ です。そこで、内積の積分で相手の多項式から $q$ へ、部分積分で微分を $k$ 回移すことを考えます。

$k\ge1$ のとき、両端で最初の $k-1$ 階までの微分と元の関数がすべて零なら、境界項は毎回消えます。両端でそれぞれ $k$ 個の因子が零になるように

$$
w(t)=(t-1)^k(t+1)^k=(t^2-1)^k
$$

と置きます。$j<k$ 回の微分で現れるどの項にも、$t-1$ と $t+1$ の両方が少なくとも一つずつ残ります。従って $w^{(j)}(1)=w^{(j)}(-1)=0$ です。

積の微分を積分すると $\int u v'\,dt=[uv]-\int u'v\,dt$ です。ここでは積分と境界項をともに $-1$ から $1$ まで取ります。$j=0,\ldots,k-1$ について

$$
\begin{aligned}
\int_{-1}^1 q^{(j)}w^{(k-j)}\,dt
&=\left[q^{(j)}w^{(k-j-1)}\right]_{-1}^1
-\int_{-1}^1 q^{(j+1)}w^{(k-j-1)}\,dt\\
&=-\int_{-1}^1 q^{(j+1)}w^{(k-j-1)}\,dt .
\end{aligned}
$$

一度移すごとに符号が変わります。$k$ 回繰り返すと

$$
\int_{-1}^1 q\,w^{(k)}\,dt
=(-1)^k\int_{-1}^1 q^{(k)}w\,dt
=\int_{-1}^1 q^{(k)}(1-t^2)^k\,dt .\tag{XVI-22}
$$

最後は $(-1)^k(t^2-1)^k=(1-t^2)^k$ です。(XVI-22) は任意の多項式 $q$ で成り立ち、$q$ の次数が $k$ 未満なら右辺は零です。$k=0$ なら $w=1$ で、微分を移す必要はありません。

次に倍率を決めます。$w^{(k)}(1)$ では、$k$ 回すべての微分を $(t-1)^k$ に掛けた項だけが残ります。ほかの項は $t-1$ を含むからです。従って $w^{(k)}(1)=k!\,2^k$ です。$k=0$ でも $0!=1$ として同じです。点 $t=1$ での値が $1$ になるようにこの数で割って定めたのが、次のルジャンドル多項式です。これがロドリゲスの公式です。

$$
P_k(t)=\frac1{2^k\,k!}\,\frac{d^k}{dt^k}\big(t^2-1\big)^k\tag{XVI-23}
$$

$w$ の最高次の項は $t^{2k}$ です。これを $k$ 回微分すると、係数は $(2k)(2k-1)\cdots(k+1)=(2k)!/k!$ になります。従って $P_k$ は $k$ 次で、最高次の係数を $a_k$ と書くと、

$$
a_k=\frac{(2k)!}{2^k(k!)^2}>0,\qquad
P_k^{(k)}=k!\,a_k .\tag{XVI-24}
$$

たとえば $k=2$ では、$(t^2-1)^2=t^4-2t^2+1$ を2回微分して $12t^2-4$ になり、$2^2\cdot2!=8$ で割ります。

$$
P_2(t)=\frac{12t^2-4}8=\frac{3t^2-1}2
$$

<a id="p16-16b"></a>

### 16-b. 端点での値とノルムによる二つの規格化

$P_k(1)=1$ としましたが、内積から決まるノルムはいくつでしょうか。(XVI-22) に $q=P_k$ を入れ、(XVI-23)、(XVI-24) を使います。

$$
\begin{aligned}
\|P_k\|_2^2
&=\frac{1}{2^k k!}\int_{-1}^1P_k\,w^{(k)}\,dt\\
&=\frac{1}{2^k k!}\int_{-1}^1P_k^{(k)}(1-t^2)^k\,dt
=\frac{a_k}{2^k}\int_{-1}^1(1-t^2)^k\,dt .
\end{aligned}\tag{XVI-25}
$$

最後の積分を $J_k$ と書きます。$J_0=2$ です。$k\ge1$ では $t(1-t^2)^k$ が両端で零になるので、微分して積分すると、

$$
\begin{aligned}
0&=[t(1-t^2)^k]_{-1}^1\\
&=\int_{-1}^1\big((1-t^2)^k-2k\,t^2(1-t^2)^{k-1}\big)\,dt\\
&=J_k-2k(J_{k-1}-J_k).
\end{aligned}
$$

最後に $t^2=1-(1-t^2)$ を使いました。移項して $J_k=2kJ_{k-1}/(2k+1)$ です。これを $J_0$ まで戻すと、

$$
J_k=2\,\frac{2\cdot4\cdots(2k)}{1\cdot3\cdots(2k+1)}
=2\,\frac{(2^k k!)^2}{(2k+1)!}.\tag{XVI-26}
$$

分子の偶数の積は $2^k k!$、分母の奇数の積は $(2k+1)!/(2^k k!)$ です。右端は $k=0$ でも $2$ になります。(XVI-25) に (XVI-24) と (XVI-26) を代入すると、

$$
\|P_k\|_2^2
=\frac{(2k)!}{2^{2k}(k!)^2}
  \frac{2\cdot 2^{2k}(k!)^2}{(2k+1)!}
=\frac{2}{2k+1}.\tag{XVI-27}
$$

ここで (XV-22) の $y$ に戻ります。$e_0$ は定数で、各段階では $t^k$ から次数が $k$ 未満の多項式を引いて規格化するので、帰納的に $e_k$ は $k$ 次、規格化前の $y$ の最高次の係数は $1$ です。$k=0$ では $y=1$ とします。

$k\ge1$ のとき、差 $P_k-a_k y$ は最高次の項が消え、零多項式か次数が $k$ 未満の多項式です。一方、(XVI-22) と (XVI-23) による $P_k$ の直交性と、(XV-2) による $y$ の直交性から、差も次数が $k$ 未満のすべての多項式に直交します。従って差は自分自身と直交し、ノルムは零です。連続関数では (XV-1) の内積の正定値性から、各点で $P_k=a_k y$ です。$k=0$ でも $P_0=y=1$ です。

$a_k>0$ なので規格化しても符号は変わりません。(XV-21) と (XVI-27) から

$$
e_k=\frac{y}{\|y\|_2}
=\frac{P_k}{\|P_k\|_2}
=\sqrt{\frac{2k+1}{2}}\,P_k\qquad(k=0,1,2,\ldots).\tag{XVI-28}
$$

(XVI-23) で $k=0,1$ は $1$ と $(2t)/2=t$ です。先ほどの $k=2$ と合わせると、

$$
P_0(t)=1,\qquad P_1(t)=t,\qquad P_2(t)=\frac{3t^2-1}2
$$

(XVI-28) を最初の3項に使うと、Part XV §2 で直交化した結果と一致します。<a id="cite16-29"></a><sup>[＊29](#ref16-29)</sup>

$$
e_0=\sqrt{\frac12}\,P_0=\frac1{\sqrt2},\qquad e_1=\sqrt{\frac32}\,P_1=\sqrt{\frac32}\,t,\qquad e_2=\sqrt{\frac52}\,P_2=\sqrt{\frac52}\cdot\frac{3t^2-1}2=\sqrt{\frac58}\,\big(3t^2-1\big)
$$

**関連資料**　[直交展開の具体例（Part IX §7）](../01_基礎・ベクトル解析/functions_linear_maps_derivatives_integrals.md#p9-7)

<a id="p16-16c"></a>

### 16-c. ルジャンドルの微分方程式を確かめる

直交性を調べるために作った多項式 $P_k$ は、どんな微分方程式を満たすでしょうか。(XVI-23) の分子を作る $w(t)=(t^2-1)^k$ から出発し、最後に球面上の角度を使った形に書き換えます。

$k\ge1$ では $w'=2kt(t^2-1)^{k-1}$ です。両辺に $t^2-1$ を掛けると、端点を含めて

$$
(t^2-1)w'=2ktw .\tag{XVI-29}
$$

$k=0$ でも両辺が零です。この等式を $k+1$ 回微分します。積の微分では、左の因子を微分する回を選び、残りの回に右の因子を微分します。$t^2-1$ に微分が掛かる回数は、零なら $1$ 通り、1回なら $k+1$ 通り、2回なら $k(k+1)/2$ 通りです。3回以上では零です。2回の微分で係数 $2$ が出るので、左辺は

$$
(t^2-1)w^{(k+2)}+2(k+1)t\,w^{(k+1)}+k(k+1)w^{(k)} .
$$

右辺の $2kt$ に微分が掛かるのは高々1回なので、右辺は

$$
2kt\,w^{(k+1)}+2k(k+1)w^{(k)} .
$$

右辺を左辺に移すと、$t\,w^{(k+1)}$ の係数は $2(k+1)-2k=2$、$w^{(k)}$ の係数は $k(k+1)-2k(k+1)=-k(k+1)$ です。両辺に $-1/(2^k k!)$ を掛け、(XVI-23) で書き換えると、ルジャンドルの微分方程式になります。

$$
(1-t^2)\,P_k''(t)-2t\,P_k'(t)+k(k+1)\,P_k(t)=0\tag{XVI-30}
$$

**角度を変数にすると**　水素原子の波動関数を球座標で扱うとき、磁気量子数が零の場合に現れる角度の方程式との対応を見ます。ここでは微分方程式の変数だけを替えます。

$0<\theta<\pi$ で $t=\cos\theta$、$\Theta(\theta)=P_k(\cos\theta)$ とおきます。$dt/d\theta=-\sin\theta$ なので、連鎖律から $\sin\theta\,\Theta'(\theta)=-(1-t^2)P_k'(t)$ です。もう一度 $\theta$ で微分すると、右辺に $-\sin\theta$ が掛かって負号が消えます。

$$
\begin{aligned}
\frac1{\sin\theta}\frac{d}{d\theta}\bigl(\sin\theta\,\Theta'(\theta)\bigr)
&=\frac{d}{dt}\bigl((1-t^2)P_k'(t)\bigr)\\
&=(1-t^2)P_k''(t)-2tP_k'(t).
\end{aligned}
$$

ここに (XVI-30) を使うと、角度の方程式が得られます。

$$
\frac1{\sin\theta}\frac{d}{d\theta}\bigl(\sin\theta\,\Theta'(\theta)\bigr)
+k(k+1)\Theta(\theta)=0 .\tag{XVI-30a}
$$

$\sin\theta$ で割ったため、この導出は両極を除く範囲で行いました。解 $\Theta$ 自体は多項式と余弦の合成なので、両極にも連続に延びます。

**関連資料**　[水素原子の変数分離と多項式解（Part I §3・Part II §5）](../05_量子力学/hydrogen_atom_legendre_laguerre.md)

**規約の照合**。端点での値は SymPy の規約と、二乗ノルムと最高次の係数は SciPy の規約と一致します。<a id="cite16-30"></a><sup>[＊30](#ref16-30)</sup>

Mathlib の shiftedLegendre は、変数を $t=1-2x$ とすると比較できます。<a id="cite16-31"></a><sup>[＊31](#ref16-31)</sup>$t^2-1=-4x(1-x)$ であり、連鎖律から $t$ による微分1回が $x$ による微分の $-1/2$ 倍です。(XVI-23) に入れると、$(-4)^k(-1/2)^k=2^k$ なので

$$
P_k(1-2x)=\frac{1}{k!}\frac{d^k}{dx^k}\big(x^k(1-x)^k\big).
$$

これは整数係数多項式についてのMathlib の定理を実数上で読んだ式です。$k=1$ では $1-2x$ で、変数の向きも確認できます。

<!-- 出典（ルジャンドル多項式）：P_0=1, P_1=t, P_2=(3t^2-1)/2、直交性 ∫_{-1}^1 P_j P_k dt = 2/(2k+1)・δ_jk（したがって √((2k+1)/2) P_k が正規直交）、1, t, t^2, ... を直交化すると √((2k+1)/2) P_k になること：Wikipedia "Legendre polynomials"。k≤3 の一致は Claude が SymPy で確かめた（2026-11-23。関数のノートの出典コメントと同じ）。 -->

<a id="p16-16d"></a>

### 16-d. 直交展開と測定確率のまとめ

$C([-1,1];\mathbb R)$ で、$t$ のべき $\chi_0,\chi_1,\chi_2,\dots$ に順にグラム・シュミットの直交化を行うと、どの回でも $y\neq0$ になり、正規直交な組 $e_0,e_1,e_2,\dots$ は限りなく伸びます。$\mathbb C^n$ では、組は $n$ 本で止まりました（$n$ 本で $\mathbb C^n$ を張ると、どの $|x\rangle$ も組の線形結合になり、$|y\rangle=0$ になるからです）。

伸びた組は、ワイエルシュトラスの近似定理を使って示したとおり完全で、どの $f\in C([-1,1];\mathbb R)$ についても、パーセバルの等式が成り立ちます。連続関数の列の近づく先は、不連続な関数になることがあり、それも含めて扱うには $L^2$ を使います。直交化で得た $e_k$ については、(XVI-22) の直交性と (XVI-27) の二乗ノルムから、すべての次数で (XVI-28) を示しました。

連続関数から $L^2$ に移る際には、(XVI-13) で部分列の誤差を評価し、コーシー条件で元の列全体の収束を導きました。連続関数で近似できることは (XVI-16a) で別に示しました。測定確率の和に直接使ったのは、(XVI-19) の直交性と、選んだ組の完全性から得た (XVI-20) です。

**出典**

<a id="ref16-29"></a>[＊29](#cite16-29)　原注　英語版 Wikipedia「[Legendre polynomials](https://en.wikipedia.org/wiki/Legendre_polynomials)」。低次の式と直交性を参照。一般の次数での規格化は (XVI-27) から導きました。

<a id="ref16-30"></a>[＊30](#cite16-30)　[SymPy 1.14.0 の legendre](https://github.com/sympy/sympy/blob/sympy-1.14.0/sympy/functions/special/polynomials.py#L773-L783) と [SciPy 1.18.1 の legendre](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_orthogonal.py#L2679-L2683)。規約の照合に用いたもので、(XVI-28) の証明には使っていません。

<a id="ref16-31"></a>[＊31](#cite16-31)　Mathlib の [shiftedLegendre](https://github.com/leanprover-community/mathlib4/blob/8f9d9cff6bd728b17a24e163c9402775d9e6a365/Mathlib/RingTheory/Polynomial/ShiftedLegendre.lean#L40-L47) とそのロドリゲスの公式。区間の向きは $x=0$ が $t=1$ に対応するように取ります。

---

<a id="summary"></a>

# まとめ

1. Part II：$P_{x^\ast}=|x^\ast\rangle\langle x^\ast|$は、正解の基底成分だけを残す（正規直交性から）。
2. Part III：$M_{x^\ast}=P_{x^\ast}\otimes I$は、入力が正解の項だけを残し、結果レジスタはそのまま保つ（$(A\otimes B)(|u\rangle\otimes|v\rangle)=A|u\rangle\otimes B|v\rangle$から）。和には線形性で各項に作用させる。
3. Part IV では、与えられた純粋状態を計算基底で測るときの確率を、ボルン則とテンソル積の内積から求めました。この確率の計算に測定後の状態更新の仮定は使いません。
4. Part V：$|\Psi\rangle$の和の各項に作用させると、$\delta_{x^\ast,x_i}$で正解の1項だけが残り$\frac1{\sqrt N}|x^\ast\rangle|f(x^\ast)\rangle$。
5. Part VI：そのノルムの2乗が$P(x^\ast)=\frac1N$。
6. Part VII：一般の入力では$P(x^\ast)=|\alpha_{x^\ast}|^2$で、$U_f$は入力の計算基底での確率を変えない。
7. Part VIII：4候補の例で、行列$P_{11}\otimes I_2$（第7・第8対角成分だけが1）を使って$\frac14$になることを確認。
8. Part IX〜XI：確率が正の結果に条件付けた測定後の状態を決めるには、更新の仮定が要ります。測定結果を区別せずに次の測定を予測するときは、条件付き状態の密度行列を確率で平均します。
9. Part XII〜XIV：同じ POVM に複数の状態更新が対応します。表示の再現性は (XII-7) で判定できます。(XII-14) は再現する装置が存在するための条件です。縮退があると、再現性を課しても測定後の状態が異なる例があります。環境の記録を含めると、(XII-1) を満たす測定演算子をユニタリと射影測定で実現できます。
10. Part XV〜XVI では、組の完全性 (XV-7b) と、空間内のコーシー列がその空間の元に収束する完備性を区別しました。組の完全性から (XVI-20) が得られ、ボルン則を適用した測定確率の和が $1$ になります。
11. 位置の区間を測る例では、表示される確率が同じでも、区間を細分した記録の有無で次の射影確率が変わります。(XVI-21d) と (XVI-21e) でその差を調べました。幅を零に近づけると、(XVI-21f) のように規格化した状態がノルムで収束しない場合もあります。

---

<a id="appA"></a>

# 付録A：完全な射影測定、測定後の状態、POVM

<!-- part-toc:start -->

**この付録の内容**

- [A-1. 準備：テンソル積の性質](#A-1)
- [A-2. 完全性：確率の和が1になる](#A-2)
- [A-3. 測定後の状態（射影仮説）](#A-3)
- [A-4. 同じ測定をもう一度すると](#A-4)
- [A-5. 一般の測定と POVM](#A-5)
  - [A-5-1. 測定演算子](#A-5-1)
    - [A-5-1-1. ① 純粋状態の期待値とスペクトル分解](#A-5-1-1)
    - [A-5-1-2. ② 結果を記録しない場合の期待値](#A-5-1-2)
    - [A-5-1-3. ③ 期待値を再現する行列とその一意性](#A-5-1-3)
    - [A-5-1-4. パウリ行列による成分の検算](#A-5-1-4)
    - [A-5-1-5. 純粋状態と混合状態を階数で比べる](#A-5-1-5)
    - [A-5-1-6. ベル状態から取り出す二つのアンサンブル](#A-5-1-6)
    - [A-5-1-7. 測定基底を変えて干渉を調べる](#A-5-1-7)
    - [A-5-1-8. 規格化前の行列のトレースと測定確率](#A-5-1-8)
  - [A-5-2. POVM とは](#A-5-2)
    - [A-5-2-1. 効果と状態更新を分ける](#A-5-2-1)
    - [A-5-2-2. 半正定値行列の平方根による構成](#A-5-2-2)
  - [A-5-3. 誤差のある Z 測定と、環境から導く一般の測定](#A-5-3)
    - [A-5-3-1. 環境と経路を区別する設定](#A-5-3-1)
    - [A-5-3-2. E1・E2　環境の展開と結果の確率](#A-5-3-2)
    - [A-5-3-3. E3　条件付き状態と部分トレース](#A-5-3-3)
    - [A-5-3-4. E4・E5　効果の和と等長写像](#A-5-3-4)
    - [A-5-3-5. 部分空間、基底、次元](#A-5-3-5)
    - [A-5-3-6. 直交化と基底の延長](#A-5-3-6)
    - [A-5-3-7. 計算機での誤差と直交化法の比較](#A-5-3-7)
    - [A-5-3-8. 像と直交補空間、ユニタリの構成](#A-5-3-8)
    - [A-5-3-9. E6　混合入力と量子チャネル](#A-5-3-9)
    - [A-5-3-10. 射影測定後の読み出し誤差との比較](#A-5-3-10)

<!-- part-toc:end -->

付録Aでは、射影測定から一般の測定までを行列の成分に戻って調べます。式の途中で確かめたいことが出てきたら、次の表から該当する計算へ進めます。

<a id="A-guide"></a>**付録Aの読み方**

| 確かめたい計算 | 付録Aの入口 | 本編とのつながり |
|---|---|---|
| 射影の積、確率の和、再測定 | [A-1〜A-4](#A-1) | [テンソル積](#p3-2e)・[射影測定](#p9-2) |
| 固有値と期待値、混合状態の表し方 | [A-5-1](#A-5-1-1) | [記録を捨てたときの状態](#p10) |
| 同じ確率を与える異なる状態更新 | [A-5-2](#A-5-2) | [POVM](#p12) |
| 環境を測り、経路を区別しないとき | [A-5-3-1〜4](#A-5-3-1) | [環境と記録](#p13) |
| 基底を延長してユニタリ行列を作る手順 | [A-5-3-5〜8](#A-5-3-5) | [ユニタリ拡張](#p14) |
| 混合入力と読み出し誤差 | [A-5-3-9〜10](#A-5-3-9) | [測定後の状態](#p12)・[環境](#p13) |

**直交化の続きと式番号**　有限次元の基底の延長は [A-5-3-6](#A-5-3-6) で扱います。関数を多項式で近似する議論は [Part XV §4](#p15-4) と [§5](#p15-5) に移しました。既存の式を同じ番号で引けるように、付録Aの番号は A-65a から A-76 に進みます。以前の番号に対応する式は次のとおりです。

| 以前の番号 | 本書の式 | 以前の番号 | 本書の式 |
|---|---|---|---|
| A-66 | (XV-11) | A-71 | (XV-19) |
| A-67 | (XV-13) | A-72 | (XV-21) |
| A-68 | (XV-15) | A-73 | (XV-23) |
| A-69 | (XV-16) | A-74 | (XV-24) |
| A-70 | (XV-17) | A-75 | (XV-25) |

<a id="A-1"></a>

## A-1. 準備：テンソル積の性質

付録A・付録Bでは、行列のテンソル積について、次の性質を使います。ここで**証明してから**使います。前提にするのは、本編 Part III の定義（§2-c のベクトル、§2-d の行列）と、(III-1)（§2-e で証明済み）だけです。この節の性質のうち、テンソル積の積の公式（この節で最初に示す）と補題2〜5 は、A-2 節以降で使います。補題6・7 は参考です（使う場所は、この節の最後の表にまとめました）。

**記法と次元の宣言**（Part III §2-a と同じ形式）：2つのレジスタの空間、ベクトル、演算子を

$$
\mathcal H_A=\mathbb C^m,\qquad\mathcal H_B=\mathbb C^n,\qquad|u\rangle\in\mathcal H_A,\qquad|v\rangle\in\mathcal H_B,\qquad A,A'\in\mathbb C^{m\times m},\qquad B,B'\in\mathbb C^{n\times n}
$$

と宣言します。計算基底は、$\mathcal H_A$ の $|k\rangle$（$k=0,\dots,m-1$）と $\mathcal H_B$ の $|l\rangle$（$l=0,\dots,n-1$）で、どちらも正規直交です。複合系 $\mathcal H_A\otimes\mathcal H_B\cong\mathbb C^{mn}$ の基底は $|k\rangle\otimes|l\rangle$ で、列ベクトルの上から数えた番号（0から数える）は $\alpha=kn+l$ です（Part III §2-c）。本編・付録での対応は、$m=d_A$、$n=d_B$ です。

| 対象 | 属する空間・写像 | 次元・大きさ |
|---|---|---|
| $\lvert u\rangle$、$\lvert k\rangle$ | $\mathcal H_A$ | $m$ |
| $\lvert v\rangle$、$\lvert l\rangle$ | $\mathcal H_B$ | $n$ |
| $\lvert u\rangle\otimes\lvert v\rangle$、$\lvert k\rangle\otimes\lvert l\rangle$ | $\mathcal H_A\otimes\mathcal H_B$ | $mn$ |
| $A$、$A'$、$AA'$ | $\mathcal H_A\to\mathcal H_A$ | $m\times m$ |
| $B$、$B'$、$BB'$ | $\mathcal H_B\to\mathcal H_B$ | $n\times n$ |
| $A\otimes B$、$A'\otimes B'$、$AA'\otimes BB'$ | $\mathcal H_A\otimes\mathcal H_B\to\mathcal H_A\otimes\mathcal H_B$ | $mn\times mn$ |

**使う定義と事実**：成分の番号は、行も列も組で表します。

$$
\big(|u\rangle\otimes|v\rangle\big)_{(k,l)}=u_k\,v_l\qquad(\text{Part III §2-c})
$$

$$
\big(A\otimes B\big)_{(k,l),(k',l')}=A_{kk'}\,B_{ll'}\qquad(\text{Part III §2-d})
$$

$$
(XY)_{\alpha\beta}=\sum_\gamma X_{\alpha\gamma}Y_{\gamma\beta},\qquad(X\mathbf z)_\alpha=\sum_\beta X_{\alpha\beta}z_\beta\qquad(\text{行列の積、行列とベクトルの積})
$$

$$
(A\otimes B)\big(|u\rangle\otimes|v\rangle\big)=A|u\rangle\otimes B|v\rangle\qquad(\text{III-1})
$$

**事実0：行列は、基底ベクトルへの作用で決まる**。基底ベクトル $|k\rangle\otimes|l\rangle$ は、第 $(k,l)$ 成分だけが $1$ で、ほかの成分が $0$ です。これに $mn\times mn$ の行列 $X$ を掛けると、行列とベクトルの積の定義で、$\beta=(k,l)$ の項だけが残り、

$$
\Big[X\big(|k\rangle\otimes|l\rangle\big)\Big]_\alpha=\sum_\beta X_{\alpha\beta}\,\delta_{\beta,(k,l)}=X_{\alpha,(k,l)}
$$

となります。つまり**$X$ の第 $(k,l)$ 列が取り出されます**。したがって、2つの $mn\times mn$ 行列が、すべての基底ベクトル $|k\rangle\otimes|l\rangle$ に対して同じベクトルを返すなら、すべての列が一致するので、行列として等しくなります。

**事実1：スカラーは、テンソル積の外に出せる**。$c\in\mathbb C$（複素数）、$|u\rangle,|u_1\rangle,|u_2\rangle\in\mathcal H_A$、$|v\rangle,|v_1\rangle,|v_2\rangle\in\mathcal H_B$ のとき

$$
(c|u\rangle)\otimes|v\rangle=c\,\big(|u\rangle\otimes|v\rangle\big)=|u\rangle\otimes(c|v\rangle),\qquad(|u_1\rangle+|u_2\rangle)\otimes|v\rangle=|u_1\rangle\otimes|v\rangle+|u_2\rangle\otimes|v\rangle
$$

です。第2因子の和についても、次の式が成り立ちます。

$$
|u\rangle\otimes(|v_1\rangle+|v_2\rangle)=|u\rangle\otimes|v_1\rangle+|u\rangle\otimes|v_2\rangle
$$

どの式も、テンソル積の定義（成分は $u_kv_l$）から、成分ごとに確かめられます。第 $(k,l)$ 成分を、定義 $(|u\rangle\otimes|v\rangle)_{(k,l)}=u_kv_l$ に沿って書き、数の積の結合法則を使います。

$$
\big((c|u\rangle)\otimes|v\rangle\big)_{(k,l)}=(cu_k)\,v_l=c\,(u_kv_l)=\big(c\,(|u\rangle\otimes|v\rangle)\big)_{(k,l)}
$$

$$
\big(|u\rangle\otimes(c|v\rangle)\big)_{(k,l)}=u_k\,(cv_l)=c\,(u_kv_l)=\big(c\,(|u\rangle\otimes|v\rangle)\big)_{(k,l)}
$$

$$
\big((|u_1\rangle+|u_2\rangle)\otimes|v\rangle\big)_{(k,l)}=(u_{1,k}+u_{2,k})\,v_l=u_{1,k}v_l+u_{2,k}v_l
$$

$$
\big(|u\rangle\otimes(|v_1\rangle+|v_2\rangle)\big)_{(k,l)}=u_k\,(v_{1,l}+v_{2,l})=u_kv_{1,l}+u_kv_{2,l}
$$

です。2つ目の式の途中で $u_k(cv_l)=c(u_kv_l)$ としているのは、**複素数どうしの積は順序を入れ替えてよい**（$\mathbb C$ の積の可換性：$u_kc=cu_k$）からです。すべての成分が等しいので、ベクトルとして等しくなります。ここで使っているのは、「成分が数どうしの積 $u_kv_l$ で定義されている」ことだけで、行列の性質ではありません。

**補題1（テンソル積同士の積はテンソル積）**：

$$
\boxed{(A\otimes B)(A'\otimes B')=AA'\otimes BB'}\tag{A-1}
$$

**証明（基底ベクトルへの作用で）**：左辺を $|k\rangle\otimes|l\rangle$ に作用させます。行列の積は右から順に作用するので、(III-1) を2回使うと

$$
(A\otimes B)(A'\otimes B')\big(|k\rangle\otimes|l\rangle\big)=(A\otimes B)\big(A'|k\rangle\otimes B'|l\rangle\big)=AA'|k\rangle\otimes BB'|l\rangle
$$

です。右辺 $AA'\otimes BB'$ に (III-1) を使っても、同じ $AA'|k\rangle\otimes BB'|l\rangle$ です。すべての基底ベクトルで一致するので、事実0から行列として等しくなります。$\square$

**証明（成分で、(III-1) を使わない確認）**：左辺の第 $(k,l),(k',l')$ 成分は、行列の積の定義で、途中の添字 $(k'',l'')$ について足したものです。

$$
\big[(A\otimes B)(A'\otimes B')\big]_{(k,l),(k',l')}=\sum_{k''=0}^{m-1}\sum_{l''=0}^{n-1}A_{kk''}B_{ll''}\,A'_{k''k'}B'_{l''l'}
$$

複素数の積の順序を入れ替えて、$A$ と $A'$ の成分、$B$ と $B'$ の成分をまとめます。

$$
\sum_{k'',l''}A_{kk''}B_{ll''}\,A'_{k''k'}B'_{l''l'}=\sum_{k'',l''}\big(A_{kk''}A'_{k''k'}\big)\big(B_{ll''}B'_{l''l'}\big)
$$

分配法則 $\big(\sum_{k''}s_{k''}\big)\big(\sum_{l''}t_{l''}\big)=\sum_{k'',l''}s_{k''}t_{l''}$ を右から左に使うと、和が $k''$ と $l''$ に分かれ、それぞれ行列の積の成分になります。

$$
\sum_{k'',l''}\big(A_{kk''}A'_{k''k'}\big)\big(B_{ll''}B'_{l''l'}\big)=\Big(\sum_{k''}A_{kk''}A'_{k''k'}\Big)\Big(\sum_{l''}B_{ll''}B'_{l''l'}\Big)=(AA')_{kk'}\,(BB')_{ll'}
$$

右辺は、$AA'\otimes BB'$ の第 $(k,l),(k',l')$ 成分そのものです。$\square$

**補題2（和に対する線形性、単位行列）**：$(A+A')\otimes B=A\otimes B+A'\otimes B$、$A\otimes(B+B')=A\otimes B+A\otimes B'$、$I_m\otimes I_n=I_{mn}$。

**証明**：定義の成分で、和の第 $(k,l),(k',l')$ 成分を計算します。

$$
\big((A+A')\otimes B\big)_{(k,l),(k',l')}=(A+A')_{kk'}\,B_{ll'}=(A_{kk'}+A'_{kk'})\,B_{ll'}=A_{kk'}B_{ll'}+A'_{kk'}B_{ll'}=\big(A\otimes B+A'\otimes B\big)_{(k,l),(k',l')}
$$

$$
\big(A\otimes(B+B')\big)_{(k,l),(k',l')}=A_{kk'}\,(B_{ll'}+B'_{ll'})=A_{kk'}B_{ll'}+A_{kk'}B'_{ll'}=\big(A\otimes B+A\otimes B'\big)_{(k,l),(k',l')}
$$

すべての成分が等しいので、行列として等しくなります。定数倍 $(cA)\otimes B=c\,(A\otimes B)$ も、成分で確かめます。

$$
\big((cA)\otimes B\big)_{(k,l),(k',l')}=(cA_{kk'})\,B_{ll'}=c\,(A_{kk'}B_{ll'})=\big(c\,(A\otimes B)\big)_{(k,l),(k',l')}
$$

すべての成分が等しいので、行列として等しくなります。単位行列は、成分が

$$
(I_m\otimes I_n)_{(k,l),(k',l')}=\delta_{kk'}\,\delta_{ll'}=\delta_{(k,l),(k',l')}
$$

なので、$mn\times mn$ の単位行列です。$\square$

**帰結**：

- $A'=I_m$、$B=I_n$ とすると、$(A\otimes I_n)(I_m\otimes B')=AI_m\otimes I_nB'=A\otimes B'$ になります（Part III §2-f-7 の式）。
- 両方がテンソル積なら、積もテンソル積です。例：(A-1) で $A=X$、$A'=I_2$、$B=I_2$、$B'=Z$ とすると、$(X\otimes I_2)(I_2\otimes Z)=XI_2\otimes I_2Z=X\otimes Z$ です。ブロック行列で確かめます。$X\otimes I_2$ は $X$ の各成分に $I_2$ を掛けて並べたもの、$I_2\otimes Z$ は $I_2$ の各成分に $Z$ を掛けて並べたもの（$Z$ が2個、対角に並ぶ）です。

  $$
  X\otimes I_2=\begin{pmatrix}0\cdot I_2&1\cdot I_2\\1\cdot I_2&0\cdot I_2\end{pmatrix},\qquad I_2\otimes Z=\begin{pmatrix}Z&0\\0&Z\end{pmatrix}
  $$

  ブロック行列の積は、成分の行列の積と同じ形で、ブロックどうしを掛けて足します。

  $$
  (X\otimes I_2)(I_2\otimes Z)=\begin{pmatrix}0\cdot Z+I_2\cdot0&0\cdot0+I_2Z\\I_2Z+0\cdot0&I_2\cdot0+0\cdot Z\end{pmatrix}
  $$

  零行列との積は零行列で、$I_2Z=Z$ なので、次の行列になります。右端は、$X$ の各成分に $Z$ を掛けて並べた $X\otimes Z$ です。

  $$
  (X\otimes I_2)(I_2\otimes Z)=\begin{pmatrix}0&Z\\Z&0\end{pmatrix}=\begin{pmatrix}0\cdot Z&1\cdot Z\\1\cdot Z&0\cdot Z\end{pmatrix}=X\otimes Z
  $$

  (A-1) の結果と一致します。
- 因子がテンソル積でなくても、積がテンソル積になることがあります。例：$\mathrm{CNOT}\cdot\mathrm{CNOT}=I_4=I_2\otimes I_2$（導出は下の例）。
- したがって、「行列の積で書かれているから分けられない」のではなく、**結果の行列が $B_1\otimes B_2$ の形に書けるか**で判断します（Part III §2-g-1）。

**例：$\mathrm{CNOT}\cdot\mathrm{CNOT}$ を、飛ばさずに計算する**。2量子ビット（$\mathbb C^4$）で、第1量子ビットが制御、第2量子ビットが標的の CNOT は、$\mathrm{CNOT}\,|a\rangle|b\rangle=|a\rangle|b\oplus a\rangle$（$\oplus$ は mod 2 の足し算）です。

*(1) 行列を求める*：基底ベクトルの行き先は

$$
|00\rangle\mapsto|00\rangle,\qquad|01\rangle\mapsto|01\rangle,\qquad|10\rangle\mapsto|11\rangle,\qquad|11\rangle\mapsto|10\rangle
$$

です。事実0（基底ベクトルに作用させると、行列の列が出る）から、第1〜4列がこれらの行き先で、

$$
\mathrm{CNOT}=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}=\begin{pmatrix}I_2&0\\0&X\end{pmatrix},\qquad X=\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$

です。右の形は、$4\times4$ を $2\times2$ のブロックに区切ったもので、左上が $I_2$、右下が $X$、右上と左下が $2\times2$ の零行列です（Part III §2-g-2 と同じ）。

*(2) テンソル積の和で書く*：$P_0=\begin{pmatrix}1&0\\0&0\end{pmatrix}$、$P_1=\begin{pmatrix}0&0\\0&1\end{pmatrix}$ とすると、$P_0\otimes I_2$ は「$P_0$ の各成分に $I_2$ を掛けて並べたブロック行列」（Part III §2-d）なので

$$
P_0\otimes I_2=\begin{pmatrix}1\cdot I_2&0\cdot I_2\\0\cdot I_2&0\cdot I_2\end{pmatrix}=\begin{pmatrix}I_2&0\\0&0\end{pmatrix},\qquad P_1\otimes X=\begin{pmatrix}0\cdot X&0\cdot X\\0\cdot X&1\cdot X\end{pmatrix}=\begin{pmatrix}0&0\\0&X\end{pmatrix}
$$

です。足すと (1) のブロック行列になるので

$$
\mathrm{CNOT}=P_0\otimes I_2+P_1\otimes X
$$

です。右辺は、$P_0\otimes I_2$ と $P_1\otimes X$ という**2つのテンソル積の和**です。CNOT が1つのテンソル積 $B_1\otimes B_2$ の形に書けないことは、Part III §2-g-2 で示しました。

*(3) 2乗を展開する*：補題2（和に対する線形性）で展開し、各項に (A-1) を使うと

$$
\mathrm{CNOT}^2=(P_0\otimes I_2)(P_0\otimes I_2)+(P_0\otimes I_2)(P_1\otimes X)+(P_1\otimes X)(P_0\otimes I_2)+(P_1\otimes X)(P_1\otimes X)
$$

$$
=P_0P_0\otimes I_2I_2+P_0P_1\otimes I_2X+P_1P_0\otimes XI_2+P_1P_1\otimes XX
$$

です。$P_0,P_1$ は対角行列なので、同じ位置の対角成分を掛けます。各位置で一方は $1$、他方は $0$ です。

$$
P_0P_0=P_0,\qquad P_1P_1=P_1,\qquad P_0P_1=\begin{pmatrix}1&0\\0&0\end{pmatrix}\begin{pmatrix}0&0\\0&1\end{pmatrix}=\begin{pmatrix}0&0\\0&0\end{pmatrix},\qquad P_1P_0=0
$$

$$
X^2=\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}=\begin{pmatrix}0\cdot0+1\cdot1&0\cdot1+1\cdot0\\1\cdot0+0\cdot1&1\cdot1+0\cdot0\end{pmatrix}=I_2
$$

です。零行列とのテンソル積は零行列なので（成分が $0\cdot B_{ll'}=0$）、2番目と3番目の項は $0$ になります。

$$
\mathrm{CNOT}^2=P_0\otimes I_2+P_1\otimes I_2
$$

補題2 の和に対する線形性で、第1因子をまとめます。

$$
\mathrm{CNOT}^2=(P_0+P_1)\otimes I_2
$$

$P_0+P_1=\begin{pmatrix}1&0\\0&1\end{pmatrix}=I_2$ と、補題2 の $I_2\otimes I_2=I_4$ を使います。

$$
\mathrm{CNOT}^2=I_2\otimes I_2=I_4
$$

*(4) ブロック行列での確認*：(1) のブロック表示どうしの積は、成分の行列の積と同じ形で、ブロックどうしを掛けて足します。

$$
\begin{pmatrix}I_2&0\\0&X\end{pmatrix}\begin{pmatrix}I_2&0\\0&X\end{pmatrix}=\begin{pmatrix}I_2I_2+0\cdot0&I_2\cdot0+0\cdot X\\0\cdot I_2+X\cdot0&0\cdot0+XX\end{pmatrix}
$$

零行列との積は零行列で、$I_2I_2=I_2$ です。

$$
\begin{pmatrix}I_2I_2+0\cdot0&I_2\cdot0+0\cdot X\\0\cdot I_2+X\cdot0&0\cdot0+XX\end{pmatrix}=\begin{pmatrix}I_2&0\\0&X^2\end{pmatrix}
$$

右下の $X^2$ は、行列の積で $I_2$ です。

$$
X^2=\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}=I_2
$$

$X^2=I_2$ を入れます。

$$
\begin{pmatrix}I_2&0\\0&X^2\end{pmatrix}=\begin{pmatrix}I_2&0\\0&I_2\end{pmatrix}=I_4
$$

で、(3) と一致します。右下のブロックが $X^2$ で、$X^2=I_2$ だから単位行列になる点が肝心です。$X^2\ne I_2$ の行列なら、右下は $X^2$ のまま残り、単位行列にはなりません。

*まとめ*：CNOT は $B_1\otimes B_2$ の形に書けません（Part III §2-g-2）が、CNOT どうしの積は $I_2\otimes I_2$ というテンソル積の形になります。「行列の積で書かれているか」ではなく、「結果が積の形か」で判断する、ということの例です。

**補題3（転置・共役転置）**：

$$
(A\otimes B)^T=A^T\otimes B^T,\qquad(A\otimes B)^\dagger=A^\dagger\otimes B^\dagger
$$

**証明**：転置の定義は「行と列の添字を入れ替える」、共役転置の定義は「さらに複素共役を取る」です：$(X^T)_{\alpha\beta}=X_{\beta\alpha}$、$(X^\dagger)_{\alpha\beta}=X_{\beta\alpha}^\ast$。まず転置の成分を、行の添字 $(k,l)$、列の添字 $(k',l')$ で計算します。

$$
\big[(A\otimes B)^T\big]_{(k,l),(k',l')}=(A\otimes B)_{(k',l'),(k,l)}=A_{k'k}\,B_{l'l}=(A^T)_{kk'}\,(B^T)_{ll'}
$$

最初の等号が転置の定義、2番目がテンソル積の定義（行が $(k',l')$、列が $(k,l)$ なので $A_{k'k}B_{l'l}$）、3番目が $A^T,B^T$ の定義です。右辺は $A^T\otimes B^T$ の第 $(k,l),(k',l')$ 成分なので、$(A\otimes B)^T=A^T\otimes B^T$ です。

共役転置は、同じ計算の途中で複素共役を取ります。複素数の積の複素共役は、複素共役の積（$(ab)^\ast=a^\ast b^\ast$）なので

$$
\big[(A\otimes B)^\dagger\big]_{(k,l),(k',l')}=\big((A\otimes B)_{(k',l'),(k,l)}\big)^\ast=\big(A_{k'k}\,B_{l'l}\big)^\ast=A_{k'k}^\ast\;B_{l'l}^\ast=(A^\dagger)_{kk'}\,(B^\dagger)_{ll'}
$$

で、$A^\dagger\otimes B^\dagger$ の成分です。$\square$

**補題4（ユニタリ性）**：$U_1\in\mathbb C^{m\times m}$、$U_2\in\mathbb C^{n\times n}$ がユニタリなら、$U_1\otimes U_2$ もユニタリです。

**証明**：補題3 と (A-1)、補題2 を順に使うと

$$
(U_1\otimes U_2)^\dagger(U_1\otimes U_2)=(U_1^\dagger\otimes U_2^\dagger)(U_1\otimes U_2)=U_1^\dagger U_1\otimes U_2^\dagger U_2=I_m\otimes I_n=I_{mn}
$$

です。1番目の等号は補題3、2番目は (A-1)（$A=U_1^\dagger$、$A'=U_1$、$B=U_2^\dagger$、$B'=U_2$）、3番目は $U_1,U_2$ がユニタリ（$U_1^\dagger U_1=I_m$、$U_2^\dagger U_2=I_n$）であること、最後は補題2 です。ユニタリ行列の定義は $W^\dagger W=I$ ですが、正方行列では $W^\dagger W=I$ なら $WW^\dagger=I$ も成り立ちます（$W^\dagger$ が $W$ の逆行列になる）。同じ計算を順序を変えて行っても

$$
(U_1\otimes U_2)(U_1\otimes U_2)^\dagger=(U_1\otimes U_2)(U_1^\dagger\otimes U_2^\dagger)=U_1U_1^\dagger\otimes U_2U_2^\dagger=I_m\otimes I_n=I_{mn}
$$

です。$\square$ 別々のレジスタに作用するゲートを並べたものはユニタリ、ということです。

**補題5（トレース）**：

$$
\operatorname{tr}(A\otimes B)=\operatorname{tr}A\cdot\operatorname{tr}B
$$

**証明**：トレースは対角成分の和で、対角成分は $(k,l)=(k',l')$ のときなので

$$
\operatorname{tr}(A\otimes B)=\sum_{k,l}(A\otimes B)_{(k,l),(k,l)}=\sum_{k,l}A_{kk}B_{ll}=\Big(\sum_kA_{kk}\Big)\Big(\sum_lB_{ll}\Big)
$$

です。最後の等号は、二重和を先に $l$ で、次に $k$ で足すと

$$
\sum_k\sum_lA_{kk}B_{ll}=\sum_kA_{kk}\Big(\sum_lB_{ll}\Big)=\Big(\sum_lB_{ll}\Big)\sum_kA_{kk}
$$

となることによります（$A_{kk}$ は $l$ によらない定数なので、$l$ の和の外に出せます。内側の和 $\sum_lB_{ll}$ は $k$ によらない定数なので、$k$ の和の外に出せます）。$\square$

**例**：$A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$（$\operatorname{tr}A=5$）、$B=I_2$（$\operatorname{tr}B=2$）のとき、$A\otimes I_2$ は $A$ の各成分に $I_2$ を掛けて並べた $4\times4$ 行列です。

$$
A\otimes I_2=\begin{pmatrix}1\cdot I_2&2\cdot I_2\\3\cdot I_2&4\cdot I_2\end{pmatrix}=\begin{pmatrix}1&0&2&0\\0&1&0&2\\3&0&4&0\\0&3&0&4\end{pmatrix}
$$

対角成分は $1,\ 1,\ 4,\ 4$ です。

$$
\operatorname{tr}(A\otimes I_2)=1+1+4+4=10=5\cdot2=\operatorname{tr}A\cdot\operatorname{tr}I_2
$$

**補題6（固有ベクトルのテンソル積は、テンソル積の固有ベクトル）**：$u\in\mathbb C^m$ が $A$ の固有ベクトルで固有値が $\lambda$、$v\in\mathbb C^n$ が $B$ の固有ベクトルで固有値が $\mu$ とします。つまり

$$
Au=\lambda u,\quad u\neq0\qquad(\lambda\in\mathbb C),\qquad\qquad Bv=\mu v,\quad v\neq0\qquad(\mu\in\mathbb C)
$$

です（固有ベクトルは、零ベクトルでないベクトルです）。このとき

$$
\boxed{(A\otimes B)(u\otimes v)=\lambda\mu\,(u\otimes v),\qquad u\otimes v\neq0}
$$

が成り立ちます。つまり、**$u\otimes v$ は $A\otimes B$ の固有ベクトルで、固有値は $\lambda\mu$** です（各行列の固有値を、積 $\lambda\mu$ として外に出せる、という主張です）。

**証明の方針**：左辺を (III-1) で $Au\otimes Bv$ に直し、固有値の式を代入し、$\lambda$ と $\mu$ を事実1 でテンソル積の外に出して、右辺の形にします。最後に、$u\otimes v\neq0$（固有ベクトルの条件）を確かめます。

**証明**：

*(1) (III-1) を使う*：

$$
(A\otimes B)(u\otimes v)=Au\otimes Bv
$$

*(2) 固有値の式を代入する*：$Au=\lambda u$、$Bv=\mu v$ なので

$$
Au\otimes Bv=(\lambda u)\otimes(\mu v)
$$

*(3) 第1因子の $\lambda$ を外に出す*（事実1 の第1式で $c=\lambda$）：

$$
(\lambda u)\otimes(\mu v)=\lambda\,\big(u\otimes(\mu v)\big)
$$

*(4) 第2因子の $\mu$ を外に出す*（事実1 の第2式で $c=\mu$）：

$$
u\otimes(\mu v)=\mu\,(u\otimes v)
$$

*(5) まとめる*：(1)〜(4) をつなげると

$$
(A\otimes B)(u\otimes v)=Au\otimes Bv=(\lambda u)\otimes(\mu v)=\lambda\,\mu\,(u\otimes v)
$$

です。成分で直接確かめても、第 $(k,l)$ 成分は $(\lambda u_k)(\mu v_l)=\lambda\mu\,(u_kv_l)$ で一致します。

*(6) $u\otimes v\neq0$ を確かめる*（固有ベクトルは零ベクトルでないことが必要）：$u\neq0$ なので $u_{k_0}\neq0$ となる $k_0$ があり、$v\neq0$ なので $v_{l_0}\neq0$ となる $l_0$ があります。すると $u\otimes v$ の第 $(k_0,l_0)$ 成分は $u_{k_0}v_{l_0}$ で、零でない2つの複素数の積は零でないので、$u\otimes v\neq0$ です。$\square$

**数値例**：$A=X$、$|u\rangle=(1,-1)^T$（$X|u\rangle=-|u\rangle$、$\lambda=-1$）、$B=Z$、$|v\rangle=(0,1)^T$（$Z|v\rangle=-|v\rangle$、$\mu=-1$）とします。$|u\rangle\otimes|v\rangle=(0,1,0,-1)^T$ で、Part III §2-e の数値例と同じ行列を掛けます。

$$
X\otimes Z=\begin{pmatrix}0&0&1&0\\0&0&0&-1\\1&0&0&0\\0&-1&0&0\end{pmatrix}
$$

積の各成分は、行列の各行と、ベクトル $(0,1,0,-1)^T$ の成分を順に掛けて足したものです。

$$
\begin{aligned}
\text{第1成分}&=0\cdot0+0\cdot1+1\cdot0+0\cdot(-1)=0,&\text{第2成分}&=0\cdot0+0\cdot1+0\cdot0+(-1)\cdot(-1)=1\\
\text{第3成分}&=1\cdot0+0\cdot1+0\cdot0+0\cdot(-1)=0,&\text{第4成分}&=0\cdot0+(-1)\cdot1+0\cdot0+0\cdot(-1)=-1
\end{aligned}
$$

積は、元のベクトルの $+1$ 倍です。

$$
(X\otimes Z)\,(0,1,0,-1)^T=(0,\ 1,\ 0,\ -1)^T=(+1)\cdot(0,1,0,-1)^T
$$

で、固有値は $\lambda\mu=(-1)(-1)=+1$ です（符号の積になります）。

**3個以上の場合**：$C\in\mathbb C^{s\times s}$ とその固有ベクトル $w\in\mathbb C^s$（$Cw=\varphi w$、$w\neq0$、$\varphi\in\mathbb C$）を加えると

$$
\boxed{(A\otimes B\otimes C)(u\otimes v\otimes w)=\lambda\mu\varphi\,(u\otimes v\otimes w)}
$$

が成り立ちます。

**証明**：Part III §2-f の定義（成分で書いたもの。3つ目の因子の次元は $s$、成分の添字は $r$）を使います。$u\otimes v\otimes w$ の第 $(k,l,r)$ 成分は $u_kv_lw_r$、$A\otimes B\otimes C$ の第 $(k,l,r),(k',l',r')$ 成分は $A_{kk'}B_{ll'}C_{rr'}$ です。左辺の第 $(k,l,r)$ 成分を、行列とベクトルの積の定義で計算します。

*(1) 積の定義*：すべての列の添字 $(k',l',r')$ について足して

$$
\big[(A\otimes B\otimes C)(u\otimes v\otimes w)\big]_{(k,l,r)}=\sum_{k',l',r'}A_{kk'}B_{ll'}C_{rr'}\;u_{k'}v_{l'}w_{r'}
$$

*(2) 和を因子ごとに分ける*：複素数の積の順序を入れ替えて、$A_{kk'}u_{k'}$、$B_{ll'}v_{l'}$、$C_{rr'}w_{r'}$ をまとめます。

$$
\sum_{k',l',r'}A_{kk'}B_{ll'}C_{rr'}\;u_{k'}v_{l'}w_{r'}=\sum_{k',l',r'}\big(A_{kk'}u_{k'}\big)\big(B_{ll'}v_{l'}\big)\big(C_{rr'}w_{r'}\big)
$$

分配法則を右から左に使うと、和が $k'$、$l'$、$r'$ の3つに分かれます。

$$
\sum_{k',l',r'}\big(A_{kk'}u_{k'}\big)\big(B_{ll'}v_{l'}\big)\big(C_{rr'}w_{r'}\big)=\Big(\sum_{k'}A_{kk'}u_{k'}\Big)\Big(\sum_{l'}B_{ll'}v_{l'}\Big)\Big(\sum_{r'}C_{rr'}w_{r'}\Big)
$$

それぞれの和は、行列とベクトルの積の成分です。

$$
\Big(\sum_{k'}A_{kk'}u_{k'}\Big)\Big(\sum_{l'}B_{ll'}v_{l'}\Big)\Big(\sum_{r'}C_{rr'}w_{r'}\Big)=(Au)_k\,(Bv)_l\,(Cw)_r
$$

*(3) 固有値の式を代入する*：$Au=\lambda u$ なので $(Au)_k=\lambda u_k$、$Bv=\mu v$ なので $(Bv)_l=\mu v_l$、$Cw=\varphi w$ なので $(Cw)_r=\varphi w_r$ です。複素数の積の順序を入れ替えて

$$
(Au)_k(Bv)_l(Cw)_r=(\lambda u_k)(\mu v_l)(\varphi w_r)=\lambda\mu\varphi\,(u_kv_lw_r)
$$

*(4) 右辺と比べる*：右辺 $\lambda\mu\varphi\,(u\otimes v\otimes w)$ の第 $(k,l,r)$ 成分は $\lambda\mu\varphi\,(u_kv_lw_r)$ で、(3) と一致します。すべての成分で一致するので、等式が成り立ちます。$\square$

固有値 $\lambda,\mu,\varphi$ は、どれも複素数（スカラー）で、成分の積の中から順序を気にせず外に出せるので、**何個でも**外に出せます。行列そのもの（$A,B,C$）は、順序を入れ替えられないので、同じようには外に出せません。$u\otimes v\otimes w\neq0$ は、次のようにして分かります。$u,v,w$ はどれも零でないので、$u_{k_0}\neq0$、$v_{l_0}\neq0$、$w_{r_0}\neq0$ となる成分があります。第 $(k_0,l_0,r_0)$ 成分は

$$
(u\otimes v\otimes w)_{(k_0,l_0,r_0)}=u_{k_0}v_{l_0}w_{r_0}
$$

で、零でない複素数3つの積は零でないので、$u\otimes v\otimes w$ は零ベクトルではありません。

**系（対角化できるとき、すべての固有値が出る）**：$A=S\Lambda S^{-1}$、$B=T\Theta T^{-1}$（$S\in\mathbb C^{m\times m}$、$T\in\mathbb C^{n\times n}$ は正則、$\Lambda=\mathrm{diag}(\lambda_0,\dots,\lambda_{m-1})$、$\Theta=\mathrm{diag}(\mu_0,\dots,\mu_{n-1})$）と対角化できるなら、$A\otimes B$ の固有値は、$\lambda_k\mu_l$（$k=0,\dots,m-1$、$l=0,\dots,n-1$。固有値の添字も、基底の添字と同じく $0$ から数えます）の $mn$ 個すべてです。

**証明の方針**：$A\otimes B$ が、対角行列 $\Lambda\otimes\Theta$ と相似（$P(\Lambda\otimes\Theta)P^{-1}$ の形）であることを示し、相似な行列の固有値は等しいことを使います。

**証明**：

*(1) $A\otimes B$ を書き換える*：$A=S\Lambda S^{-1}$、$B=T\Theta T^{-1}$ を代入して

$$
A\otimes B=\big(S\Lambda S^{-1}\big)\otimes\big(T\Theta T^{-1}\big)
$$

*(2) (A-1) を2回、右辺から左辺に使う*：(A-1) を $(A_1\otimes B_1)(A_2\otimes B_2)=A_1A_2\otimes B_1B_2$ と書き、まず $A_1=S$、$B_1=T$、$A_2=\Lambda$、$B_2=\Theta$ とすると

$$
(S\otimes T)(\Lambda\otimes\Theta)=S\Lambda\otimes T\Theta
$$

です。次に $A_1=S\Lambda$、$B_1=T\Theta$、$A_2=S^{-1}$、$B_2=T^{-1}$ とすると

$$
(S\Lambda\otimes T\Theta)(S^{-1}\otimes T^{-1})=S\Lambda S^{-1}\otimes T\Theta T^{-1}
$$

です。1つ目の式の両辺に、右から $S^{-1}\otimes T^{-1}$ を掛け、右辺に2つ目の式を使います。さらに、(1) の式で右辺を $A\otimes B$ に戻すと、次の式が成り立ちます。

$$
(S\otimes T)(\Lambda\otimes\Theta)(S^{-1}\otimes T^{-1})=S\Lambda S^{-1}\otimes T\Theta T^{-1}=A\otimes B
$$

*(3) $S\otimes T$ が逆行列を持つ*：(A-1) と補題2（$I_m\otimes I_n=I_{mn}$）から

$$
(S\otimes T)(S^{-1}\otimes T^{-1})=SS^{-1}\otimes TT^{-1}=I_m\otimes I_n=I_{mn}
$$

です。順序を入れ替えた積も、(A-1) と補題2から、次のようになります。

$$
(S^{-1}\otimes T^{-1})(S\otimes T)=S^{-1}S\otimes T^{-1}T=I_m\otimes I_n=I_{mn}
$$

したがって $(S\otimes T)^{-1}=S^{-1}\otimes T^{-1}$ で、(2) は $A\otimes B=P(\Lambda\otimes\Theta)P^{-1}$（$P:=S\otimes T$）の形、つまり相似です。

*(4) $\Lambda\otimes\Theta$ は対角行列*：成分は

$$
(\Lambda\otimes\Theta)_{(k,l),(k',l')}=\Lambda_{kk'}\Theta_{ll'}=\lambda_k\delta_{kk'}\cdot\mu_l\delta_{ll'}=\lambda_k\mu_l\,\delta_{(k,l),(k',l')}
$$

なので、対角行列で、第 $(k,l)$ 対角成分は $\lambda_k\mu_l$ です。$m=n=2$ なら

$$
\Lambda\otimes\Theta=\mathrm{diag}\big(\lambda_0\mu_0,\ \lambda_0\mu_1,\ \lambda_1\mu_0,\ \lambda_1\mu_1\big)
$$

です。

*(5) 相似な行列の固有値は等しい*：$A\otimes B=PDP^{-1}$（$D:=\Lambda\otimes\Theta$）なら、固有多項式 $\det\big(xI-PDP^{-1}\big)$（$x$ は複素数の変数）を、$\det(xI-D)$ に直します。単位行列の $x$ 倍 $xI$ はどの行列とも可換で、$PP^{-1}=I$ なので、$xI=P(xI)P^{-1}$ です。$P$ と $P^{-1}$ を外にくくり出します。

$$
xI-PDP^{-1}=P(xI)P^{-1}-PDP^{-1}=P(xI-D)P^{-1}
$$

両辺の行列式を取ります。行列式は積を積に移す（$\det(MN)=\det M\cdot\det N$）ので、3つの積に2回使います。

$$
\det\big(xI-PDP^{-1}\big)=\det\big(P(xI-D)P^{-1}\big)=\det P\cdot\det(xI-D)\cdot\det\big(P^{-1}\big)
$$

同じ規則で、$\det P$ と $\det(P^{-1})$ の積は $1$ です。

$$
\det P\cdot\det\big(P^{-1}\big)=\det\big(PP^{-1}\big)=\det I=1
$$

数の積は順序を入れ替えられるので、$\det P$ と $\det(P^{-1})$ を掛けて $1$ にします。

$$
\det\big(xI-PDP^{-1}\big)=\det(xI-D)
$$

で、$A\otimes B$ と $D$ の固有多項式が一致します。したがって固有値も等しく、$D$ の固有値は対角成分 $\lambda_k\mu_l$（$mn$ 個）なので、$A\otimes B$ の固有値は $\lambda_k\mu_l$ の $mn$ 個すべてです。$\square$

**補題7（行列式）**：$A\in\mathbb C^{m\times m}$、$B\in\mathbb C^{n\times n}$ のとき

$$
\boxed{\det(A\otimes B)=(\det A)^n\,(\det B)^m}
$$

が成り立ちます（$A\otimes B$ は $mn\times mn$ の行列で、$A$ の行列式は $B$ の次元 $n$ 乗、$B$ の行列式は $A$ の次元 $m$ 乗になります）。

**証明の方針**：$A\otimes B$ を、$A\otimes I_n$ と $I_m\otimes B$ の積に分けて、行列式の積の公式を使います。$I_m\otimes B$ は $B$ を並べたブロック対角行列なので、行列式がすぐ求まります。$A\otimes I_n$ は、基底の並びを入れ替える置換行列 $\Pi$ で $I_n\otimes A$（$A$ を並べたブロック対角行列）に直してから、行列式を求めます。

**証明**：

**手順0：2つの因子に分ける**。(A-1) の記号をはっきり区別して $(A_1\otimes B_1)(A_2\otimes B_2)=A_1A_2\otimes B_1B_2$ と書き、$A_1=A$、$B_1=I_n$、$A_2=I_m$、$B_2=B$ を代入します（この補題の $A,B$ は、$A_1=A$ と $B_2=B$ にだけ入ります）。

$$
(A\otimes I_n)(I_m\otimes B)=AI_m\otimes I_nB=A\otimes B
$$

つまり

$$
A\otimes B=(A\otimes I_n)(I_m\otimes B)
$$

です。行列式の積の公式 $\det(XY)=\det X\cdot\det Y$ から

$$
\det(A\otimes B)=\det(A\otimes I_n)\cdot\det(I_m\otimes B)
$$

なので、右辺の2つの因子を別々に求めます。

**手順1：$\det(I_m\otimes B)$**。成分は

$$
(I_m\otimes B)_{(k,l),(k',l')}=\delta_{kk'}\,B_{ll'}
$$

で、$k\neq k'$ なら零です。同じ $k$ の行と列だけが $B$ でつながるので、$B$ を $m$ 個対角に並べたブロック対角行列になります。

$$
I_m\otimes B=\begin{pmatrix}B&&\\&\ddots&\\&&B\end{pmatrix}\quad(B\text{ が }m\text{ 個})
$$

ブロック対角行列の行列式は、各ブロックの行列式の積なので

$$
\det(I_m\otimes B)=(\det B)^m
$$

です。この「ブロック対角行列の行列式は積」を、ブロックの個数 $m$ についての帰納法で確かめます。$m=1$ では $I_1\otimes B=B$ なので、$\det B=(\det B)^1$ です。$m-1$ 個の場合の行列を $D$ とおいて、$\det D=(\det B)^{m-1}$ を仮定します。$m$ 個の行列は、次のように2つの行列の積に分けられます。

$$
\begin{pmatrix}B&0\\0&D\end{pmatrix}=\begin{pmatrix}B&0\\0&I\end{pmatrix}\begin{pmatrix}I&0\\0&D\end{pmatrix}
$$

（右辺を実際に掛けると、$B\cdot I+0\cdot0=B$、$B\cdot0+0\cdot D=0$、$0\cdot I+I\cdot0=0$、$0\cdot0+I\cdot D=D$ で、左辺になります。）右辺の第1因子の行列式は、単位行列の部分の行について余因子展開して求めます。その行には、対角成分の $1$ のほかに零しかないので、展開の項は $1$ と、その行・列を取り除いた小さい行列の行列式の積の1つだけです。対角成分なので符号も $+1$ です。この「行と列を1つ取り除く」ことを、単位行列の部分がなくなるまで繰り返すと、$B$ だけが残り、第1因子の行列式は $\det B$ です。第2因子も同じで、$D$ だけが残り、$\det D$ です。積の公式から

$$
\det\begin{pmatrix}B&0\\0&D\end{pmatrix}=\det B\cdot\det D=\det B\cdot(\det B)^{m-1}=(\det B)^m
$$

です。

**手順2：$\det(A\otimes I_n)$**。成分は $A_{kk'}\delta_{ll'}$ です。同じ $l$ の行と列だけが $A$ でつながりますが、番号の並び $(k,l)$ では、$A$ の成分が離れて並んでいます。そこで、基底の並びを入れ替える置換行列 $\Pi$ を使って、$A\otimes I_n$ を $I_n\otimes A$（$A$ が $n$ 個並んだ形）に直します。手順2 は、次の3つの段階で進めます。

- **2-1**：置換行列 $\Pi$ を定義する。
- **2-2**：関係式 $\Pi(A\otimes I_n)\Pi^{-1}=I_n\otimes A$ を導く。
- **2-3**：この関係式を使って、$\det(A\otimes I_n)$ を求める。

**2-1. 置換行列 $\Pi$ の定義**：

$$
\Pi\big(|k\rangle\otimes|l\rangle\big)=|l\rangle\otimes|k\rangle,\qquad\Pi\in\mathbb C^{mn\times mn}
$$

（$\mathcal H_A\otimes\mathcal H_B$ の基底を、$\mathcal H_B\otimes\mathcal H_A$ の基底に移します。各列に $1$ が1つだけある行列です。）$\Pi$ が $|k\rangle\otimes|l\rangle$ を $|l\rangle\otimes|k\rangle$ に移すので、逆行列 $\Pi^{-1}$ は逆向きに、$|l\rangle\otimes|k\rangle$ を $|k\rangle\otimes|l\rangle$ に移します。

**2-2. 関係式の導出**：

$$
\Pi\,(A\otimes I_n)\,\Pi^{-1}=I_n\otimes A\tag{★}
$$

を示します。両辺はどちらも $mn\times mn$ の行列です。事実0 から、すべての基底ベクトルに作用させて同じベクトルが出れば（行列に基底ベクトルを作用させると、その行列の列が出てくるので）、行列として等しくなります。そこで、基底ベクトル $|l\rangle\otimes|k\rangle$（第1因子が $n$ 次元、第2因子が $m$ 次元。事実0 の $m$ と $n$ を入れ替えたもの）に、両辺を作用させて比べます。

*左辺*：$\Pi(A\otimes I_n)\Pi^{-1}$ は、右の行列から順に作用させます。

1. $\Pi^{-1}$：2-1 から、$|l\rangle\otimes|k\rangle$ が $|k\rangle\otimes|l\rangle$ に移ります。
2. $A\otimes I_n$：(III-1) から $(A\otimes I_n)\big(|k\rangle\otimes|l\rangle\big)=A|k\rangle\otimes I_n|l\rangle=A|k\rangle\otimes|l\rangle$ です。
3. $\Pi$：$A|k\rangle\otimes|l\rangle$ は基底ベクトルではないので、$\Pi$ の定義がそのままは使えません。$A|k\rangle=\sum_{k'}A_{k'k}|k'\rangle$ と展開し、$\Pi$ の線形性と、$\Pi$ の定義を各項に使います。

$$
\Pi\big(A|k\rangle\otimes|l\rangle\big)=\sum_{k'}A_{k'k}\,\Pi\big(|k'\rangle\otimes|l\rangle\big)=\sum_{k'}A_{k'k}\,|l\rangle\otimes|k'\rangle=|l\rangle\otimes\sum_{k'}A_{k'k}|k'\rangle=|l\rangle\otimes A|k\rangle
$$

1.〜3. を順にたどると、$|l\rangle\otimes|k\rangle$ の行き先は、次のとおり

$$
|l\rangle\otimes|k\rangle\ \xrightarrow{\ \Pi^{-1}\ }\ |k\rangle\otimes|l\rangle\ \xrightarrow{\ A\otimes I_n\ }\ A|k\rangle\otimes|l\rangle\ \xrightarrow{\ \Pi\ }\ |l\rangle\otimes A|k\rangle
$$

です。

*右辺*：(III-1) から（第1因子が $I_n$、第2因子が $A$）

$$
(I_n\otimes A)\big(|l\rangle\otimes|k\rangle\big)=I_n|l\rangle\otimes A|k\rangle=|l\rangle\otimes A|k\rangle
$$

です。

*比べる*：左辺と右辺は、すべての基底ベクトル $|l\rangle\otimes|k\rangle$ で同じ $|l\rangle\otimes A|k\rangle$ を返します。事実0 から列がすべて一致するので、(★) が成り立ちます。以降は、この関係式 (★) を使います。

**2-3. (★) を使って $\det(A\otimes I_n)$ を求める**：$I_n\otimes A$ の成分は、番号の組を $(l,k)$ として

$$
(I_n\otimes A)_{(l,k),(l',k')}=\delta_{ll'}\,A_{kk'}
$$

で、$l\neq l'$ なら $0$ です。したがって、手順1 と同じく $A$ を $n$ 個並べたブロック対角行列で

$$
\det(I_n\otimes A)=(\det A)^n
$$

です。相似変換は行列式を変えません：

$$
\det\big(\Pi X\Pi^{-1}\big)=\det\Pi\cdot\det X\cdot(\det\Pi)^{-1}=\det X
$$

なので、$X=A\otimes I_n$ として、(★) を使うと

$$
\det(A\otimes I_n)=\det\big(\Pi(A\otimes I_n)\Pi^{-1}\big)=\det(I_n\otimes A)=(\det A)^n
$$

です。

**手順3：まとめ**。手順1・2 の結果を、最初の式に代入します。

$$
\det(A\otimes B)=\det(A\otimes I_n)\cdot\det(I_m\otimes B)=(\det A)^n\,(\det B)^m
$$

$\square$

**数値例**：$A=\mathrm{diag}(1,2)$（$m=2$）、$B=\mathrm{diag}(1,2,3)$（$n=3$）とします。$A\otimes B$ は、$A$ の各成分に $B$ を掛けて並べた対角行列で、対角成分は $(1,2,3,\ 2,4,6)$ です。行列式は、対角成分の積

$$
\det(A\otimes B)=1\cdot2\cdot3\cdot2\cdot4\cdot6=288
$$

で、公式の右辺は $(\det A)^n(\det B)^m=2^3\cdot6^2=8\cdot36=288$ です。

**数値による確認**：(A-1)、補題3〜7 と $\Pi(A\otimes I_n)\Pi^{-1}=I_n\otimes A$ は、ランダムな複素行列（$2\times2$ と $3\times3$ の組み合わせ）でも数値で確かめました（付録D）。

**この準備を使う場所**：

| 性質 | 使う場所 |
|---|---|
| (A-1) | A-2（$M_xM_{x'}$）、付録B-2（$M_xM'_y$）。Part III §2-f-7 では独立に証明 |
| 補題2（線形性、単位行列） | A-2（$\sum_xM_x=I$） |
| 補題3（共役転置） | A-5-2 での (IV-5) の検算（$M_x^\dagger=M_x$） |
| 補題4（ユニタリ性） | 回路の1層（別々のレジスタへのゲート）がユニタリであること |
| 補題5（トレース） | 例：$\operatorname{tr}M_x=\operatorname{tr}P_x\cdot\operatorname{tr}I_n=n$ |
| 補題6、7 | 参考（固有値と行列式） |


<a id="A-2"></a>

## A-2. 完全性：確率の和が1になる

**記法と次元の宣言**：入力レジスタは $q$ 量子ビット、$m=2^q$ として、結果レジスタの次元を $n$（$=d_B$）とします。

$$
\mathcal H_A=\mathbb C^m,\qquad\mathcal H_B=\mathbb C^n,\qquad|x\rangle\in\mathcal H_A,\qquad P_x:=|x\rangle\langle x|\in\mathbb C^{m\times m},\qquad M_x:=P_x\otimes I_n\in\mathbb C^{mn\times mn}
$$

$|x\rangle$ は入力レジスタの計算基底（$x=0,\dots,m-1$）、$I_n$ は結果レジスタ上の恒等演算子（$n\times n$）です。次元の文字 $m,n$ は **A-1 節と同じ**（$\mathcal H_A=\mathbb C^m$、$\mathcal H_B=\mathbb C^n$）です。基底の添字は、入力の $x$ が A-1 節の $k$ に、結果の $y$ が A-1 節の $l$ にあたります（本編で値の意味を持つ文字なので、$x,y$ を使います）。本編の候補の個数 $N$ は、すべての基底が候補なら $m$ と一致します。

| 対象 | 属する空間・写像 | 次元・大きさ |
|---|---|---|
| $\lvert x\rangle$ | $\mathcal H_A$ | $m$ |
| $P_x$ | $\mathcal H_A\to\mathcal H_A$ | $m\times m$ |
| $I_n$ | $\mathcal H_B\to\mathcal H_B$ | $n\times n$ |
| $M_x=P_x\otimes I_n$ | $\mathcal H_A\otimes\mathcal H_B\to\mathcal H_A\otimes\mathcal H_B$ | $mn\times mn$ |
| $\lvert\Phi\rangle$ | $\mathcal H_A\otimes\mathcal H_B$ | $mn$ |

**(a) $M_x$ どうしは直交する**：

$$
M_xM_{x'}=\delta_{xx'}\,M_x\tag{A-2}
$$

**証明**：(A-1) $(A\otimes B)(A'\otimes B')=AA'\otimes BB'$ で $A=P_x$、$A'=P_{x'}$、$B=B'=I_n$ とすると

$$
M_xM_{x'}=(P_x\otimes I_n)(P_{x'}\otimes I_n)=P_xP_{x'}\otimes I_nI_n=P_xP_{x'}\otimes I_n
$$

です。$P_xP_{x'}$ は、正規直交性 $\langle x|x'\rangle=\delta_{xx'}$ から

$$
P_xP_{x'}=|x\rangle\langle x|x'\rangle\langle x'|=\delta_{xx'}\,|x\rangle\langle x'|=\delta_{xx'}\,|x\rangle\langle x|=\delta_{xx'}P_x
$$

です（$\delta_{xx'}\neq0$ なら $x=x'$）。したがって $M_xM_{x'}=\delta_{xx'}P_x\otimes I_n=\delta_{xx'}M_x$ です。$\square$

**(b) 足すと恒等演算子になる**：まず、正規直交基底の**完全性関係**

$$
\sum_xP_x=\sum_x|x\rangle\langle x|=I_m
$$

を示します。任意のベクトル $|\psi\rangle=\sum_{x'}\psi_{x'}|x'\rangle$ に、左辺を作用させます。正規直交性 $\langle x|x'\rangle=\delta_{xx'}$ から、$x'=x$ の項だけが残ります。

$$
\langle x|\psi\rangle=\sum_{x'}\psi_{x'}\langle x|x'\rangle=\psi_x
$$

$\langle x|\psi\rangle=\psi_x$ を入れます。

$$
\sum_x|x\rangle\langle x|\psi\rangle=\sum_x\psi_x|x\rangle
$$

右辺は $|\psi\rangle$ の展開そのものなので、$\sum_x|x\rangle\langle x|$ はすべてのベクトルを変えず、$I_m$ です。補題2（和に対する線形性、$I_m\otimes I_n=I_{mn}$）を使うと

$$
\sum_xM_x=\Big(\sum_xP_x\Big)\otimes I_n=I_m\otimes I_n=I_{mn}\tag{A-3}
$$

です。

**(c) 確率の和**：(IV-6) の式 $P(x)=\langle\Phi|M_x|\Phi\rangle$ を $x$ について足し、(A-3) $\sum_xM_x=I_{mn}$ を使います。$I_{mn}|\Phi\rangle=|\Phi\rangle$ で、状態は規格化されている（$\langle\Phi|\Phi\rangle=1$）ので

$$
\sum_xP(x)=\Big\langle\Phi\Big|\Big(\sum_xM_x\Big)\Big|\Phi\Big\rangle=\langle\Phi|I_{mn}|\Phi\rangle=\langle\Phi|\Phi\rangle=1\tag{A-4}
$$

です。本編の $P(x)=\sum_y|c_{x,y}|^2$ を $x$ で足して $\sum_{x,y}|c_{x,y}|^2=\langle\Phi|\Phi\rangle=1$ としても、同じことです（Part IV §3）。**射影演算子の完全系（直交し、足すと $I$）が、「起こりうる結果の確率を足すとちょうど $1$」を保証しています。**


<a id="A-3"></a>

## A-3. 測定後の状態（射影仮説）

(IV-4) は確率の式です。測定後の状態には (IX-3) の仮定を使います。ここではその規格化と、具体例で残る位相を確かめます。

**記法と次元の宣言**：A-2 節と同じく、$\mathcal H_A=\mathbb C^m$（入力レジスタ）、$\mathcal H_B=\mathbb C^n$（結果レジスタ）で、測定前の状態は規格化されたベクトル

$$
|\Phi\rangle\in\mathcal H_A\otimes\mathcal H_B=\mathbb C^{mn},\qquad\langle\Phi|\Phi\rangle=1
$$

です。入力が $x$ になる確率は $P(x)=\|M_x\Phi\|^2=\langle\Phi|M_x|\Phi\rangle$ で、$M_x\in\mathbb C^{mn\times mn}$ は A-2 節の射影演算子です。$M_x^2=M_x$ は、(A-2) で $x'=x$ とした式 $M_xM_x=\delta_{xx}M_x$ です。$M_x^\dagger=M_x$ は、補題3 と $P_x^\dagger=P_x$ から、(IV-5) とは別にここでも確認できます。

**仮定（射影仮説）**：入力レジスタの測定で $x$ が得られたとき、測定直後の状態は

$$
|\Phi_x\rangle:=\frac{M_x|\Phi\rangle}{\sqrt{P(x)}}\tag{A-5}
$$

になる（$P(x)>0$ のとき）。

**規格化の確認**：$P(x)=\|M_x\Phi\|^2$ なので、ノルムは $\sqrt{P(x)}$ という正の実数で割っても向きを変えず、

$$
\|\Phi_x\|^2=\Big\|\frac{M_x\Phi}{\sqrt{P(x)}}\Big\|^2=\frac{\|M_x\Phi\|^2}{P(x)}=1
$$

です。$\sqrt{P(x)}$ で割るのは、射影した状態のノルムが $\sqrt{P(x)}\le1$ に縮んでいるのを、$1$ に戻すためです。

**例（Part VIII の $|\Psi\rangle$）**：Part V の結果から $M_{11}|\Psi\rangle=\tfrac12|111\rangle$、$P(11)=\tfrac14$ なので

$$
|\Psi_{11}\rangle=\frac{\tfrac12|111\rangle}{\sqrt{1/4}}=\frac{\tfrac12|111\rangle}{\tfrac12}=|11\rangle|1\rangle
$$

です。ほかの入力も、Part VIII §6 の表（$M_x|\Psi\rangle=\tfrac12|x\rangle|f(x)\rangle$、$P(x)=\tfrac14$）から同じ計算で

$$
|\Psi_{00}\rangle=|00\rangle|0\rangle,\qquad|\Psi_{01}\rangle=|01\rangle|0\rangle,\qquad|\Psi_{10}\rangle=|10\rangle|0\rangle
$$

となり、測定後は**積状態**になります（結果レジスタは、入力に対応する $|f(x)\rangle$ に決まる）。

一般の振幅 $\alpha_x$（$\alpha_x\ne0$）の場合は、Part V・VII と同じ計算で $M_x|\Psi\rangle=\alpha_x|x\rangle|f(x)\rangle$、$P(x)=|\alpha_x|^2$ なので

$$
|\Psi_x\rangle=\frac{\alpha_x|x\rangle|f(x)\rangle}{|\alpha_x|}=\frac{\alpha_x}{|\alpha_x|}\,|x\rangle|f(x)\rangle
$$

です。$\alpha_x/|\alpha_x|$ は絶対値が $1$ の複素数（全体の位相）で、全体の位相は状態を変えません（図 A-1 の左上と右上：$|\alpha_i|^2=0.1,0.2,0.3,0.4$ の例で、$10$ を測ると確率 $0.3$ で $|10\rangle|0\rangle$ になる）。

![測定後の状態と、誤差のある測定](figures/mp04_post_measurement.png)

*図 A-1。左上：測定前の $|c|^2$（$|\alpha_i|^2=0.1,0.2,0.3,0.4$、$f$ は Part VIII と同じ）。右上：入力を測って $10$ が出たとき（確率 $0.3$）、状態は $|10\rangle|0\rangle$ になる。左下：結果レジスタを測って $0$ が出たとき（確率 $0.6$、付録B-2）、入力は $|00\rangle,|01\rangle,|10\rangle$ の重ね合わせ（$|c|^2$ は $0.1:0.2:0.3$ の比）に残る。右下：誤差 $\epsilon$ のある $Z$ 測定（A-5 節）で、結果 $0$ の確率が $0<\epsilon<1$ では $1$ にも $0$ にも届かない。図を描くときに、これらの確率と状態を本文の式で確かめています。*

<a id="A-4"></a>

## A-4. 同じ測定をもう一度すると

(A-5) の状態 $|\Phi_x\rangle=M_x|\Phi\rangle/\sqrt{P(x)}$（ノルム $1$）に、同じ測定をもう一度行います。(A-2) $M_xM_{x'}=\delta_{xx'}M_x$ で $x'=x$ とすると $M_x^2=M_x$ なので、

$$
M_x|\Phi_x\rangle=\frac{M_x\,M_x|\Phi\rangle}{\sqrt{P(x)}}=\frac{M_x|\Phi\rangle}{\sqrt{P(x)}}=|\Phi_x\rangle
$$

です。2回目に $x$ が出る確率は、ノルムの2乗で

$$
\|M_x\Phi_x\|^2=\|\Phi_x\|^2=1
$$

となり、同じ $x$ が**確率 $1$** で出ます。別の $x'\ne x$ については、(A-2) $M_{x'}M_x=\delta_{x'x}M_{x'}$ で $\delta_{x'x}=0$ なので $M_{x'}M_x=0$ で、

$$
M_{x'}|\Phi_x\rangle=\frac{M_{x'}M_x|\Phi\rangle}{\sqrt{P(x)}}=0,\qquad\|M_{x'}\Phi_x\|^2=0
$$

で、確率は $0$ です。**(A-5) の更新を仮定し、間に別の操作を挟まなければ同じ結果が得られます**。(XII-5) が示すように、射影で確率を与えることだけでは再現性は保証されません。また、(XII-7) の再現性を課しても、(XII-10) では測定後の状態が異なります。ここで (A-5) から得た測定後の状態 $|\Phi_x\rangle$ は、入力レジスタが $x$ に確定した状態になっています。

<a id="A-5"></a>

## A-5. 一般の測定と POVM

左から問いを選び、中央の節で計算を確かめたら、右の式に戻れます。

| 本編の問い | 計算を詳しく調べる箇所 | 本編に戻る式 |
|---|---|---|
| 測定記録を捨てたとき、なぜ行列で状態を表せるか | [期待値](#A-5-1-2) と [行列の一意性](#A-5-1-3) | [(X-1b)](#p10-1)、[(X-2)](#p10-2) |
| 一つの POVM からどう測定演算子を作るか | [効果の平方根](#A-5-2-2) | [(XII-2)](#p12-1)、[(XII-2c)](#p12-1a) |
| 環境の記録を読まないとき、どの成分が消えるか | [条件付き状態と部分トレース](#A-5-3-3) | [(XIII-3)](#p13-2) |
| 直交する方向をどう補うか | [基底の延長](#A-5-3-6) と [直交補空間](#A-5-3-8) | [(XIV-3)〜(XIV-5)](#p14-2) |
| 同じ確率を与える誤差モデルをどう区別するか | [読み出し誤差との比較](#A-5-3-10) | [(XII-4)](#p12-2)、[(XII-5)](#p12-3) |

**記法と次元の宣言**：測定される系の状態空間を $\mathcal H=\mathbb C^d$ とし、$|\Phi\rangle\in\mathcal H$（$\langle\Phi|\Phi\rangle=1$）、$K_m\in\mathbb C^{d\times d}$（結果の添字 $m$ ごとに1つ）とします。入力レジスタの射影測定なら、系は全体 $\mathcal H_A\otimes\mathcal H_B$ で $d=d_Ad_B$（A-1 節の $mn$。付録A-5 では $m$ を結果の添字に使うので、次元は $d_A,d_B$ と書きます）、結果の添字 $m$ を入力の値 $x$ に読み替えて、$K_m$ を $M_x$ とします。下の例では1量子ビットで $d=2$ です。

<a id="A-5-1"></a>

### A-5-1. 測定演算子

射影測定は、測定の演算子 $M_x$ が $M_x^2=M_x=M_x^\dagger$（射影演算子）という強い条件を満たす場合です。条件をゆるめて、

$$
\sum_mK_m^\dagger K_m=I\tag{A-6}
$$

を満たす演算子の組 $\{K_m\}$ を、**測定演算子**として一般に扱えます。射影測定のボルン則と射影仮説（(A-5)）を一般の $K_m$ に広げる規則として、結果 $m$ の確率と測定後の状態を、次のように定めます。

$$
P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle,\qquad|\Phi_m\rangle=\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}\tag{A-7}
$$

（状態の式は $P(m)>0$ の結果に限ります。$P(m)=0$ の結果は起こらないので、測定後の状態は定めません。）(A-6) は、すべての結果の確率の和を $1$ にするための条件です。(A-7) の確率を $m$ で足し、行列の積の分配法則で、和を $\langle\Phi|$ と $|\Phi\rangle$ の間に入れます。

$$
\sum_mP(m)=\sum_m\langle\Phi|K_m^\dagger K_m|\Phi\rangle=\Big\langle\Phi\Big|\Big(\sum_mK_m^\dagger K_m\Big)\Big|\Phi\Big\rangle
$$

(A-6) から真ん中の和は $I$ で、状態は規格化されているので、和は $1$ です。

$$
\sum_mP(m)=\langle\Phi|\Phi\rangle=1
$$

**$K_m$ とクラウス表現の関係**：状態を行列（密度行列 $\rho$。純粋状態なら $\rho=|\Phi\rangle\langle\Phi|$）で書いたとき、(A-6) $\sum_mK_m^\dagger K_m=I$ を満たす $K_m$ で、$\rho$ を $\sum_mK_m\rho K_m^\dagger$ に写す形の変換を、量子チャネルの**クラウス表現**と呼び、$K_m$ を**クラウス演算子**と呼びます。以下では、(A-7) の測定で結果を記録しない場合の状態を行列で書くと $\sum_mK_m\rho K_m^\dagger$ になり、(A-7) の $K_m$ がクラウス演算子として現れることを導きます。トレースがなぜ確率になるかは、付録A-5-1 の後半の (T1)〜(T5) で証明します。

**$K_m\rho K_m^\dagger$ の意味（純粋状態の場合）**：$\rho=|\Phi\rangle\langle\Phi|$ とします。結果 $m$ の後の状態は、(A-7) で

$$
|\Phi_m\rangle=\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}
$$

と**定めました**。これは、射影測定の (A-5) を、一般の $K_m$ に広げた定義で、導かれる式ではありません。分母 $\sqrt{P(m)}$ で割る前の $K_m|\Phi\rangle$ を、**規格化前のケット**と呼びます。そのノルムの2乗は、(A-7) の第1式から

$$
\|K_m\Phi\|^2=P(m)
$$

で、確率がそのまま、規格化前のケットのノルムの2乗になっています。なお、結果の確率の和が $1$ になるという条件 (A-6) は、ケットの形を決めるものではありません。

この規格化前のケットは、(A-7) の第2式の分母を払った形で、規格化後の状態 $|\Phi_m\rangle$ と、次の等式で結ばれています。

$$
K_m|\Phi\rangle=\sqrt{P(m)}\,|\Phi_m\rangle
$$

右辺は、ノルムが $1$ の状態 $|\Phi_m\rangle$ に、係数 $\sqrt{P(m)}$ を掛けたものです。これが、上のノルムの2乗が $P(m)$ になることと整合しています。

**$K_m$ が射影演算子 $M_x$ の場合**：$K_m=M_x$ とすると、(A-7) は

$$
|\Phi_x\rangle=\frac{M_x|\Phi\rangle}{\sqrt{P(x)}},\qquad P(x)=\|M_x\Phi\|^2
$$

となり、(A-5) と、(IV-4) の確率に一致します。規格化前のケットは $M_x|\Phi\rangle$ で、そのノルムの2乗が $P(x)$ です。たとえば本編 Part VIII では、$M_{11}|\Psi\rangle=\frac12|111\rangle$ で、そのノルムの2乗は $\frac14=P(11)$ です。

規格化前のケットのブラ（共役転置）は、積の共役転置は順序を逆にした共役転置の積になる（$(ST)^\dagger=T^\dagger S^\dagger$。列ベクトルの場合は (IV-6) の直前で使用）ので、$S=K_m$、$T=|\Phi\rangle$ として

$$
\big(K_m|\Phi\rangle\big)^\dagger=\langle\Phi|K_m^\dagger
$$

です。

**積を作る理由**：測定の結果が分かっている場合と、**測定はしたが、どの結果が出たかは記録しない**場合を比べます。

結果が分かっていて、$K_m$ が1つなら、測定後の状態は、(A-7) の状態ベクトル $|\Phi_m\rangle$ で記述できます。結果 $m$ が出る確率は、(A-7) の第1式から、次の式で与えられます。

$$
P(m)=\langle\Phi|K_m^\dagger K_m|\Phi\rangle
$$

結果を記録しない場合は、起こりうる各結果と、それぞれが出る確率を、**合わせて**扱う必要があります（実験では、記録せずに次の操作に使うことがあります）。合わせたものを表すために、状態を行列で表します。結果を記録しない場合の観測量の期待値を、行列でまとめて表す方法を見ます。観測量 $A$ は、$\mathcal H$ 上のエルミート行列（$d\times d$）です。結果を記録しない場合の期待値は、各結果 $m$ の状態 $|\Phi_m\rangle$ での期待値を、確率 $P(m)$ で平均したものです。

以下、条件付き状態や条件付き確率を含む和では、$P(m)>0$ の結果だけを足すと約束します。

$$
\langle A\rangle=\sum_{m:P(m)>0}P(m)\,\langle\Phi_m|A|\Phi_m\rangle\tag{A-8}
$$

(A-8) の意味を確かめます。出発点は、物理量の期待値の定義です。物理量 $X$ が、値 $x_i$ を確率 $p_i$ で取るとき、$X$ の期待値は、値と確率の積の和です。

$$
\langle X\rangle=\sum_ip_i\,x_i
$$

量子力学でも、観測量 $A$ の期待値は、同じ定義で計算できます。$A$ の固有ベクトルの基底 $\{|a_j\rangle\}$ を1つ選び、この基底で測って、結果 $j$ が確率 $p_j$ で得られたとします。この結果 $j$ には、値 $a_j$ を対応させます。固有値が重なる場合は、複数の $j$ が同じ値になり、$p_j$ は、$A$ の測定値の確率ではなく、選んだ基底での結果 $j$ の確率です。値と確率の積の和は、$\sum_ja_j\,p_j$ です。

次のブロックで扱うのは、測定前の状態が状態ベクトル $|\Phi\rangle$ で書ける場合です。

---

**導出：結果を記録しない場合の状態を、行列で表す理由と、その行列**

ここでは、結果を記録しない場合の状態を表す行列が、$\sum_mK_m\rho K_m^\dagger$ になることを、期待値から導きます。

このブロックでは、次の記号を使います。

- 空間：$\mathcal H=\mathbb C^d$（$d$ は系の次元。複素数の範囲で考える）。
- 状態ベクトル：$|\Phi\rangle\in\mathcal H$（$\langle\Phi|\Phi\rangle=1$）、$|\varphi\rangle\in\mathcal H$。
- 測定演算子：$K_m\in\mathbb C^{d\times d}$（$m$ は結果の添字）。
- 測定後の状態：$P(m)>0$ の結果 $m$ について、$|\Phi_m\rangle\in\mathcal H$（$\langle\Phi_m|\Phi_m\rangle=1$。(A-7) のとおり、$P(m)=0$ の結果では定めない）。
- 観測量：$A=A^\dagger\in\mathbb C^{d\times d}$。$A=A^\dagger$ なので、固有値は実数 $a_j\in\mathbb R$。
- 密度行列：$\rho=|\Phi\rangle\langle\Phi|\in\mathbb C^{d\times d}$。

条件付き状態 $|\Phi_m\rangle$ を含む和は (A-8) と同じく $P(m)>0$ の結果に限ります。$P(m)=0$ では $|\Phi_m\rangle$ を定めません。

これまでは、結果が分かっている場合に、測定後の状態を、状態ベクトル $|\Phi_m\rangle$ で表してきました。結果を記録しない場合は、どの $|\Phi_m\rangle$ になったかが分からないので、状態の表し方を決める必要があります。

例として、$d=2$、$|\Phi\rangle=|+\rangle\in\mathbb C^2$ を、基底 $\{|0\rangle,|1\rangle\}$ で測り、結果を記録しない場合を考えます。ここで、$|\pm\rangle\in\mathbb C^2$ は、次の状態です。

$$
|\pm\rangle=\frac{1}{\sqrt2}\big(|0\rangle\pm|1\rangle\big)
$$

結果 $0$ と $1$ は、どちらも確率 $\frac12$ で出て、測定後の状態は、それぞれ $|0\rangle$、$|1\rangle$ です。この測定のあとに、$\pm$ 基底で測ります。結果 $+$ の確率を求めるために、まず内積を計算します。

$$
\langle+|0\rangle=\frac{1}{\sqrt2}\big(\langle0|+\langle1|\big)|0\rangle=\frac{1}{\sqrt2},\qquad\langle+|1\rangle=\frac{1}{\sqrt2}
$$

結果 $+$ の確率は、結果ごとの確率で重みづけて足す（全確率の法則）と、次のようになります。

$$
\frac12\,\big|\langle+|0\rangle\big|^2+\frac12\,\big|\langle+|1\rangle\big|^2=\frac12\cdot\frac12+\frac12\cdot\frac12=\frac12
$$

一方、測定前の状態 $|+\rangle$ を、そのまま $\pm$ 基底で測ると、結果 $+$ の確率は、次のように $1$ です。

$$
\big|\langle+|+\rangle\big|^2=1
$$

つまり、結果を記録しない場合の状態は、測定前の状態 $|+\rangle$ とは別のものです。そこで、結果を記録しない場合の状態を、1つの行列で表すことを考えます。

状態を表す以上、その行列から、その後に測定したときの統計が正しく求められなければなりません。特に、任意の観測量 $A$ の期待値は、各結果 $m$ の測定後の状態での期待値を、確率 $P(m)$ で重みづけた平均、つまり (A-8) と、同じ値になる必要があります。そこで、まず状態ベクトルでの期待値の計算を確かめ、結果を記録しない場合の期待値を、1つの行列と観測量 $A$ から計算できる形に書き直します。次の3つの項目で、これを進めます。

- ①：状態ベクトルでの期待値を、状態ベクトルと $A$ で書く（補足で、スペクトル分解との関係を見る。補足は ② ③ では使わない）。
- ②：結果を記録しない場合の期待値が、(A-8) になることを示す。
- ③：この期待値を、ある1つの行列と $A$ のトレースで書き、その行列を、状態を表す行列とする。

<a id="A-5-1-1"></a>

#### A-5-1-1. ① 純粋状態の期待値とスペクトル分解

この項目では、測定値の平均 $\sum_j a_j p_j$ が $\langle\varphi|A|\varphi\rangle$ になる理由を調べます。測定の基底を選べることと、その基底での確率を与える規則を分けて考えます。

**エルミート行列の固有ベクトルを1本見つける**。ここでは $d\ge1$、$A=A^\dagger\in\mathbb C^{d\times d}$ とし、列ベクトルを $v$ のように書きます。$v\ne0$ に対して $Av=\lambda v$ のとき、$v$ を固有ベクトル、$\lambda$ を固有値と呼びます。零ベクトルではどんな $\lambda$ に対しても等式が成り立つので除きます。

単位ベクトル $v$ が固有ベクトルなら、左から $v^\dagger$ を掛けると $v^\dagger Av=\lambda v^\dagger v=\lambda$ です。そこで、固有ベクトルかどうかを問わず $q(v):=v^\dagger Av$ を調べます。$q(v)^\ast=v^\dagger A^\dagger v=q(v)$ なので実数です。単位ベクトルでは各成分の絶対値が $1$ 以下なので、三角不等式から

$$
|q(v)|=\left|\sum_{i,j=1}^d v_i^\ast A_{ij}v_j\right|
\le\sum_{i,j=1}^d |v_i|\,|A_{ij}|\,|v_j|
\le\sum_{i,j=1}^d |A_{ij}|.
$$

**1. 上限を達成する単位ベクトルを選ぶ**。計算基底の最初のベクトルが単位ベクトルなので、値の集合は空でなく、上の有限和は $v$ によりません。Part XVI §2 で示した実数の上限の性質を使い、$\lambda:=\sup_{\|v\|=1}q(v)$ とします。正の整数 $n$ ごとに、$\lambda-1/n$ は上界ではないので $\lambda-1/n<q(v_n)\le\lambda$ となる単位ベクトル $v_n$ を選べます。

第1成分の実部はすべて $[-1,1]$ に入ります。区間を半分に分け、無限個の添字に対する実部が入る方を残します。両方なら左を選びます。これを繰り返すと、区間縮小法の原理からすべての閉区間に入る実数があります。$j$ 回目の区間から前より大きい添字を一つずつ選ぶと、その実数との差は幅 $2/2^j$ 以下です。したがって、この実部が収束する部分列が得られます。

この部分列から第1成分の虚部が収束する部分列を取り、残りの成分にも順に同じ操作をします。一度収束した成分は、さらに部分列を取っても同じ値に収束します。実部・虚部を合わせて $2d$ 回で、全成分が収束する部分列 $v_{n_j}$ が得られます。その極限を成分に持つ列を $u$ とします。有限個の和・積と複素共役は極限と交換でき、$1/n_j$ は $0$ に近づくので、

$$
u^\dagger u=\lim_{j\to\infty}v_{n_j}^\dagger v_{n_j}=1,\qquad
q(u)=\lim_{j\to\infty}q(v_{n_j})=\lambda .\tag{A-8a}
$$

**2. $Au$ のうち $u$ に直交する成分を調べる**。$z\ne0$ なら $q(z/\|z\|)=q(z)/\|z\|^2\le\lambda$ です。したがって $q(z)-\lambda\|z\|^2\le0$ で、$z=0$ でも成り立ちます。

$r:=Au-\lambda u$ とすると (A-8a) から $u^\dagger r=q(u)-\lambda=0$ です。エルミート性と $Au=\lambda u+r$ を使うと、$u^\dagger Ar=(Au)^\dagger r=\lambda u^\dagger r+r^\dagger r=\|r\|^2$ です。逆の順の $r^\dagger Au$ もその複素共役なので同じ値です。そこで実数 $t>0$ について $z=u+tr$ を代入します。

$$
\begin{aligned}
0&\ge q(u+tr)-\lambda\|u+tr\|^2\\
 &=q(u)+t(u^\dagger Ar+r^\dagger Au)+t^2q(r)
   -\lambda(1+t^2\|r\|^2)\\
 &=2t\|r\|^2+t^2\big(q(r)-\lambda\|r\|^2\big).
\end{aligned}\tag{A-8b}
$$

$t$ で割って $t$ を正の側から $0$ に近づけると $0\ge2\|r\|^2$ です。ノルムの2乗は非負なので $r=0$、すなわち $Au=\lambda u$ です。

**3. 残りの方向に同じ議論を使う**。$d=1$ なら $u$ だけで基底です。$d\ge2$ では (XIV-3) の手順で $u$ を先頭とする正規直交基底に延長し、列に並べたユニタリ行列を $W$ とします。$W^\dagger AW$ の第1列は $W^\dagger Au=\lambda W^\dagger u$ で、最初の成分が $\lambda$、残りは $0$ です。行列全体がエルミートなので、第1行も実数 $\lambda$ のほかは $0$ です。残る $(d-1)\times(d-1)$ 行列を $B$ とすれば

$$
W^\dagger AW=\begin{pmatrix}\lambda&0\\0&B\end{pmatrix},
\qquad B^\dagger=B .
$$

次元 $d-1$ で正規直交固有基底が取れると仮定します。$B$ のそのような基底の1本を $b$、対応する固有値を $\mu$ とし、先頭に $0$ を加えた列を $b'=\begin{pmatrix}0\\b\end{pmatrix}$ とします。上のブロック行列に $b'$ を掛けると、$Bb=\mu b$ より $W^\dagger AWb'=\mu b'$ です。左から $W$ を掛けて $WW^\dagger=I$ を使うと、

$$
A(Wb')=\mu(Wb').
$$

$W$ は内積を保つので、こうして得た $d-1$ 本は正規直交し、先頭成分だけが $1$ の計算基底ベクトルを $W$ で移した $u$ にも直交します。

これで次元についての帰納法が完了しました。これが有限次元の**スペクトル定理**です。ケットの記法に戻し、各段階で得た実数の固有値を $a_j$、対応する正規直交基底を $|a_j\rangle$（$j=1,\dots,d$）と書きます。同じ固有値が複数回現れるときも、添字 $j$ で別々の基底ベクトルを区別します。

$$
A|a_j\rangle=a_j\,|a_j\rangle,\qquad
\langle a_k|a_j\rangle=\delta_{kj},\quad a_j\in\mathbb R.\tag{A-8c}
$$

$A$ を作用させた結果は同じ1次元部分空間に入ります。$a_j<0$ なら符号が反転し、$a_j=0$ なら零ベクトルになります。たとえば、$A=\begin{pmatrix}2&0\\0&3\end{pmatrix}$、$|a_1\rangle=\begin{pmatrix}1\\0\end{pmatrix}$ なら、$A|a_1\rangle=\begin{pmatrix}2\\0\end{pmatrix}=2\,|a_1\rangle$ で、固有値は $a_1=2$ です。

$|\varphi\rangle\in\mathbb C^d$（$\langle\varphi|\varphi\rangle=1$）を、この基底で展開し、係数を $c_j\in\mathbb C$ とします。

$$
|\varphi\rangle=\sum_jc_j\,|a_j\rangle
$$

係数 $c_j$ を求めます。両辺に、左から $\langle a_k|$ を掛けます。内積は、ケットについて線形（$\langle a|\sum_jc_j|b_j\rangle=\sum_jc_j\langle a|b_j\rangle$）なので、次のようになります。

$$
\langle a_k|\varphi\rangle=\sum_jc_j\,\langle a_k|a_j\rangle
$$

$\{|a_j\rangle\}$ は正規直交なので、$\langle a_k|a_j\rangle=\delta_{kj}$（クロネッカーのデルタ）です。右辺の和は、$j=k$ の項だけが残り、次のようになります。

$$
\langle a_k|\varphi\rangle=c_k
$$

$k$ は、この式で自由に選べる名前なので、$k$ を $j$ と書き換えると、$c_j=\langle a_j|\varphi\rangle$ です。

**固有基底での測定確率と期待値**。この基底の各 $j$ を区別できる射影測定を考えます。ここで物理的な仮定として、選んだ正規直交基底にボルン則を適用します。結果 $j$ の確率 $p_j$ は、係数 $c_j$ の絶対値の2乗です。

$$
p_j=\big|c_j\big|^2=\big|\langle a_j|\varphi\rangle\big|^2
$$

次に、$\langle\varphi|A|\varphi\rangle$ を計算します。展開の式の共役転置は、和を項ごとに、係数を複素共役にしたもの（$c^\ast$ は複素共役）で、ブラは次のようになります。

$$
\langle\varphi|=\sum_kc_k^\ast\,\langle a_k|
$$

これと展開の式を代入します。

$$
\langle\varphi|A|\varphi\rangle=\sum_k\sum_jc_k^\ast c_j\,\langle a_k|A|a_j\rangle
$$

(A-8c) で $A|a_j\rangle$ を置き換え、ケットについての線形性と正規直交性を順に使います。

$$
\langle a_k|A|a_j\rangle=a_j\,\langle a_k|a_j\rangle=a_j\,\delta_{kj}
$$

$\delta_{kj}$ により、二重和は $k=j$ の項だけが残ります。

$$
\sum_k\sum_jc_k^\ast c_j\,a_j\,\delta_{kj}=\sum_ja_j\,c_j^\ast c_j
$$

$c_j^\ast c_j=|c_j|^2=p_j$ を使うと、

$$
\langle\varphi|A|\varphi\rangle=\sum_ja_j\,c_j^\ast c_j=\sum_ja_j\,|c_j|^2=\sum_ja_j\,p_j .\tag{A-8d}
$$

これが固有値を測定値とする場合の期待値です。(A-8d) の左辺には基底の選び方が現れません。

**同じ固有値をまとめて読むとき**。同じ測定値 $a$ を与える添字の集合を $J_a:=\{j:a_j=a\}$ とします。固有値 $a$ を持つベクトルを展開し、固有方程式の左から $\langle a_j|$ を掛けると、(A-8c) から $(a_j-a)\langle a_j|v\rangle=0$ です。したがって $J_a$ 以外の成分は零です。逆に $J_a$ の基底の線形結合はすべて $A|v\rangle=a|v\rangle$ を満たします。零ベクトルも含めたこの空間を固有空間と呼びます。

$|\varphi\rangle$ の展開で $J_a$ の項だけを残したベクトルを $|w_a\rangle$ とします。残りの $|\varphi\rangle-|w_a\rangle$ は固有空間全体と直交します。この条件を満たす固有空間内のベクトルが二つあれば、その差は固有空間に属し、同時にそこに直交するので、差のノルムは零です。したがって $|w_a\rangle$ は固有空間内の基底を変えても同じです。互いに排反な結果の確率を足し、正規直交性を使うと、

$$
P(a)=\sum_{j\in J_a} p_j=\sum_{j\in J_a}|c_j|^2
=\left\|\sum_{j\in J_a} c_j |a_j\rangle\right\|^2
=\|w_a\|^2 .\tag{A-8e}
$$

たとえば $A=I_2$、$|\varphi\rangle=|0\rangle$ では、計算基底なら個別の確率は $(1,0)$、$\pm$ 基底なら $(1/2,1/2)$ です。どちらも測定値 $1$ の確率は $1$ です。(A-8e) は確率の比較です。個別の結果を装置に残すかどうかによる状態の違いは (XII-7)〜(XII-11) で扱いました。

数値例で確かめます。$A=\begin{pmatrix}2&0\\0&3\end{pmatrix}$、$|\varphi\rangle=\frac{1}{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}$、基底 $|a_1\rangle=\begin{pmatrix}1\\0\end{pmatrix}$、$|a_2\rangle=\begin{pmatrix}0\\1\end{pmatrix}$ なら、$p_1=p_2=\frac12$ で、次のようになります。

$$
\sum_ja_j\,p_j=2\cdot\frac12+3\cdot\frac12=\frac52,\qquad\langle\varphi|A|\varphi\rangle=\frac12\begin{pmatrix}1&1\end{pmatrix}\begin{pmatrix}2\\3\end{pmatrix}=\frac52
$$

**固有値の計算を行列式で確かめる**。固有基底を選べば、(A-8c) とボルン則から期待値 (A-8d) が求まります。具体的な行列が与えられたときに、基底を実際に求める方法も確かめます。ここからは $\lambda$ を未知数として使います。

零でない $|v\rangle$ を探す条件は、固有ベクトルの定義から

$$
A|v\rangle=\lambda\,|v\rangle
$$

ここで、$A|v\rangle$ は行列とベクトルの積（成分ごとの計算）、$\lambda|v\rangle$ は数 $\lambda$ をベクトルに掛けるスカラー倍で、どちらもテンソル積（クロネッカー積）$\otimes$ ではありません。内積は、$\langle a|b\rangle$ の形で、別に使います。

$A\in\mathbb C^{d\times d}$ の成分を $A_{ik}$、$|v\rangle\in\mathbb C^d$ の成分を $v_k$ とします（$i,k=1,\dots,d$）。行列とベクトルの積の定義から、$A|v\rangle$ の第 $i$ 成分は $\sum_kA_{ik}v_k$ で、$\lambda|v\rangle$ の第 $i$ 成分は $\lambda v_i$ です。したがって、定義の式は、各 $i$ について、次のように書けます。

$$
\sum_kA_{ik}\,v_k=\lambda\,v_i\tag{A-9}
$$

右辺を、クロネッカーのデルタ $\delta_{ik}$（$i=k$ のとき $1$、$i\neq k$ のとき $0$）を使って、$\lambda v_i=\sum_k\lambda\,\delta_{ik}\,v_k$ と書き、左辺に移項すると、次のようになります。

$$
\sum_k\big(A_{ik}-\lambda\,\delta_{ik}\big)\,v_k=0\tag{A-10}
$$

$A_{ik}-\lambda\delta_{ik}$ は、行列 $A-\lambda I$ の成分（$I$ は単位行列で、成分が $\delta_{ik}$）なので、これは、次の式と同じです。

$$
\big(A-\lambda I\big)|v\rangle=0
$$

もし行列 $A-\lambda I$ に逆行列があれば、$(A-\lambda I)|v\rangle=0$ の両辺に、左から逆行列を掛けます。

$$
|v\rangle=(A-\lambda I)^{-1}(A-\lambda I)|v\rangle=(A-\lambda I)^{-1}\,0=0
$$

これは $|v\rangle\neq0$ に反します。したがって、零でない解があれば $A-\lambda I$ は逆行列を持ちません。

行列式の条件を両方向で確かめます。(A-8c) の列を並べたユニタリ行列を $W$、対角成分が $a_1,\dots,a_d$ の対角行列を $D$ とすると、列ごとに $AW=WD$ です。よって $A-\lambda I=W(D-\lambda I)W^\dagger$ です。付録A-1 の補題7でも用いた行列式の積の公式と $\det W\det W^\dagger=\det I=1$ から

$$
\det(A-\lambda I)=\det W\det(D-\lambda I)\det W^\dagger
=\prod_{j=1}^d(a_j-\lambda).\tag{A-10a}
$$

最後は対角行列の行列式です。$|v\rangle$ を基底 $|a_j\rangle$ で展開し、$(A-\lambda I)|v\rangle=0$ の左から $\langle a_j|$ を掛けると $(a_j-\lambda)\langle a_j|v\rangle=0$ です。零でない解なら少なくとも一つの係数が零でないので $\lambda=a_j$ となり、(A-10a) は零です。逆に積が零ならどれかの $a_j$ が $\lambda$ に等しく、その $|a_j\rangle$ が零でない解です。固有値の重複も、同じ因子が現れる回数として読み取れます。

(A-10) は、$i=1,\dots,d$ の $d$ 個の式です。

この $d$ 個の式を、1つのベクトルの式にまとめるため、同じ成分を、行ごとではなく、列ごとにまとめ直します。行列 $A-\lambda I\in\mathbb C^{d\times d}$ の第 $k$ 列を、$b_k\in\mathbb C^d$ と書きます。

$$
b_k=\begin{pmatrix}(A-\lambda I)_{1k}\\\vdots\\(A-\lambda I)_{dk}\end{pmatrix}\qquad(k=1,\dots,d)
$$

$b_k$ を $v_k$ 倍して足し合わせたベクトルの、第 $i$ 成分は、$b_k$ の第 $i$ 成分が $(A-\lambda I)_{ik}$ なので、次のようになります。

$$
\Big(\sum_kv_k\,b_k\Big)_i=\sum_kv_k\,(A-\lambda I)_{ik}
$$

これは、(A-10) の左辺と同じです。したがって、(A-10) の $d$ 個の式は、次の1つのベクトルの式にまとまります（行列にベクトルを掛けることは、行列の列ベクトルを、ベクトルの成分を係数にして足し合わせることです）。

$$
\sum_kv_k\,b_k=0\tag{A-11}
$$

係数 $v_1,\dots,v_d\in\mathbb C$ の少なくとも1つが $0$ でなく、$\sum_kv_kb_k=0$ となるとき、$b_1,\dots,b_d$ は**一次従属**です。同じことを、「どれか1つの $b_k$ が、ほかの $b_l$（$l\neq k$）の線形結合で書ける」とも言います。

ここで、$S\setminus\{0\}$ は、集合 $S$ から零ベクトル $0$ を除いた集合です。$b_1,\dots,b_d\in\mathbb R^d\setminus\{0\}$ が一次従属の場合、次の状態です。

- $d=2$ なら、$b_2=c\,b_1$（$c\in\mathbb R$、向きが逆でもよい。つまり平行）。
- $d=3$ なら、$b_1,b_2,b_3$ が、原点を通る1つの平面に含まれる。

一方、$\sum_kv_kb_k=0$ ならすべての $v_k=0$ となるとき、列は**一次独立**です。

$M\in\mathbb R^{d\times d}$ の場合、$\det M$ は列ベクトルが張る平行多面体の符号つき体積です。列が一次従属なら、この体積は零です。ここで必要な複素行列 $M=A-\lambda I$ については、(A-10a) で示した零でない解の存在条件と (A-11) を合わせると、$\det M=0$ と列の一次従属が同値だと分かります。

次の2つの $M\in\mathbb R^{2\times2}$（実数の例。複素行列でも、同じ関係が成り立つ）で、行列式と一次従属の関係を、計算で確かめます（一般の証明ではなく、確認です）。

**例1（行列式が $0$ のとき）**：次の行列を考えます。

$$
M=\begin{pmatrix}1&2\\2&4\end{pmatrix},\qquad\det M=1\cdot4-2\cdot2=0
$$

$b_1,b_2\in\mathbb R^2\setminus\{0\}$ で、$b_2=2b_1$（平行）なので、一次従属です。

$$
b_1=\begin{pmatrix}1\\2\end{pmatrix},\qquad b_2=\begin{pmatrix}2\\4\end{pmatrix}=2\,b_1
$$

係数を $v_1=2$、$v_2=-1$ にすると、(A-11) が成り立ちます。

$$
2\,b_1-b_2=\begin{pmatrix}2\\4\end{pmatrix}-\begin{pmatrix}2\\4\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}
$$

成分ごとの行列とベクトルの積でも、同じ結果です。零でない解 $|v\rangle=\begin{pmatrix}2\\-1\end{pmatrix}$ が存在します。

$$
M|v\rangle=\begin{pmatrix}1\cdot2+2\cdot(-1)\\2\cdot2+4\cdot(-1)\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}
$$

**例2（行列式が $0$ でないとき）**：次の行列を考えます。

$$
M=\begin{pmatrix}1&2\\3&4\end{pmatrix},\qquad\det M=1\cdot4-2\cdot3=-2
$$

列ベクトルは $b_1=\begin{pmatrix}1\\3\end{pmatrix}$、$b_2=\begin{pmatrix}2\\4\end{pmatrix}$ です。$v_1b_1+v_2b_2=0$ を、成分で書くと、次の2つの式です。

$$
v_1+2v_2=0,\qquad3v_1+4v_2=0
$$

第1式から $v_1=-2v_2$ で、第2式に代入すると、$-6v_2+4v_2=-2v_2=0$ なので、$v_2=0$、$v_1=0$ です。零の解しかないので、列ベクトルは一次独立で、零でない解は存在しません。

以上から、$\det(A-\lambda I)=0$ のとき、少なくとも1つは $0$ でない係数 $v_k$ で (A-11) を満たし、この係数を成分とするベクトル $|v\rangle$ が、$(A-\lambda I)|v\rangle=0$ の零でない解です。

**固有値と固有ベクトルの求め方**　$A|v\rangle=\lambda|v\rangle$ を満たす $|v\rangle\ne0$ があるとき、$\lambda$ を $A$ の固有値、$|v\rangle$ をその固有値に属する固有ベクトルと呼びます。零ベクトルを許すと、どの $\lambda$ でも等式が成立してしまいます。一方、$A|v\rangle=0$ となる $|v\rangle\ne0$ があれば、$0$ は固有値です。

まず $(A-\lambda I)|v\rangle=0$ に零でない解があるように $\lambda$ を選びます。(A-11) から、これは $A-\lambda I$ の列が一次従属になる条件です。したがって、次の方程式を解きます。

$$
\det\big(A-\lambda I\big)=0
$$

次に、求めた $\lambda$ を一つずつ $(A-\lambda I)|v\rangle=0$ に代入し、解の空間の基底を求めます。ここで扱うエルミート行列では、固有値が重なる場合も含めて、各空間の正規直交基底を合わせると全体の正規直交基底になります。この点は (A-8c) で示しました。

規格化した後も、絶対値が $1$ の複素数を掛ける自由が残ります。以下の例では、最初の零でない成分が正の実数になるように位相を選びます。

**関連資料**　[行列の固有値と固有ベクトル（Part II §1）](../04_群論・代数/matrix_exponential_commutator_bch_trotter.md#p2-1)

**(0) 記号の対応**

- $A\in\mathbb C^{d\times d}$：最初から与えられている行列。
- $\lambda\in\mathbb C$：固有値を求めるための、未知の数。
- $|v\rangle\in\mathbb C^d\setminus\{0\}$：固有ベクトルを求めるための、未知のベクトル。
- $a_j\in\mathbb R$：$\det(A-\lambda I)=0$ を解いて得られた、$j$ 番目の固有値（数）。
- $|a_j\rangle\in\mathbb C^d$：固有値 $a_j$ に対応する、選んだ固有ベクトル（ベクトル。ノルムが $1$ で、互いに直交するように選ぶ）。

$a_j$ は数、$|a_j\rangle$ はベクトルで、別の対象です。同じ添字 $j$ は、固有値 $a_j$ を求めたあとで、方程式 $(A-a_jI)|v\rangle=0$ を解いて、対応するベクトルを選んだ、という対応を表します。

**(1) 具体例で、手順を、はじめから確かめる**

**例1（対角行列）**：この例の間だけ、$A$ を、次の $2\times2$ 行列とします（一般の $A$ ではなく、具体例です）。

$$
A=\begin{pmatrix}2&0\\0&3\end{pmatrix}
$$

任意のベクトル $|v\rangle=\begin{pmatrix}x\\y\end{pmatrix}$ に、$A$ を作用させると、次のようになります。

$$
A|v\rangle=\begin{pmatrix}2x\\3y\end{pmatrix}
$$

一般には、これは $|v\rangle$ の定数倍ではありません。たとえば $|v\rangle=\begin{pmatrix}1\\1\end{pmatrix}$ なら、$A|v\rangle=\begin{pmatrix}2\\3\end{pmatrix}$ で、$|v\rangle$ の定数倍ではありません。そこで、$A|v\rangle=\lambda|v\rangle$、つまり $(A-\lambda I)|v\rangle=0$ を満たす、零でない $|v\rangle$ と $\lambda$ を探します。零でない解があるには、$\det(A-\lambda I)=0$ が必要です。

$$
\det(A-\lambda I)=\det\begin{pmatrix}2-\lambda&0\\0&3-\lambda\end{pmatrix}=(2-\lambda)(3-\lambda)=0
$$

解は、$\lambda=2$ と $\lambda=3$ で、これを、$a_1=2$、$a_2=3$ とします。

$a_1=2$ のとき、$(A-a_1I)|v\rangle=0$ を、成分で書くと、次のようになります。

$$
\begin{pmatrix}0&0\\0&1\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}0\\y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}
$$

$y=0$ で、$x$ は何でもよい（零でない）ので、ノルムを $1$ にすると、$|a_1\rangle=\begin{pmatrix}1\\0\end{pmatrix}$ です。$a_2=3$ のときは、次のようになります。

$$
\begin{pmatrix}-1&0\\0&0\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}-x\\0\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}
$$

$x=0$ で、$|a_2\rangle=\begin{pmatrix}0\\1\end{pmatrix}$ です。求めた $a_j$ と $|a_j\rangle$ で、$A|a_j\rangle$ の各成分を行と列の積で求め、固有値を掛けた結果と比べます。

$$
A|a_1\rangle=\begin{pmatrix}2\\0\end{pmatrix}=2\,|a_1\rangle=a_1|a_1\rangle,\qquad A|a_2\rangle=\begin{pmatrix}0\\3\end{pmatrix}=3\,|a_2\rangle=a_2|a_2\rangle
$$

求めた固有値 $a_j$ と、対応する固有ベクトル $|a_j\rangle$ が、$A|a_j\rangle=a_j|a_j\rangle$ を満たしています。

**例2（非対角成分が $0$ でない行列）**：この例の間だけ、$A$ を、次の $2\times2$ 行列とします。非対角成分が $0$ ではなく、標準基底は、固有ベクトルになりません。

$$
A=\begin{pmatrix}2&1\\1&2\end{pmatrix}
$$

任意のベクトル $|v\rangle=\begin{pmatrix}x\\y\end{pmatrix}$ に、$A$ を作用させると、次のようになります。

$$
A|v\rangle=\begin{pmatrix}2x+y\\x+2y\end{pmatrix}
$$

たとえば $|v\rangle=\begin{pmatrix}1\\0\end{pmatrix}$ なら、$A|v\rangle=\begin{pmatrix}2\\1\end{pmatrix}$ で、$|v\rangle$ の定数倍ではありません。例1と同じ手順で、$\det(A-\lambda I)=0$ を解きます。

$$
\det(A-\lambda I)=\det\begin{pmatrix}2-\lambda&1\\1&2-\lambda\end{pmatrix}=(2-\lambda)^2-1=(\lambda-1)(\lambda-3)=0
$$

解は、$\lambda=3$ と $\lambda=1$ で、これを、$a_1=3$、$a_2=1$ とします。

$a_1=3$ のとき、$(A-a_1I)|v\rangle=0$ を、成分で書くと、次のようになります。

$$
\begin{pmatrix}-1&1\\1&-1\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}-x+y\\x-y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}
$$

$y=x$ で、零でない解は、$\begin{pmatrix}x\\x\end{pmatrix}$ です。ノルムを $1$ にすると、$|a_1\rangle=\dfrac{1}{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}$ です。$a_2=1$ のときは、次のようになります。

$$
\begin{pmatrix}1&1\\1&1\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x+y\\x+y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}
$$

$y=-x$ で、$|a_2\rangle=\dfrac{1}{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix}$ です。求めた $a_j$ と $|a_j\rangle$ で、$A|a_j\rangle$ の各成分を行と列の積で求め、固有値を掛けた結果と比べます。

$$
A|a_1\rangle=\frac{1}{\sqrt2}\begin{pmatrix}3\\3\end{pmatrix}=3\,|a_1\rangle=a_1|a_1\rangle,\qquad A|a_2\rangle=\frac{1}{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix}=1\cdot|a_2\rangle=a_2|a_2\rangle
$$

さらに、$\langle a_1|a_2\rangle=\dfrac12(1\cdot1+1\cdot(-1))=0$ なので、$|a_1\rangle$ と $|a_2\rangle$ は、正規直交基底になります。非対角成分が $0$ でなくても、同じ手順で、固有値と固有ベクトルが求まり、$A|a_j\rangle=a_j|a_j\rangle$ が成り立ちます（固有ベクトルは、標準基底ではなく、斜めの方向になります）。

**測定値は $1$ か $3$ なのに、なぜ期待値は $2$ か**　この $A$ の固有ベクトルに沿って射影測定し、対応する固有値を記録するとします。入力を $|0\rangle=(1,0)^T$ とすると、どちらの固有ベクトルも第1成分が $1/\sqrt2$ です。ボルン則より、

$$
\Pr(3)=|\langle a_1|0\rangle|^2=\frac12,\qquad
\Pr(1)=|\langle a_2|0\rangle|^2=\frac12 .
$$

(A-8d) にしたがって各測定値にその確率を掛けて足し、行列から求めた値と比べます。

$$
3\cdot\frac12+1\cdot\frac12=2
=\begin{pmatrix}1&0\end{pmatrix}
\begin{pmatrix}2&1\\1&2\end{pmatrix}
\begin{pmatrix}1\\0\end{pmatrix}
=\langle0|A|0\rangle .\tag{A-11a}
$$

行列による計算では $A$ の左上の成分を取り出しています。$2$ は同じ準備で繰り返す測定の平均を予測する数です。1回の測定で $2$ が記録される確率は零です。

**(2) 同じ手順を、一般の $j$ で書く**

具体例の $a_1,|a_1\rangle$ では、$(A-a_1I)|a_1\rangle=0$ を満たす $|a_1\rangle$ を、選びました。一般の $j$ でも、$|a_j\rangle$ は、$\lambda=a_j$ のときの $(A-\lambda I)|v\rangle=0$ の解として選んだので、次が成り立ちます。

$$
(A-a_jI)|a_j\rangle=0
$$

左辺を、行列とベクトルの積の分配法則で、展開します。

$$
A|a_j\rangle-a_jI\,|a_j\rangle=0
$$

単位行列は、ベクトルを変えません（$I|a_j\rangle=|a_j\rangle$）。

$$
A|a_j\rangle-a_j\,|a_j\rangle=0
$$

$a_j|a_j\rangle$ を右辺に移項すると、次の式が成り立ちます。

$$
\boxed{A|a_j\rangle=a_j\,|a_j\rangle}\tag{A-12}
$$

**(3) 結論**

(A-12) は、固有値 $a_j$ を、$\det(A-\lambda I)=0$ の解として求め、対応するベクトル $|a_j\rangle$ を、$(A-a_jI)|v\rangle=0$ の解として選んだ結果として、成り立ちます（具体例の $A|a_1\rangle=2|a_1\rangle$、$A|a_2\rangle=3|a_2\rangle$ などは、その場合です）。

以上で、行列式の条件から求めた固有値と固有ベクトルが (A-8c) の固有方程式を満たすことを確認しました。

**① の補足：スペクトル分解（$A$ をケットとブラの積の和で書く）**

① の導出では、$A$ を固有ベクトルの基底での展開だけで扱い、ケットとブラの積は使いませんでした。ここでは、$A$ をケットとブラの積の和で書く形（スペクトル分解）と、① の関係を見ます。確率 $p_j$ は、成分 $\langle a_j|\varphi\rangle$ の絶対値の2乗です。$A|\varphi\rangle$ は、各成分を $a_j$ 倍して、足し戻したものです。どちらにも、成分 $\langle a_j|\varphi\rangle$ を取り出す操作が現れます。この操作を行列で表すと、ケットとブラの積が現れます。この補足は、② ③ では使いません。

**例1（固有ベクトルが標準基底）**：$d=2$、$A\in\mathbb R^{2\times2}$（実数の例）で、次の場合を考えます。

$$
A=\begin{pmatrix}2&0\\0&3\end{pmatrix},\qquad|a_1\rangle=\begin{pmatrix}1\\0\end{pmatrix},\quad|a_2\rangle=\begin{pmatrix}0\\1\end{pmatrix}
$$

固有値は $a_1=2$、$a_2=3$ です。$A$ を、$|\varphi\rangle=\begin{pmatrix}\alpha\\\beta\end{pmatrix}$ に作用させると、次のようになります。

$$
A|\varphi\rangle=\begin{pmatrix}2\alpha\\3\beta\end{pmatrix}=2\begin{pmatrix}\alpha\\0\end{pmatrix}+3\begin{pmatrix}0\\\beta\end{pmatrix}
$$

つまり $A$ は、第1成分 $\alpha$ を取り出して $2$ 倍し、第2成分 $\beta$ を取り出して $3$ 倍して、元の位置に戻して足す、という働きをします。この「取り出して戻す」を、行列で表します。第1成分を取り出すのは、ブラ $\langle a_1|=\begin{pmatrix}1&0\end{pmatrix}$ を左から掛けることです。

$$
\langle a_1|\varphi\rangle=\begin{pmatrix}1&0\end{pmatrix}\begin{pmatrix}\alpha\\\beta\end{pmatrix}=\alpha
$$

ただし、これはスカラーで、2次元空間のどの向きに戻すかの情報がありません。第1成分の向きは $|a_1\rangle$ なので、ケット $|a_1\rangle$ を掛けて戻します。

$$
|a_1\rangle\langle a_1|\varphi\rangle=\begin{pmatrix}1\\0\end{pmatrix}\alpha=\begin{pmatrix}\alpha\\0\end{pmatrix}
$$

列ベクトルと行ベクトルの積は、$d\times d$ 行列で、外積と呼びます。行列の積の結合法則から、$\big(|a_1\rangle\langle a_1|\big)|\varphi\rangle=|a_1\rangle\big(\langle a_1|\varphi\rangle\big)$ なので、「ブラで取り出し、ケットで戻す」という操作は、ケットとブラの積（外積）$|a_1\rangle\langle a_1|$ を左から掛けることと同じです。この積は、行列として、次のようになります。

$$
|a_1\rangle\langle a_1|=\begin{pmatrix}1\\0\end{pmatrix}\begin{pmatrix}1&0\end{pmatrix}=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad|a_2\rangle\langle a_2|=\begin{pmatrix}0\\1\end{pmatrix}\begin{pmatrix}0&1\end{pmatrix}=\begin{pmatrix}0&0\\0&1\end{pmatrix}
$$

これを使うと、$A$ が、固有値倍と、ケットとブラの積の和で書けることが、次のように確かめられます。

$$
2\,|a_1\rangle\langle a_1|+3\,|a_2\rangle\langle a_2|=2\begin{pmatrix}1&0\\0&0\end{pmatrix}+3\begin{pmatrix}0&0\\0&1\end{pmatrix}=\begin{pmatrix}2&0\\0&3\end{pmatrix}=A
$$

**例2（固有ベクトルが斜めを向く）**：$d=2$、$A\in\mathbb R^{2\times2}$（実数の例）で、次の場合を考えます。

$$
A=\begin{pmatrix}2&1\\1&2\end{pmatrix}
$$

固有ベクトルは、次の $|+\rangle,|-\rangle$ で、$A|+\rangle=3|+\rangle$、$A|-\rangle=1\cdot|-\rangle$ です。

$$
|a_1\rangle=|+\rangle=\frac{1}{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix},\qquad|a_2\rangle=|-\rangle=\frac{1}{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix}
$$

実際に、次のように確かめられます。

$$
A|+\rangle=\frac{1}{\sqrt2}\begin{pmatrix}2+1\\1+2\end{pmatrix}=3|+\rangle,\qquad A|-\rangle=\frac{1}{\sqrt2}\begin{pmatrix}2-1\\1-2\end{pmatrix}=1\cdot|-\rangle
$$

ここで、$|0\rangle=\begin{pmatrix}1\\0\end{pmatrix}$、$|1\rangle=\begin{pmatrix}0\\1\end{pmatrix}$ なので、これは、導入で定義した $|\pm\rangle$ と同じものです。正規直交であることは、次のように確かめられます。

$$
\langle+|-\rangle=\frac12\begin{pmatrix}1&1\end{pmatrix}\begin{pmatrix}1\\-1\end{pmatrix}=\frac12(1-1)=0,\qquad\langle\pm|\pm\rangle=\frac12(1+1)=1
$$

ケットとブラの積は、次のようになります。

$$
|+\rangle\langle+|=\frac12\begin{pmatrix}1\\1\end{pmatrix}\begin{pmatrix}1&1\end{pmatrix}=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad|-\rangle\langle-|=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
$$

$|\varphi\rangle=\begin{pmatrix}\alpha\\\beta\end{pmatrix}$ に左から掛けると、$|+\rangle$ の成分 $\langle+|\varphi\rangle=\frac{\alpha+\beta}{\sqrt2}$ を取り出して、$|+\rangle$ の向きに戻した結果が得られます。

$$
|+\rangle\langle+|\varphi\rangle=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}\begin{pmatrix}\alpha\\\beta\end{pmatrix}=\frac{\alpha+\beta}{2}\begin{pmatrix}1\\1\end{pmatrix}
$$

固有値倍と、ケットとブラの積の和は、$A$ に一致します。

$$
3\,|+\rangle\langle+|+1\cdot|-\rangle\langle-|=\frac32\begin{pmatrix}1&1\\1&1\end{pmatrix}+\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}=\frac12\begin{pmatrix}4&2\\2&4\end{pmatrix}=A
$$

固有ベクトルが斜めでも、正規直交基底であれば同じ仕組みで成り立ちます。これを、一般の場合に示します。

**一般の場合**：任意の $|\varphi\rangle\in\mathbb C^d$ は、① で示した展開と、係数 $c_j=\langle a_j|\varphi\rangle$ から、次のように書けます。

$$
|\varphi\rangle=\sum_j\langle a_j|\varphi\rangle\,|a_j\rangle
$$

$\langle a_j|\varphi\rangle\in\mathbb C$ は数なので、$|a_j\rangle$ の前後どちらに書いても等しい（$c\in\mathbb C$ は、任意の行列 $B$ と可換で、$[cI,B]=0$）。次のように書き換えます。

$$
|\varphi\rangle=\sum_j|a_j\rangle\,\langle a_j|\varphi\rangle
$$

各項は、成分 $\langle a_j|\varphi\rangle$ を取り出して、$|a_j\rangle$ の向きに戻したもので、例1・例2の「取り出して戻す」と同じ形です。

この両辺に、$A$ を左から作用させます。$A$ は線形（$A\sum_jc_j|u_j\rangle=\sum_jc_jA|u_j\rangle$）なので、次のようになります。

$$
A|\varphi\rangle=\sum_j\langle a_j|\varphi\rangle\,A|a_j\rangle
$$

$|a_j\rangle$ は固有ベクトルで、$A|a_j\rangle=a_j|a_j\rangle$ なので、次のようになります。

$$
A|\varphi\rangle=\sum_j\langle a_j|\varphi\rangle\,a_j\,|a_j\rangle=\sum_ja_j\,|a_j\rangle\,\langle a_j|\varphi\rangle
$$

2番目の等号は、スカラー $\langle a_j|\varphi\rangle$ と $a_j$ の順序を入れ替えたものです（スカラーは可換）。さらに、和の各項に共通する $|\varphi\rangle$ を、右から括り出します（分配法則の逆）。

$$
A|\varphi\rangle=\Big(\sum_ja_j\,|a_j\rangle\langle a_j|\Big)|\varphi\rangle
$$

これがすべての $|\varphi\rangle$ について成り立ちます。$M,N\in\mathbb C^{d\times d}$ で、すべての $|\varphi\rangle\in\mathbb C^d$ について $M|\varphi\rangle=N|\varphi\rangle$ なら、$|\varphi\rangle$ を基底ベクトルにとることで、$M$ と $N$ の各列が等しいので、$M=N$ です。したがって、行列として、次の式が成り立ちます。

$$
A=\sum_ja_j\,|a_j\rangle\langle a_j|.\tag{A-12a}
$$

固有ベクトルの成分を取り出して、固有値倍して戻す、という $A$ の働きが、ケットとブラの積の和で表されます。

この形を使うと、① の等式は、次のようにも導けます。$A$ のスペクトル分解を、$\langle\varphi|A|\varphi\rangle$ に代入し、内積の線形性で、数 $a_j$ を括り出します。

$$
\langle\varphi|A|\varphi\rangle=\langle\varphi|\Big(\sum_ja_j\,|a_j\rangle\langle a_j|\Big)|\varphi\rangle=\sum_ja_j\,\langle\varphi|a_j\rangle\langle a_j|\varphi\rangle
$$

内積には $\langle u|v\rangle^\ast=\langle v|u\rangle$（共役対称性）があるので、$\langle\varphi|a_j\rangle$ は、$\langle a_j|\varphi\rangle$ の複素共役で、積は $|\langle a_j|\varphi\rangle|^2=p_j$ です。

$$
\langle\varphi|A|\varphi\rangle=\sum_ja_j\,\big|\langle a_j|\varphi\rangle\big|^2=\sum_ja_j\,p_j
$$

① と同じ結果が得られます。

<a id="A-5-1-2"></a>

#### A-5-1-2. ② 結果を記録しない場合の期待値

この項目では、結果を記録しない場合の $A$ の期待値が、(A-8) になることを示します。結果 $m$ が確率 $P(m)$ で出て、そのときの状態が $|\Phi_m\rangle$ になります。

ここで、① の内容と、この項目で使う記号を、整理します。

**① で使ったもの（状態ベクトル $|\varphi\rangle$ の場合）**：$A=A^\dagger\in\mathbb C^{d\times d}$ の固有値 $a_j\in\mathbb R$ と、正規直交な固有ベクトル $|a_j\rangle\in\mathbb C^d$（$j=1,\dots,d$）です。基底 $\{|a_j\rangle\}$ で測ったときの結果 $j$ の確率は $p_j=|\langle a_j|\varphi\rangle|^2$ で、期待値は $\sum_ja_jp_j=\langle\varphi|A|\varphi\rangle$ でした。

**この項目で使うもの（結果を記録しない場合）**：$m$ は、測定演算子 $K_m\in\mathbb C^{d\times d}$ の結果の添字です。結果 $m$ が出る確率 $P(m)$ と、出たあとの状態 $|\Phi_m\rangle$ は、(A-7) で与えられます。

$$
P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle,\qquad|\Phi_m\rangle=\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}
$$

これは、射影測定の確率 $P(x)=\|M_x\Phi\|^2$(IV-4)と、測定後の状態 $|\Phi_x\rangle=M_x|\Phi\rangle/\sqrt{P(x)}$（(A-5)）を、射影演算子 $M_x$ から、一般の $K_m$ に広げたものです（$K_m=M_x$ のとき、一致します）。$\sum_mP(m)=1$ は、(A-6) $\sum_mK_m^\dagger K_m=I$ から出ます。

**添字 $m$ と $j$ の違い**：$m$ は、測定 $\{K_m\}$ の結果の番号です。$j$ は、① と同じで、観測量 $A$ の固有ベクトルの基底 $\{|a_j\rangle\}$ の番号です。別の測定の、別の番号なので、文字を分けています。

> **注意：$p_j$ と $P(m)$ は、別の測定の、別の確率です。混同しないでください。**
>
> | | $p_j$ | $P(m)$ |
> |---|---|---|
> | 何の測定か | 状態 $\lvert\varphi\rangle$ を、$A$ の固有ベクトルの基底 $\{\lvert a_j\rangle\}$ で測る | 測定演算子 $K_m$ による測定 |
> | 結果の番号 | $j$ | $m$ |
> | 式 | $p_j=\lvert\langle a_j\vert\varphi\rangle\rvert^2$ | $P(m)=\lVert K_m\Phi\rVert^2$ |
> | 式の形 | 内積（数）の絶対値の2乗 | ベクトル $K_m\lvert\Phi\rangle$ のノルムの2乗 |
>
> **関係**：$K_j=\lvert a_j\rangle\langle a_j\rvert$ とすると、$K_j\lvert\Phi\rangle=\lvert a_j\rangle\langle a_j\vert\Phi\rangle$ です。$\langle a_j\vert\Phi\rangle$ は数なので、ノルムの2乗の外に、絶対値の2乗として出せます。$\lVert a_j\rVert=1$ なので、次のとおりです。
>
> $$
> \lVert K_j\Phi\rVert^2=\lvert\langle a_j\vert\Phi\rangle\rvert^2\,\lVert a_j\rVert^2=\lvert\langle a_j\vert\Phi\rangle\rvert^2
> $$
>
> つまり、状態を同じ（$|\varphi\rangle=|\Phi\rangle$）にすると、$p_j$ は、$P(m)$ の、$m=j$ で $K_m=\lvert a_j\rangle\langle a_j\rvert$ の場合です。
>
> この項目では、まず $K_m$ で測り（結果 $m$、確率 $P(m)$）、結果を記録せずに、そのあと基底 $\{\lvert a_j\rangle\}$ で測る（結果 $j$）、という2回の測定を考えます。

この項目では、① の $|\varphi\rangle$ を $|\Phi_m\rangle$ に取り替えた量 $\langle\Phi_m|A|\Phi_m\rangle$ を、$P(m)$ で重みづけて平均します。これが (A-8) です。

(A-8) を、(A-8d) を使って、$a_j$ を使った形に書き直します。(A-8) の右辺の各項 $\langle\Phi_m|A|\Phi_m\rangle$ は、状態ベクトル $|\Phi_m\rangle$ での $A$ の期待値です。① の結果を、$|\varphi\rangle=|\Phi_m\rangle$ として使うと、次のようになります（$P(m)>0$ の $m$ について）。

$$
\langle\Phi_m|A|\Phi_m\rangle=\sum_ja_j\,\big|\langle a_j|\Phi_m\rangle\big|^2
$$

これを (A-8) に代入します。

$$
\langle A\rangle=\sum_{m:P(m)>0}P(m)\sum_ja_j\,\big|\langle a_j|\Phi_m\rangle\big|^2
$$

和は有限なので、$m$ と $j$ の和の順序を入れ替えられます。$a_j$ は $m$ によらないので、$m$ の和の外に出せます。

$$
\langle A\rangle=\sum_ja_j\Big[\sum_{m:P(m)>0}P(m)\,\big|\langle a_j|\Phi_m\rangle\big|^2\Big]
$$

角括弧の中を、$q_j$ と書きます。

$$
q_j=\sum_{m:P(m)>0}P(m)\,\big|\langle a_j|\Phi_m\rangle\big|^2
$$

$q_j$ の意味を、確かめます。$P(j\mid m):=|\langle a_j|\Phi_m\rangle|^2$ は、結果 $m$ が出たあとの状態 $|\Phi_m\rangle$ を、基底 $\{|a_j\rangle\}$ で測ったときの、結果 $j$ の確率です。これは、結果 $m$ が出たという条件のもとでの、結果 $j$ の**条件付き確率**で、① の $p_j$ に、$|\varphi\rangle=|\Phi_m\rangle$ を入れたものです。全確率の法則から、$q_j=\sum_{m:P(m)>0}P(m)\,P(j\mid m)$ は、結果 $m$ を記録せずに、そのあと基底 $\{|a_j\rangle\}$ で測ったときの、結果 $j$ の確率です。したがって、$\langle A\rangle$ は、次のように、値 $a_j$ と確率 $q_j$ の積の和になります。

$$
\langle A\rangle=\sum_ja_j\,q_j
$$

これは、期待値の定義 $\sum_ip_ix_i$ そのものです。

**$P(m)=0$ の項**：(A-8) で和を制限した理由を確認します。$P(m)=0$ では $|\Phi_m\rangle$ が定まりません。しかし、① の結果から、規格化された任意の状態 $|\varphi\rangle$ で、$\langle\varphi|A|\varphi\rangle=\sum_ja_jp_j$ です（$p_j=|\langle a_j|\varphi\rangle|^2$）。① の展開 $|\varphi\rangle=\sum_jc_j|a_j\rangle$ と、$|\varphi\rangle$ のブラ $\langle\varphi|=\sum_kc_k^\ast\langle a_k|$ で $\langle\varphi|\varphi\rangle$ を書き、正規直交性 $\langle a_k|a_j\rangle=\delta_{kj}$ で $k=j$ の項だけを残します。

$$
\langle\varphi|\varphi\rangle=\sum_k\sum_jc_k^\ast c_j\,\delta_{kj}=\sum_j|c_j|^2
$$

① の $c_j=\langle a_j|\varphi\rangle$ から $|c_j|^2=p_j$ で、$\langle\varphi|\varphi\rangle=1$ なので、$\sum_jp_j=1$ です。

$\sum_ja_jp_j$ が有限であることを、2段で確かめます。$p_j\ge0$ なので $|a_jp_j|=|a_j|\,p_j$ で、三角不等式（和の絶対値は、絶対値の和以下）から、次の式です。

$$
\Big|\sum_ja_jp_j\Big|\le\sum_j|a_j|\,p_j
$$

各 $|a_j|$ は最大値 $\max_k|a_k|$ 以下で、$\sum_jp_j=1$ なので、右辺は $\max_k|a_k|$ 以下です。

$$
\sum_j|a_j|\,p_j\le\max_k|a_k|\sum_jp_j=\max_k|a_k|
$$

確率が零の添字に対して、便宜上どんな単位ベクトルを選んでも、その期待値は有限なので、重みを掛けた寄与は零です。これは和を零で補えるという意味です。条件付き状態や $P(j\mid m)$ 自体には値を割り当てません。

**確認（同じ基底で測る場合）**：$K_m=|a_m\rangle\langle a_m|$（$m=1,\dots,d$）を (A-7) に代入すると、$K_m|\Phi\rangle=|a_m\rangle\langle a_m|\Phi\rangle$（$\langle a_m|\Phi\rangle$ は数）で、$\sqrt{P(m)}=\|K_m\Phi\|=|\langle a_m|\Phi\rangle|$ です。$P(m)>0$ のとき、$e^{i\theta}:=\langle a_m|\Phi\rangle/|\langle a_m|\Phi\rangle|$（$|e^{i\theta}|=1$）と置くと

$$
|\Phi_m\rangle=\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}=e^{i\theta}|a_m\rangle
$$

で、$|a_m\rangle$ に絶対値 $1$ の数が掛かったものです。内積はケットについて線形なので、$\langle a_j|\big(e^{i\theta}|a_m\rangle\big)=e^{i\theta}\langle a_j|a_m\rangle$ です。数の積の絶対値は絶対値の積で、$|e^{i\theta}|=1$ なので、絶対値の2乗は $|\langle a_j|a_m\rangle|^2$ です。正規直交性から $\langle a_j|a_m\rangle=\delta_{jm}$ で、$\delta_{jm}$ は $0$ か $1$ なので、2乗しても $\delta_{jm}$ です。

$$
P(j\mid m)=\big|e^{i\theta}\langle a_j|a_m\rangle\big|^2=|\langle a_j|a_m\rangle|^2=|\delta_{jm}|^2=\delta_{jm}
$$

したがって、$q_j=\sum_mP(m)\,\delta_{jm}=P(j)$ で、先に基底 $\{|a_j\rangle\}$ で測ってから、もう一度、同じ基底で測ると、1回目と同じ結果 $j$ が、確率 $P(j)$ で、出ることを表しています。

まとめると、次の2つの式は、どちらも、定義 $\sum_ip_ix_i$ を当てはめたものです。

状態ベクトル $|\varphi\rangle$ の場合は、結果 $j$ の値が $a_j$、確率が $|\langle a_j|\varphi\rangle|^2$ で、結果は次の式です。

$$
\sum_ja_j\,\big|\langle a_j|\varphi\rangle\big|^2=\langle\varphi|A|\varphi\rangle
$$

結果を記録しない場合は、結果 $j$ の値が $a_j$、確率が $\sum_{m:P(m)>0}P(m)\,|\langle a_j|\Phi_m\rangle|^2$ で、結果は次の式です。

$$
\sum_ja_j\sum_{m:P(m)>0}P(m)\,\big|\langle a_j|\Phi_m\rangle\big|^2=\sum_{m:P(m)>0}P(m)\,\langle\Phi_m|A|\Phi_m\rangle
$$

右辺は、各 $m$ の期待値 $\langle\Phi_m|A|\Phi_m\rangle$ を値、$P(m)$ を確率とみなした平均にもなっています（全期待値の法則）。

<a id="A-5-1-3"></a>

#### A-5-1-3. ③ 期待値を再現する行列とその一意性

この項目では、期待値を $K_m$ と $\rho$ で書き直し、結果を記録しない場合の状態を表す行列を得ます。

いまの期待値は、状態の情報が、ケットとブラの両側に、$A$ を挟む形で現れています。状態の情報だけを1つの行列にまとめ、観測量 $A$ と分けて書くには、$A$ を、挟まれた位置から外に出す必要があります。

ここで、この項目で使う知識を、整理します。

- **空間と次元**：$\mathcal H=\mathbb C^d$。$|\Phi\rangle\in\mathcal H$（$\langle\Phi|\Phi\rangle=1$）、$K_m\in\mathbb C^{d\times d}$、$A=A^\dagger\in\mathbb C^{d\times d}$。
- **(A-7)**：$P(m)>0$ のとき、$|\Phi_m\rangle=K_m|\Phi\rangle/\sqrt{P(m)}$。
- **(A-8)**：$\langle A\rangle=\sum_{m:P(m)>0}P(m)\,\langle\Phi_m|A|\Phi_m\rangle$。
- **共役転置**：$(K|\Phi\rangle)^\dagger=\langle\Phi|K^\dagger$。
- **完全性関係**：$\{|j\rangle\}$（$j=1,\dots,d$）を、$\mathbb C^d$ の計算基底（$j$ 番目の成分だけが $1$ のベクトル）とします。$|j\rangle\langle j|$ は、$(j,j)$ 成分だけが $1$ の行列なので、$\sum_j|j\rangle\langle j|=I$ です。

**トレース**：$M\in\mathbb C^{d\times d}$ のトレースは、対角成分の和です。

$$
\operatorname{tr}M=\sum_{j=1}^dM_{jj}
$$

これを、計算基底のブラとケットで書きます。$M|j\rangle$ は $M$ の第 $j$ 列で、これに $\langle j|$ を掛けると、その第 $j$ 成分を取り出します。

$$
\langle j|M|j\rangle=M_{jj}
$$

したがって、次の式が成り立ちます。

$$
\operatorname{tr}M=\sum_j\langle j|M|j\rangle
$$

たとえば $M=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ では、$M|1\rangle$ は第1列、$M|2\rangle$ は第2列です。

$$
M|1\rangle=\begin{pmatrix}1\\3\end{pmatrix},\quad\langle1|M|1\rangle=1,\qquad M|2\rangle=\begin{pmatrix}2\\4\end{pmatrix},\quad\langle2|M|2\rangle=4
$$

和は $1+4=5=\operatorname{tr}M$ です。線形性は、成分ごとの和なので、次のように成り立ちます。

$$
\operatorname{tr}(aX+bY)=a\operatorname{tr}X+b\operatorname{tr}Y
$$

**ケットとブラの積（外積）と、密度行列**：列ベクトル $|u\rangle\in\mathbb C^d$ と、行ベクトル $\langle w|$ の積 $|u\rangle\langle w|$ は、$d\times d$ 行列です（① の補足で、$|a_j\rangle\langle a_j|$ として扱いました）。$|\Phi\rangle$ から作る、次の行列を、純粋状態 $|\Phi\rangle$ の**密度行列**と呼びます。状態ベクトル $|\Phi\rangle$ を、行列で表したものです。

$$
\rho=|\Phi\rangle\langle\Phi|\in\mathbb C^{d\times d}
$$

成分は、次のとおりです。

$$
\rho_{jk}=\Phi_j\Phi_k^\ast
$$

対角成分は $|\Phi_j|^2$ なので、トレースは、次のようになります。

$$
\operatorname{tr}\rho=\sum_j|\Phi_j|^2=\langle\Phi|\Phi\rangle=1
$$

たとえば $|\Phi\rangle=|+\rangle=\tfrac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}$ では、次のとおりです。

$$
\rho=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}
$$

(A-7) の第2式から、$P(m)>0$ の結果 $m$ について、$|\Phi_m\rangle$ は次のように書けます（先に示した等式 $K_m|\Phi\rangle=\sqrt{P(m)}\,|\Phi_m\rangle$ の両辺を、$\sqrt{P(m)}$ で割ったものです）。

$$
|\Phi_m\rangle=\frac{1}{\sqrt{P(m)}}\,K_m|\Phi\rangle
$$

ブラは、共役転置です。積の共役転置は、$\big(K_m|\Phi\rangle\big)^\dagger=\langle\Phi|K_m^\dagger$ です（先に示した式）。$\sqrt{P(m)}$ は実数なので、複素共役をとっても変わらず、次のようになります。

$$
\langle\Phi_m|=\frac{1}{\sqrt{P(m)}}\,\langle\Phi|K_m^\dagger
$$

この2つを、(A-8) の1項 $P(m)\,\langle\Phi_m|A|\Phi_m\rangle$ に代入します。

$$
P(m)\,\langle\Phi_m|A|\Phi_m\rangle=P(m)\cdot\frac{1}{\sqrt{P(m)}}\,\langle\Phi|K_m^\dagger\,A\,\frac{1}{\sqrt{P(m)}}\,K_m|\Phi\rangle
$$

$\frac{1}{\sqrt{P(m)}}$ が2つ掛かって $\frac{1}{P(m)}$ になり、掛けてあった $P(m)$ と打ち消し合います。

$$
P(m)\,\langle\Phi_m|A|\Phi_m\rangle=\langle\Phi|K_m^\dagger\,A\,K_m|\Phi\rangle\tag{A-13}
$$

右辺は、状態ベクトル $|\Phi\rangle$ を、ケットとブラの両方に含んでいます。ここから $A$ を外に出すために、完全性関係を使います。$\{|j\rangle\}$（$j=1,\dots,d$）を、$\mathbb C^d$ の計算基底とします。任意の $|v\rangle\in\mathbb C^d$ は、成分 $v_j=\langle j|v\rangle$ を使って、$|v\rangle=\sum_j|j\rangle\langle j|v\rangle$ と書けます。これが任意の $|v\rangle$ で成り立つので、次が成り立ちます（完全性関係）。

$$
\sum_j|j\rangle\langle j|=I\tag{A-14}
$$

完全性関係 (A-14) を、$\langle\varphi|B|\varphi\rangle$ の $B$ と $|\varphi\rangle$ の間に挿入します。一般に、$|\varphi\rangle\in\mathbb C^d$ と $B\in\mathbb C^{d\times d}$ について、$B|\varphi\rangle=BI|\varphi\rangle$ なので、次のように変形できます。

$$
\langle\varphi|B|\varphi\rangle=\sum_j\langle\varphi|B\,\boxed{|j\rangle\langle j|}\,|\varphi\rangle=\sum_j\langle\varphi|B|j\rangle\langle j|\varphi\rangle
$$

$\langle\varphi|B|j\rangle$ と $\langle j|\varphi\rangle$ は、どちらも数（スカラー）なので、順序を入れ替えられます。

$$
\langle\varphi|B|\varphi\rangle=\sum_j\boxed{\langle j|\varphi\rangle\langle\varphi|B|j\rangle}
$$

和の中の積 $\langle j|\varphi\rangle\langle\varphi|B$ は、行列の積の結合法則から、ブラ $\langle j|$ と、ケット $|j\rangle$ の間に、行列 $|\varphi\rangle\langle\varphi|B$ を挟んだ形 $\langle j|\big(|\varphi\rangle\langle\varphi|B\big)|j\rangle$ です。

$$
\langle\varphi|B|\varphi\rangle=\sum_j\langle j|\big(|\varphi\rangle\langle\varphi|B\big)|j\rangle
$$

復習のとおり、$\sum_j\langle j|M|j\rangle=\operatorname{tr}M$ なので、$M=|\varphi\rangle\langle\varphi|B$ とすると、次の式が成り立ちます。

$$
\langle\varphi|B|\varphi\rangle=\operatorname{tr}\big(\boxed{|\varphi\rangle\langle\varphi|}\,B\big)\tag{A-15}
$$

ここで、$|\varphi\rangle\langle\varphi|$ は、$|\varphi\rangle$ だけから決まる行列で、$B$ を含みません。(A-15) は、$\langle\varphi|B|\varphi\rangle$ を、$|\varphi\rangle$ だけに依存する行列 $|\varphi\rangle\langle\varphi|$ と、$B$ の積の、トレースとして書いたものです。

たとえば、$|\varphi\rangle=|+\rangle$、$B=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ なら、$\langle+|B|+\rangle=3$ で、$\operatorname{tr}\big(|+\rangle\langle+|B\big)=\frac12\operatorname{tr}\begin{pmatrix}3&3\\3&3\end{pmatrix}=3$ です。

次に、トレースの性質（巡回性）を確かめます。トレースには、積の順序を入れ替えても、値が変わらない性質があります（巡回性）。

$$
\operatorname{tr}(XY)=\operatorname{tr}(YX)\tag{A-16}
$$

成分で書くと、$\operatorname{tr}(XY)=\sum_{i,j}X_{ij}Y_{ji}=\sum_{j,i}Y_{ji}X_{ij}=\operatorname{tr}(YX)$ です。数の積の順序と、和の添字の名前を、入れ替えただけです。たとえば、$X=\begin{pmatrix}1&2\\3&4\end{pmatrix}$、$Y=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ なら、$\operatorname{tr}(XY)=5=\operatorname{tr}(YX)$ です。

**基底によらないこと**：計算基底でなくても、任意の正規直交基底 $\{|u_j\rangle\}$（$j=1,\dots,d$）で、$\sum_j\langle u_j|M|u_j\rangle=\operatorname{tr}M$ です。$U=(|u_1\rangle\ \cdots\ |u_d\rangle)$ はユニタリ行列（$U^\dagger U=UU^\dagger=I$）で、$\langle u_j|M|u_j\rangle=(U^\dagger MU)_{jj}$ なので、(A-16) から、$\sum_j\langle u_j|M|u_j\rangle=\operatorname{tr}(U^\dagger MU)=\operatorname{tr}(MUU^\dagger)=\operatorname{tr}M$ です。① で固有ベクトルの基底を使ったとき、$U^\dagger AU$ が対角行列になるのも、同じ形です。

(A-15) を、$B=K_m^\dagger AK_m$、$|\varphi\rangle=|\Phi\rangle$ に適用します。$\rho=|\Phi\rangle\langle\Phi|$（測定前の密度行列）なので、次のようになります。

$$
\langle\Phi|K_m^\dagger AK_m|\Phi\rangle=\operatorname{tr}\big(\rho\,K_m^\dagger AK_m\big)
$$

右辺の積の中で、$A$ は、$K_m^\dagger$ と $K_m$ の間にあります。(A-16) $\operatorname{tr}(XY)=\operatorname{tr}(YX)$ を、$X=\rho K_m^\dagger A$、$Y=K_m$ として使うと、トレースの中で、$K_m$ が、積の先頭に移ります。

$$
\operatorname{tr}\big(\rho K_m^\dagger A\,K_m\big)=\operatorname{tr}\big(K_m\,\rho K_m^\dagger A\big)
$$

したがって、$\langle\Phi|K_m^\dagger AK_m|\Phi\rangle$ は、次のトレースに等しくなります。

$$
\langle\Phi|K_m^\dagger AK_m|\Phi\rangle=\operatorname{tr}\big(K_m\rho K_m^\dagger\,A\big)\tag{A-17}
$$

右辺の積で、$A$ は右端にあり、左側の $K_m\rho K_m^\dagger$ は、$A$ を含みません。つまり、$K_m\rho K_m^\dagger$ は、$A$ によらず、$\rho$ と $K_m$ だけで決まる行列です。

(A-8) の各項に、(A-13) を使います。

$$
\langle A\rangle=\sum_m\langle\Phi|K_m^\dagger AK_m|\Phi\rangle
$$

各項に、(A-17) を使います。

$$
\langle A\rangle=\sum_m\operatorname{tr}\big(K_m\rho K_m^\dagger\,A\big)
$$

トレースの線形性（$\sum_m\operatorname{tr}X_m=\operatorname{tr}\sum_mX_m$）で、和を、トレースの中に入れます。

$$
\langle A\rangle=\operatorname{tr}\Big(\sum_mK_m\rho K_m^\dagger\,A\Big)
$$

行列の積の分配法則（$\sum_mX_mA=\big(\sum_mX_m\big)A$）で、右端の共通の因子 $A$ を、和の外に括り出します。

$$
\langle A\rangle=\operatorname{tr}\Big(\Big[\sum_mK_m\rho K_m^\dagger\Big]A\Big)\tag{A-18}
$$

(A-18) の角括弧の中が、$A$ を含まない部分で、次の行列です。

$$
\boxed{\sum_mK_m\rho K_m^\dagger}\tag{A-19}
$$

任意の観測量の期待値が、この行列と $A$ のトレースで決まるので、結果を記録しない場合の状態は、この行列で表せます。

逆に、$X,Y\in\mathbb C^{d\times d}$ が、すべての $A=A^\dagger\in\mathbb C^{d\times d}$ で $\operatorname{tr}(XA)=\operatorname{tr}(YA)$ を満たすなら、$X=Y$ です。次の3段階で示します。

**(1) 任意の行列は、2つのエルミート行列で書ける。** 任意の $M\in\mathbb C^{d\times d}$ について、次の $H_1,H_2\in\mathbb C^{d\times d}$ は $H_i=H_i^\dagger$ を満たし、$M=H_1+iH_2$ です。

$$
H_1=\frac{M+M^\dagger}{2},\qquad H_2=\frac{M-M^\dagger}{2i}
$$

ここで、(2)、(3) で示す命題を、式で書いておきます。$X,Y\in\mathbb C^{d\times d}$ について、仮定（すべての $A=A^\dagger\in\mathbb C^{d\times d}$ で $\operatorname{tr}(XA)=\operatorname{tr}(YA)$）から、結論 $X=Y$ が成り立ちます。

$$
\Big[\ \operatorname{tr}(XA)=\operatorname{tr}(YA)\ \ (\forall A=A^\dagger\in\mathbb C^{d\times d})\ \Big]\ \Longrightarrow\ X=Y\tag{A-20}
$$

仮定は、「$Y$ も、すべての観測量で、$X$ と同じ期待値を再現する」という、$Y$ についての条件です。特定の行列について、成分で確かめるものではなく、これが成り立つとして、結論を導きます。

**(2) 仮定の条件を、すべての行列 $M$ に広げる。** 仮定は、エルミート行列 $A$ についての等式ですが、これを、任意の行列 $M$ についての等式 $\operatorname{tr}(XM)=\operatorname{tr}(YM)$ に、広げます。(1) の $M=H_1+iH_2$ を、$\operatorname{tr}(XM)$ に代入し、トレースの線形性で、分けます。

$$
\operatorname{tr}(XM)=\operatorname{tr}(XH_1)+i\operatorname{tr}(XH_2)
$$

仮定は、すべてのエルミート行列 $A$ で成り立つので、$A=H_1$ と $A=H_2$ のときも、成り立ちます（$H_1,H_2$ は、エルミート行列です）。したがって、$\operatorname{tr}(XH_1)=\operatorname{tr}(YH_1)$、$\operatorname{tr}(XH_2)=\operatorname{tr}(YH_2)$ を、代入できます。

$$
\operatorname{tr}(XM)=\operatorname{tr}(YH_1)+i\operatorname{tr}(YH_2)
$$

線形性で、戻します。

$$
\operatorname{tr}(XM)=\operatorname{tr}(YM)
$$

**(3) 成分を比べて、$X=Y$ を示す。** $M=|j\rangle\langle k|$ として、$\operatorname{tr}(XM)$ を、成分で計算します。トレースの式 $\operatorname{tr}N=\sum_i\langle i|N|i\rangle$（$\{|i\rangle\}$ は計算基底）に、$N=XM=X|j\rangle\langle k|$ を入れます。

$$
\operatorname{tr}\big(X|j\rangle\langle k|\big)=\sum_i\langle i|\big(X|j\rangle\langle k|\big)|i\rangle
$$

行列の積の結合法則で、括弧を外すと、$\langle i|X|j\rangle$ と $\langle k|i\rangle$ の積になります。$\langle k|i\rangle$ は数です。

$$
\operatorname{tr}\big(X|j\rangle\langle k|\big)=\sum_i\langle i|X|j\rangle\langle k|i\rangle
$$

$\langle i|X|j\rangle$ と $\langle k|i\rangle$ は数なので、順序を入れ替え、$\langle k|$ と $X|j\rangle$ の間に、$\sum_i|i\rangle\langle i|$ をまとめます。

$$
\operatorname{tr}\big(X|j\rangle\langle k|\big)=\langle k|\Big(\sum_i|i\rangle\langle i|\Big)X|j\rangle
$$

完全性関係 (A-14) を使います。

$$
\operatorname{tr}\big(X|j\rangle\langle k|\big)=\langle k|X|j\rangle=X_{kj}
$$

$Y$ についても、同じ計算で $\operatorname{tr}\big(Y|j\rangle\langle k|\big)=Y_{kj}$ です。(2) から、$\operatorname{tr}(XM)=\operatorname{tr}(YM)$ なので、すべての $j,k$ で $X_{kj}=Y_{kj}$ です。すべての成分が等しいので、次の式が成り立ちます。

$$
\boxed{X=Y}
$$

これで、(A-20) が示せました。この結論を、結果を記録しない場合の状態に当てはめます。

まず、「状態を行列で表す」ことの意味を定めます。状態を行列 $\rho$ で表すとは、その行列が、すべての観測量 $A$（$A=A^\dagger$）の期待値を、$\operatorname{tr}(\rho A)$ として再現することとします。この条件を満たす行列を、一般の**密度行列**と呼びます。純粋状態の $|\Phi\rangle\langle\Phi|$ が、この条件を満たすことを、次に示します。

測定前の状態 $|\Phi\rangle$ での、観測量 $A$ の期待値は $\langle\Phi|A|\Phi\rangle$ です。これが $\operatorname{tr}(\rho A)$ の形になることを、(A-15) から示します。任意の $|\varphi\rangle\in\mathbb C^d$ と $B\in\mathbb C^{d\times d}$ について、次の式です。

$$
\langle\varphi|B|\varphi\rangle=\operatorname{tr}\big(|\varphi\rangle\langle\varphi|\,B\big)\qquad(\text{A-15：再掲})
$$

$|\varphi\rangle$ を、測定前の状態 $|\Phi\rangle\in\mathbb C^d$ にします。

$$
\langle\Phi|B|\Phi\rangle=\operatorname{tr}\big(|\Phi\rangle\langle\Phi|\,B\big)
$$

右辺の $|\Phi\rangle\langle\Phi|$ は、測定前の状態 $|\Phi\rangle$ から作る行列で、純粋状態の密度行列の定義に出てくる行列です。

$$
\rho:=|\Phi\rangle\langle\Phi|\in\mathbb C^{d\times d}\qquad(\text{純粋状態の密度行列の定義：再掲})
$$

この定義を、右辺に使います。

$$
\langle\Phi|B|\Phi\rangle=\operatorname{tr}(\rho B)
$$

$B$ を、観測量 $A$（$A=A^\dagger\in\mathbb C^{d\times d}$）にします。

$$
\langle\Phi|A|\Phi\rangle=\operatorname{tr}(\rho A)\qquad(\forall A=A^\dagger)
$$

したがって、$\rho=|\Phi\rangle\langle\Phi|$ は、すべての観測量 $A$ の期待値を $\operatorname{tr}(\rho A)$ として再現します。これは、最初に定めた、状態を行列で表すための条件なので、$\rho$ は、測定前の状態 $|\Phi\rangle$ を表す行列です。

次に、すべての観測量 $A$ について、測定前の期待値 $\langle\Phi|A|\Phi\rangle$ を、行列と $A$ のトレースとして再現する行列が、$\rho$ だけであることを、(A-20) を使って示します。

$$
\Big[\ \operatorname{tr}(XA)=\operatorname{tr}(YA)\ \ (\forall A=A^\dagger\in\mathbb C^{d\times d})\ \Big]\ \Longrightarrow\ X=Y\qquad(\text{A-20：再掲})
$$

**主張**：$Y\in\mathbb C^{d\times d}$ が、次の式を満たすなら、$Y=\rho$ です。

$$
\operatorname{tr}(YA)=\langle\Phi|A|\Phi\rangle\qquad(\forall A=A^\dagger\in\mathbb C^{d\times d})
$$

**導出**：測定前の期待値を再現する式は、次のとおりです。

$$
\langle\Phi|A|\Phi\rangle=\operatorname{tr}(\rho A)\qquad(\forall A=A^\dagger)
$$

主張の式の右辺は、この式の左辺と同じ $\langle\Phi|A|\Phi\rangle$ です。そこで、$\operatorname{tr}(\rho A)$ と $\operatorname{tr}(YA)$ を、$\langle\Phi|A|\Phi\rangle$ を挟んで並べます。

$$
\operatorname{tr}(\rho A)=\langle\Phi|A|\Phi\rangle=\operatorname{tr}(YA)\qquad(\forall A=A^\dagger\in\mathbb C^{d\times d})
$$

$\operatorname{tr}(\rho A)=\langle\Phi|A|\Phi\rangle=\operatorname{tr}(YA)$ の両端は、(A-20) の仮定 $\operatorname{tr}(XA)=\operatorname{tr}(YA)$ で、$X$ を $\rho$ にしたものです（$Y$ はそのままです）。したがって、(A-20) の結論 $X=Y$ も、$X$ を $\rho$ にして、次の式が成り立ちます。

$$
Y=\rho
$$

測定前の状態を行列で表す条件を満たす行列は、$\rho$ だけです。次に、結果を記録しない場合の状態を表す行列を、(A-18) から求めます。

$$
\langle A\rangle=\operatorname{tr}\Big(\Big[\sum_mK_m\rho K_m^\dagger\Big]A\Big)\qquad(\text{A-18：再掲})
$$

ここで、$\rho$ と $\{K_m\}$ は固定します。各記号は、次のとおりです。

- $\rho$：測定前の状態を表す行列（密度行列）
- $\{K_m\}$：測定演算子
- $A$：観測量（$A=A^\dagger$）
- $\langle A\rangle$：結果を記録しない場合の、観測量 $A$ の期待値

角括弧の中が、(A-19) の行列です。これを $X$ と置きます。

$$
X=\sum_mK_m\rho K_m^\dagger
$$

このとき、(A-18) は、次の式です。

$$
\langle A\rangle=\operatorname{tr}(XA)\qquad(\forall A=A^\dagger)
$$

$Y\in\mathbb C^{d\times d}$ も、すべての $A=A^\dagger$ で、同じ期待値を再現する（$\operatorname{tr}(YA)=\langle A\rangle$）とします。$\langle A\rangle$ を経由して、次の式が成り立ちます。

$$
\operatorname{tr}(XA)=\langle A\rangle=\operatorname{tr}(YA)\qquad(\forall A=A^\dagger\in\mathbb C^{d\times d})
$$

両端の $\operatorname{tr}(XA)=\operatorname{tr}(YA)$ が、(A-20) の仮定そのものなので、$Y=X$ です。したがって、固定した $\rho$ と $\{K_m\}$ について、すべての観測量の期待値を再現する行列は、(A-19) の行列 $X$ だけです。$X$ と異なる行列は、少なくとも1つの $A$ で、期待値が一致しません。

**一般形（$d=2$）**：$X\neq Y$ なら、期待値が一致しない $A$ が少なくとも1つあることを、$2\times2$ 行列の成分で確かめます。

$X,Y\in\mathbb C^{2\times2}$ とし、差を $D$ と置きます。

$$
D=X-Y
$$

トレースの線形性から、$\operatorname{tr}(XA)-\operatorname{tr}(YA)=\operatorname{tr}(DA)$ です。期待値が一致する（$\operatorname{tr}(XA)=\operatorname{tr}(YA)$）ことは、$\operatorname{tr}(DA)=0$ と同じです。

観測量 $A\in\mathbb C^{2\times2}$ の成分を、$A_{jk}$ と書きます。

$$
A=\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}
$$

※ 基底ケット $|0\rangle,|1\rangle$ と、そのブラは、次のとおりです。この順に、1 番目、2 番目と数えます。

$$
|0\rangle=\begin{pmatrix}1\\0\end{pmatrix},\quad|1\rangle=\begin{pmatrix}0\\1\end{pmatrix},\qquad\langle0|=\begin{pmatrix}1&0\end{pmatrix},\quad\langle1|=\begin{pmatrix}0&1\end{pmatrix}
$$

成分は、基底ケットとブラで挟んだ値です。たとえば、$A_{12}$ は、次のとおりです。

$$
\langle0|A|1\rangle=\begin{pmatrix}1&0\end{pmatrix}\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}\begin{pmatrix}0\\1\end{pmatrix}=\begin{pmatrix}1&0\end{pmatrix}\begin{pmatrix}A_{12}\\A_{22}\end{pmatrix}=A_{12}
$$

4つの成分は、次のとおりです。

$$
A_{11}=\langle0|A|0\rangle,\quad A_{12}=\langle0|A|1\rangle,\quad A_{21}=\langle1|A|0\rangle,\quad A_{22}=\langle1|A|1\rangle
$$

観測量は $A=A^\dagger$（エルミート行列）です。$A^\dagger$ の $(j,k)$ 成分は $A_{kj}^\ast$ なので、$A^\dagger=A$ は、すべての $j,k$ で次の式が成り立つことです。

$$
A_{jk}=A_{kj}^\ast
$$

$j=k$ では $A_{jj}=A_{jj}^\ast$ なので、$A_{11},A_{22}$ は実数です。$(j,k)=(2,1)$ では $A_{21}=A_{12}^\ast$ です。したがって、$A$ は次の形です。

$$
A=\begin{pmatrix}A_{11}&A_{12}\\A_{12}^\ast&A_{22}\end{pmatrix},\qquad A_{11},A_{22}\in\mathbb R,\quad A_{12}\in\mathbb C
$$

積 $DA$ の $(j,j)$ 成分は $\sum_kD_{jk}A_{kj}$ なので、トレース $\operatorname{tr}(DA)=\sum_{j,k}D_{jk}A_{kj}$ を、成分で書き下します。

$$
\operatorname{tr}(DA)=D_{11}A_{11}+D_{22}A_{22}+D_{21}A_{12}+D_{12}A_{12}^\ast
$$

期待値が一致するなら、$\operatorname{tr}(DA)=0$ は、どの観測量 $A$ でも成り立ちます。$A$ は、成分 $A_{11},A_{22}$（実数）と $A_{12}$（複素数）を自由に選べる行列なので、次の4つの $A$ を選んで、$\operatorname{tr}(DA)=0$ から $D$ の成分を求めます。

(1) $A_{11}=1$、$A_{22}=0$、$A_{12}=0$ とします。

$$
A=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad\operatorname{tr}(DA)=D_{11}\cdot1+D_{22}\cdot0+D_{21}\cdot0+D_{12}\cdot0=D_{11}
$$

$\operatorname{tr}(DA)=0$ なので、$D_{11}=0$ です。

(2) $A_{11}=0$、$A_{22}=1$、$A_{12}=0$ とします。

$$
A=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad\operatorname{tr}(DA)=D_{11}\cdot0+D_{22}\cdot1+D_{21}\cdot0+D_{12}\cdot0=D_{22}
$$

$\operatorname{tr}(DA)=0$ なので、$D_{22}=0$ です。

(3) $A_{11}=0$、$A_{22}=0$、$A_{12}=1$ とします。このとき $A_{21}=A_{12}^\ast=1$ です。

$$
A=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad\operatorname{tr}(DA)=D_{21}\cdot1+D_{12}\cdot1=D_{12}+D_{21}
$$

$\operatorname{tr}(DA)=0$ なので、$D_{12}+D_{21}=0$ です。

(4) $A_{11}=0$、$A_{22}=0$、$A_{12}=i$ とします。このとき $A_{21}=A_{12}^\ast=-i$ です。

$$
A=\begin{pmatrix}0&i\\-i&0\end{pmatrix},\qquad\operatorname{tr}(DA)=D_{21}\cdot i+D_{12}\cdot(-i)=i\,(D_{21}-D_{12})
$$

$\operatorname{tr}(DA)=0$ を虚数単位 $i$（$\neq0$）で割ると、$D_{21}-D_{12}=0$ です。

(3) と (4) の式から、$D_{12}$ と $D_{21}$ を求めます。足すと $2D_{21}=0$、引くと $2D_{12}=0$ です。(1)〜(4) から、$D$ の4つの成分はすべて $0$ で、$D=0$、つまり $X=Y$ です（(A-20) の $d=2$ の場合を、成分で確かめたものです）。

これは、(A-20) の**対偶**です。(A-20) は「すべての $A$ で $\operatorname{tr}(XA)=\operatorname{tr}(YA)$ ならば、$X=Y$」なので、その対偶は、「$X\neq Y$ ならば、$\operatorname{tr}(XA)\neq\operatorname{tr}(YA)$ となる $A$ がある」です。具体的には、$X\neq Y$ なら、(1)〜(4) の $A$ のうち、少なくとも1つで、期待値が一致しません。4つの $A$ すべてで期待値が一致するなら、$D=0$ になって、$X\neq Y$ に反するからです。

※ 対偶：「P ならば Q」に対して、「Q でないならば P でない」という命題。2つは、同じ内容を表します。

<a id="A-5-1-4"></a>

#### A-5-1-4. パウリ行列による成分の検算

**パウリ行列での検算**　$d=2$ では、成分ごとの確認を4つのトレースにまとめられます。まず単位行列 $I$ と、次のパウリ行列を使って展開を導きます。

$$
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\qquad\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}
$$

**主張**：任意の $M\in\mathbb C^{2\times2}$ は、次のように書けます。

$$
M=\tfrac12\operatorname{tr}(M)\,I+\sum_{j\in\{x,y,z\}}\tfrac12\operatorname{tr}(\sigma_jM)\,\sigma_j
$$

虚数単位 $i$ と区別して、行列を選ぶ添字を $j$ と書きます。

**関連資料**　[パウリ行列による展開（Part II §5）](../04_群論・代数/pauli_matrices_derivation_and_group.md#p2-5)

**導出**：$M$ の成分を、次のとおりとします。

$$
M=\begin{pmatrix}M_{11}&M_{12}\\M_{21}&M_{22}\end{pmatrix}
$$

**方針**：$M$ が、$I,\sigma_x,\sigma_y,\sigma_z$ の組み合わせで書けるとして、4つの係数を未知数に置き、両辺の成分を比べて、係数を求めます。そのあとで、求めた係数が、トレースで書けることを示します。

ここで $I$ も使うのは、$\sigma_x,\sigma_y,\sigma_z$ の3つだけでは、書けない $M$ があるからです。3つの線形結合で書ける行列の全体を、次の集合で表します。

$$\Big\{\sum_{j\in\{x,y,z\}}a_j\sigma_j\ \Big|\ a_j\in\mathbb C\Big\}$$

この集合の元のトレースを、計算します。$\operatorname{tr}(\sigma_x)=\operatorname{tr}(\sigma_y)=0$、$\operatorname{tr}(\sigma_z)=1+(-1)=0$ なので、次のとおりです。

$$\operatorname{tr}\Big(\sum_{j\in\{x,y,z\}}a_j\sigma_j\Big)=\sum_{j\in\{x,y,z\}}a_j\operatorname{tr}(\sigma_j)=0\qquad(a_j\in\mathbb C)$$

つまり、この集合の元は、トレースが、つねに $0$ です。したがって、トレースが $0$ でない $M$ は、この集合に入らず、3つだけでは書けません。たとえば $M=I$ は、$\operatorname{tr}(I)=1+1=2\neq0$ なので、書けません。トレースが $0$ でない行列を書くには、$\sigma_x,\sigma_y,\sigma_z$ のほかに、トレースが $0$ でない行列が必要です。単位行列 $I$ が、これにあたります。そこで、ここでは、$I$ も使い、$I,\sigma_x,\sigma_y,\sigma_z$ の4つの線形結合を考えます。

$2\times2$ の複素行列の全体を、$\mathbb C^{2\times2}$ と書きます。$\mathbb C^{2\times2}$ は、行列の和と、複素数倍について、ベクトル空間です。4つの成分（$M_{11},M_{12},M_{21},M_{22}$）を、自由に決められるので、このベクトル空間の次元は $4$ です。4つの行列 $I,\sigma_x,\sigma_y,\sigma_z$ で足りるかどうかを、次の節で、内積を使って確かめます。

**内積と直交性**：行列の内積を、ベクトルの内積から作ります。まず、ベクトルの内積を確かめます。$u,v\in\mathbb C^n$ の内積は $u^\dagger v$ です。$u^\dagger$ は、$u$ の各成分を複素共役にして、横に並べた行ベクトルです。

$$u^\dagger v=\begin{pmatrix}u_1^\ast&\cdots&u_n^\ast\end{pmatrix}\begin{pmatrix}v_1\\\vdots\\v_n\end{pmatrix}=\sum_iu_i^\ast v_i$$

複素共役を付けるのは、$u=v$ のとき、$\sum_i|u_i|^2\geq0$ にするためです。付けないと、たとえば $u=(i)$（成分が1つ）で、$u^Tu=i\cdot i=-1$ になります。

次に、$2\times2$ 行列 $A$ の4つの成分を、行ごとに左から右へ、1つのベクトルに並べます（Python の `flatten` と同じ並べ方です）。これを $\operatorname{vec}(A)$ と書きます。列ベクトルを、転置 $^T$ で、横に書きます。

$$\operatorname{vec}(A)=(A_{11},A_{12},A_{21},A_{22})^T$$

**補足**（一般の $n\times n$ 行列）：同じ並べ方を、一般の $n\times n$ 行列に広げると、次のようになります。

$$\boxed{\operatorname{vec}(A)=(A_{11},\ldots,A_{1n},A_{21},\ldots,A_{2n},\ldots,A_{n1},\ldots,A_{nn})^T,\qquad[\operatorname{vec}(A)]_{n(j-1)+k}=A_{jk}}$$

$n=2$ のときは、$[\operatorname{vec}(A)]_{2(j-1)+k}=A_{jk}$（$j,k=1,2$）で、上の式になります。

行列をベクトルに直したので、ベクトルの内積が使えます。内積を使う目的は、次の2つです。

(i) $I,\sigma_x,\sigma_y,\sigma_z$ が、互いに直交することを確かめる。

(ii) $M$ の係数が、内積で表せることを示す。

(ii) を、ベクトルの小さな例で確かめます。実数のベクトルなので、内積は $^T$ で書けます。$\mathbb R^2$ のベクトル $v$ が、$e_1=(1,1)^T$、$e_2=(1,-1)^T$ の線形結合として、$v=c_1e_1+c_2e_2$ と書けるとします。$e_1^Te_2=1-1=0$ で、$e_1$ と $e_2$ は直交します。$v=c_1e_1+c_2e_2$ の両辺と、$e_1$ の内積をとると、$c_2$ の項が消えます。

$$e_1^Tv=c_1e_1^Te_1+c_2e_1^Te_2=c_1e_1^Te_1$$

したがって、$c_1=\frac{e_1^Tv}{e_1^Te_1}$ です。$e_2$ との内積では、$c_2=\frac{e_2^Tv}{e_2^Te_2}$ です。$v=(3,1)^T$ なら、次のとおりです（$v=2e_1+e_2$ になります）。

$$c_1=\frac{3+1}{2}=2,\qquad c_2=\frac{3-1}{2}=1$$

この例の計算を、一般の形で書きます。$e_1,\dots,e_n$ を、互いに直交する基底とします。互いに直交する、とは、異なる2つの内積が $0$ になることです。

$$e_j^\dagger e_k=0\quad(j\neq k)\tag{A-21}$$

(A-21) は、$j\neq k$ のとき $0$ です。クロネッカーのデルタ $\delta_{jk}$ を使うと、次のように書けます。基底の長さは $1$ とは限らないので、$e_j^\dagger e_j$ が付きます。

$$e_j^\dagger e_k=(e_j^\dagger e_j)\,\delta_{jk}$$

$v=\sum_kc_ke_k$ と書けるとします。両辺に、左から $e_j^\dagger$ をかけると、$k=j$ の項だけが残ります。

$$e_j^\dagger v=\sum_kc_ke_j^\dagger e_k=\sum_kc_k\,(e_j^\dagger e_j)\,\delta_{jk}=c_je_j^\dagger e_j$$

したがって、係数は、次の式で表せます。

$$c_j=\frac{e_j^\dagger v}{e_j^\dagger e_j}\tag{A-22}$$

例の $c_1,c_2$ は、$e_j^T$（実数のベクトルの $e_j^\dagger$）で、この式を使ったものです。

基底が互いに直交していれば、係数は、内積で表せます。行列でも、同じです。内積を計算する2つの行列の組は、(i) では $P_j$ と $P_k$（$I,\sigma_x,\sigma_y,\sigma_z$ のどれか2つ）です。これは、例の $e_1$ と $e_2$ の内積にあたります。行列では、$e_j$ が $P_j$、$e_k$ が $P_k$、$v$ が $M$ にあたります。$e_j$ と $e_k$ の内積 (A-21) は $P_j$ と $P_k$ の内積、$e_j$ と $v$ の内積 (A-22) は $P_j$ と $M$ の内積です。そこで、一般の2つの行列 $A,B$ の内積を定めます。

行列の内積は、行列をベクトルに直して、そのベクトルの内積として定めます。$A$ と $B$ は、同じ形の行列とし、どちらも、行ごとに左から右へ、同じ順に並べます。たとえば、$\operatorname{vec}(A)$ の1番目が $A_{11}$ なら、$\operatorname{vec}(B)$ の1番目も $B_{11}$ です。$\operatorname{vec}(A)^\dagger$ は、$\operatorname{vec}(A)$ の成分を、複素共役にした、行ベクトルです。

$$\operatorname{vec}(A)^\dagger=(A_{11}^\ast,A_{12}^\ast,A_{21}^\ast,A_{22}^\ast)$$

$$\langle A,B\rangle=\operatorname{vec}(A)^\dagger\operatorname{vec}(B)=\sum_{j,k}A_{jk}^\ast B_{jk}$$

これを、トレースで書き直します。ダガー演算子の定義から $(A^\dagger)_{kj}=A_{jk}^\ast$ なので、トレースの定義と行列の積の成分から、次の式が成り立ちます。

$$\operatorname{tr}(A^\dagger B)=\sum_k(A^\dagger B)_{kk}=\sum_{k,j}(A^\dagger)_{kj}B_{jk}=\sum_{j,k}A_{jk}^\ast B_{jk}$$

右辺は、$\langle A,B\rangle$ の右辺と同じです。したがって、次の式が成り立ちます。

$$\langle A,B\rangle=\operatorname{tr}(A^\dagger B)\tag{A-23}$$

一般の複素行列では、ダガー演算子 $\dagger$（転置と複素共役）が必要です。$A=B$ のとき、$\langle A,A\rangle=\sum_{j,k}|A_{jk}|^2$ となり、$A\neq0$ なら $0$ より大きくなるためです。一方、$A$ がエルミート行列（$A^\dagger=A$）なら、$\dagger$ は外れて、$\langle A,B\rangle=\operatorname{tr}(AB)$ です。$I,\sigma_x,\sigma_y,\sigma_z$ は、どれもエルミート行列（$P^\dagger=P$）なので、これらどうしの内積は、積のトレース $\operatorname{tr}(PQ)$ です。成分で書くと、$\operatorname{tr}(PQ)=\sum_{a,b}P_{ab}Q_{ba}$ です。4つの行列の成分を、図に示します。

![4つの行列の成分と、積のトレースが 0 になる仕組み](figures/mp09_pauli_components.png)

*4つの行列の成分を、値ごとに色分けしたものです。$I$ と $\sigma_z$ は対角だけ、$\sigma_x$ と $\sigma_y$ は非対角だけに値があります。積のトレースは、$P$ の $(a,b)$ 成分と $Q$ の $(b,a)$ 成分の積の和なので、$I$ と $\sigma_z$ では符号が、$\sigma_x$ と $\sigma_y$ では位相が逆で、打ち消し合って $0$ になります。同じ行列どうしでは、同じ向きで足し合わさります。図を描くときに、3つのトレースの値（$0,0,2$）と、成分の位置を、行列から計算して確かめています。*

次に、$\sigma_x\sigma_y$ を、行列の掛け算で計算します。

$$\sigma_x\sigma_y=\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}0&-i\\i&0\end{pmatrix}=\begin{pmatrix}i&0\\0&-i\end{pmatrix}=i\,\sigma_z$$

ほかの組み合わせも、同じ掛け算で計算できます。結果を、表にします（行が左の行列、列が右の行列）。

| 積 | $\sigma_x$ | $\sigma_y$ | $\sigma_z$ |
|---|---|---|---|
| $\sigma_x$ | $I$ | $i\sigma_z$ | $-i\sigma_y$ |
| $\sigma_y$ | $-i\sigma_z$ | $I$ | $i\sigma_x$ |
| $\sigma_z$ | $i\sigma_y$ | $-i\sigma_x$ | $I$ |

この表の各項の、トレースをとります。対角成分の項は $I$ なので、$\operatorname{tr}(I)=2$ です。非対角成分の項は $\pm i\sigma_l$ なので、$\operatorname{tr}(\pm i\sigma_l)=\pm i\operatorname{tr}(\sigma_l)=0$ です。$I$ との内積は、$\operatorname{tr}(I\sigma_j)=\operatorname{tr}(\sigma_j)=0$、$\operatorname{tr}(II)=2$ です。4つの行列を、$P_0=I$、$P_x=\sigma_x$、$P_y=\sigma_y$、$P_z=\sigma_z$ と書くと、内積の表は、次のとおりです。

| $\operatorname{tr}(P_jP_k)$ | $I$ | $\sigma_x$ | $\sigma_y$ | $\sigma_z$ |
|---|---|---|---|---|
| $I$ | $2$ | $0$ | $0$ | $0$ |
| $\sigma_x$ | $0$ | $2$ | $0$ | $0$ |
| $\sigma_y$ | $0$ | $0$ | $2$ | $0$ |
| $\sigma_z$ | $0$ | $0$ | $0$ | $2$ |

つまり、次の式が成り立ちます（$\delta_{jk}$ は、$j=k$ なら $1$、$j\neq k$ なら $0$）。4つの行列は、互いに直交します。

$$\operatorname{tr}(P_jP_k)=2\,\delta_{jk}\tag{A-24}$$

![積の表と、内積の表](figures/mp10_pauli_inner_product.png)

*(a) 積 $\sigma_j\sigma_k$ の表です。対角（青）は $I$ でトレースは $2$、非対角（黄）は $\pm i\sigma_l$ でトレースは $0$ です。(b) 4つの行列 $I,\sigma_x,\sigma_y,\sigma_z$ の内積 $\operatorname{tr}(P_jP_k)$ の表です。対角だけが $2$ で、互いに直交します。図を描くときに、積の表の9個の積と、内積の表（$2\delta_{jk}$）を、行列から計算して確かめています。*

**期待値との関係**：この内積は、期待値にも現れます。測定前の状態 $|\Phi\rangle$ の密度行列 $\rho=|\Phi\rangle\langle\Phi|$ は、エルミート行列（$\rho^\dagger=\rho$）です。観測量 $A$ の期待値 $\langle\Phi|A|\Phi\rangle$ は、(A-15) から、$\operatorname{tr}(\rho A)$ です。$\rho^\dagger=\rho$ から、これは、$\rho$ と $A$ の内積（(A-23)）になります。

$$\langle\Phi|A|\Phi\rangle=\operatorname{tr}(\rho A)=\operatorname{tr}(\rho^\dagger A)=\langle\rho,A\rangle$$

つまり、期待値は、状態の行列 $\rho$ と、観測量 $A$ の内積です。期待値 $\langle A\rangle$ と、内積 $\langle\rho,A\rangle$ は、山括弧が似ていますが、別のものです。

**直交から、線形独立が出る**：$a_0I+a_x\sigma_x+a_y\sigma_y+a_z\sigma_z=0$ とします。両辺と $P_j$ の内積（積のトレース）をとると、右辺は $0$、左辺は、直交性から、$2a_j$ だけが残ります。

$$\operatorname{tr}\big(P_j(a_0I+a_x\sigma_x+a_y\sigma_y+a_z\sigma_z)\big)=\sum_ka_k\operatorname{tr}(P_jP_k)=2a_j=0$$

よって、$a_0=a_x=a_y=a_z=0$ です。4つの行列は、線形独立です。次元が $4$ のベクトル空間 $\mathbb C^{2\times2}$ の中の、線形独立な4つの行列は、基底になるので、任意の $M$ が、$I,\sigma_x,\sigma_y,\sigma_z$ の組み合わせとして、ただ1通りに書けます。方針の「書けるとして」は、これで確かめられました。

![2×2 行列は4次元＝3（トレースが 0）＋1（I）](figures/mp11_pauli_dimension.png)

*ベクトル空間 $\mathbb C^{2\times2}$（次元 $4$）は、$I$ の方向（次元 $1$）と、トレースが $0$ の行列の部分空間（次元 $3$）に、直交して分かれます（$\operatorname{tr}(I\sigma_j)=0$）。$M$ のトレースが $0$ でないと、$M$ は、平面の外（$I$ の方向）にはみ出します。その成分が $c_0I$（$c_0=\frac12\operatorname{tr}(M)$）です。3つ（$\sigma_x,\sigma_y,\sigma_z$）だけでは平面の中しか張れず、$I$ も含めた4つで、全体を張れます。図を描くときに、例の $M=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ で、$c_0=\frac52$、$M-c_0I$ のトレースが $0$ で $I$ と直交すること、$\sigma_x,\sigma_y,\sigma_z$ の組み合わせで書けることを、確かめています。*

ここまでで、任意の $M$ が、$I,\sigma_x,\sigma_y,\sigma_z$ の組み合わせとして、ただ1通りに書けることが分かりました。次に、その組み合わせの係数を、$M$ の成分とトレースで書きます。方針のとおり、手順 1・2 では、係数を未知数に置いて、成分を比べ、係数を求めます。手順 3・4 では、求めた係数が、トレースで書けることを示して、主張の式を得ます。

係数の記号を、ここで変えます。「直交から、線形独立が出る」の段落の $a_0,a_x,a_y,a_z$ は、組み合わせが $0$ になるとして置いた、任意の係数で、$M$ とは関係がありませんでした。ここからは、$M$ を表す係数を求めるので、別の記号 $c_0,c_x,c_y,c_z$ を使います。直前の図の説明に出た $c_0$ も、この係数です。$c_j$ は、(A-22) の $c_j$（$v$ を基底で展開したときの係数）にあたり、手順 3 で (A-22) を使います。

手順 1：複素数の係数 $c_0,c_x,c_y,c_z$ を未知数として、$c_0I+c_x\sigma_x+c_y\sigma_y+c_z\sigma_z$ を行列で書きます。$c_0I$ は対角成分がどちらも $c_0$、$c_x\sigma_x$ は非対角成分がどちらも $c_x$、$c_y\sigma_y$ は $(1,2)$ 成分が $-ic_y$ で $(2,1)$ 成分が $ic_y$、$c_z\sigma_z$ は対角成分が $c_z$ と $-c_z$ です。成分ごとに足すと、次のとおりです。

$$c_0I+c_x\sigma_x+c_y\sigma_y+c_z\sigma_z=\begin{pmatrix}c_0+c_z&c_x-ic_y\\c_x+ic_y&c_0-c_z\end{pmatrix}$$

手順 2：手順 1 の行列が $M$ に等しくなる条件を、成分ごとに書きます。

$$c_0+c_z=M_{11},\qquad c_0-c_z=M_{22},\qquad c_x-ic_y=M_{12},\qquad c_x+ic_y=M_{21}$$

対角成分の2本を足すと $2c_0=M_{11}+M_{22}$、1本目から2本目を引くと $2c_z=M_{11}-M_{22}$ です。非対角成分の2本を足すと $2c_x=M_{12}+M_{21}$、4本目から3本目を引くと $2ic_y=M_{21}-M_{12}$ です。最後の式の両辺を $2i$ で割り、$\frac1i=-i$ を使うと、$c_y=\frac{-i\,(M_{21}-M_{12})}2=\frac{i\,(M_{12}-M_{21})}2$ です。4つの係数をまとめると、次のとおりです。

$$c_0=\frac{M_{11}+M_{22}}2,\qquad c_x=\frac{M_{12}+M_{21}}2,\qquad c_y=\frac{i\,(M_{12}-M_{21})}2,\qquad c_z=\frac{M_{11}-M_{22}}2$$

「直交から、線形独立が出る」の段落で、$M$ は、4つの行列の組み合わせとして書けることを示しました。そのときの係数 $c_0,c_x,c_y,c_z$ について、$c_0I+c_x\sigma_x+c_y\sigma_y+c_z\sigma_z$ は $M$ に等しいので、手順 2 の4本の方程式が成り立ちます。この方程式の解は、上の1組だけなので、係数は、この値に等しくなります。したがって、次の式が成り立ちます。

$$M=c_0I+c_x\sigma_x+c_y\sigma_y+c_z\sigma_z\tag{A-25}$$

手順 3：次に、4つの係数が、トレースで書けることを示します。(A-22) を、$e_j\to\operatorname{vec}(P_j)$、$v\to\operatorname{vec}(M)$ として使います。$M=\sum_kc_kP_k$（(A-25)）の両辺で、$P_j$ との内積（積のトレース）をとると、直交性 (A-24) から、$c_j$ だけが残ります。

$j,k\in\{0,x,y,z\}$ とします。$P_j$ はエルミート行列（$P_j^\dagger=P_j$）なので、(A-23) から、$P_j$ と任意の行列 $B$ の内積は、次のように、トレースで書けます。

$$\langle P_j,B\rangle=\operatorname{tr}(P_j^\dagger B)=\operatorname{tr}(P_jB)$$

(A-25) の両辺と、$P_j$ との内積を、計算します。内積は、$\operatorname{vec}(P_j)^\dagger$ と、行列をベクトルに直したものの積なので、第2の行列については、和と定数倍を外に出せます。したがって、次の式が成り立ちます。

$$\langle P_j,M\rangle=\Big\langle P_j,\sum_kc_kP_k\Big\rangle=\sum_kc_k\langle P_j,P_k\rangle=\sum_kc_k\operatorname{tr}(P_jP_k)=\sum_kc_k\cdot2\delta_{jk}=2c_j$$

等号の根拠は、左から順に、次のとおりです。(A-25)、内積が第2の行列について線形であること、$\langle P_j,B\rangle=\operatorname{tr}(P_jB)$ に $B=P_k$ を入れること、直交性 (A-24)、$\delta_{jk}$ が $k=j$ の項だけを残すこと、です。

左辺も、$\langle P_j,B\rangle=\operatorname{tr}(P_jB)$ に $B=M$ を入れると、$\langle P_j,M\rangle=\operatorname{tr}(P_jM)$ です。したがって、次の式が成り立ちます。

$$\operatorname{tr}(P_jM)=2c_j\tag{A-26}$$

これは、(A-22) で、分母 $e_j^\dagger e_j$ が $\langle P_j,P_j\rangle=\operatorname{tr}(P_jP_j)=2$ になった場合です。$c_j=\frac{\langle P_j,M\rangle}{2}$ です。

$P_0=I$ のとき $\operatorname{tr}(M)=2c_0$、$P_j=\sigma_j$ のとき $\operatorname{tr}(\sigma_jM)=2c_j$ です。

手順 4：(A-26) から、$c_0=\frac12\operatorname{tr}(M)$、$c_j=\frac12\operatorname{tr}(\sigma_jM)$ です。この4つの式を、(A-25) に代入すると、主張の式になります。

$$M=c_0I+c_x\sigma_x+c_y\sigma_y+c_z\sigma_z\qquad(\text{A-25：再掲})$$

以上で、補足の冒頭の主張（パウリ展開）が、導けました。主張は、任意の $M\in\mathbb C^{2\times2}$ について成り立ちます。

**展開の使い方**：一般形（$d=2$）の冒頭で、$X,Y\in\mathbb C^{2\times2}$ の差を、$D=X-Y$ と置きました。$D\in\mathbb C^{2\times2}$ なので、主張の式の $M$ に、$D$ を入れられます。

$$
D=\tfrac12\operatorname{tr}(D)\,I+\sum_{j\in\{x,y,z\}}\tfrac12\operatorname{tr}(\sigma_jD)\,\sigma_j\qquad(\text{パウリ展開：再掲、}M=D)
$$

(A-20) の仮定は、すべてのエルミート行列 $A$ で、$\operatorname{tr}(XA)=\operatorname{tr}(YA)$ が成り立つことでした。$D=X-Y$ を置いたときに述べたとおり、これは、すべての $A$ で $\operatorname{tr}(DA)=0$ が成り立つことと同じです。

$I,\sigma_x,\sigma_y,\sigma_z$ は、どれもエルミート行列なので、これらも $A$ に選べます。$A=I$ では、次のとおりです。

$$\operatorname{tr}(D)=0$$

$A=\sigma_j$ では、$\operatorname{tr}(D\sigma_j)=0$ です。トレースの巡回性 (A-16) から、次の式が成り立ちます。

$$\operatorname{tr}(\sigma_jD)=\operatorname{tr}(D\sigma_j)=0$$

展開の4つの係数 $\frac12\operatorname{tr}(D)$、$\frac12\operatorname{tr}(\sigma_jD)$ は、すべて $0$ なので、$D=0$、つまり $X=Y$ です。

先に選んだ4つの $A$、(1)〜(4) は、$\operatorname{diag}(1,0)=\frac12(I+\sigma_z)$、$\operatorname{diag}(0,1)=\frac12(I-\sigma_z)$、$\sigma_x$、$-\sigma_y$ で、同じベクトル空間 $\mathbb C^{2\times2}$ の、別の基底です。(3) が $\sigma_x$ に等しいのは、このためです。

---

ここまでの流れを、まとめます。結果を記録しない場合の状態は、クラウス表現の $K_m$ と、測定前の密度行列 $\rho$ を使って、次の行列 $X$ で表せました。

$$X=\sum_mK_m\rho K_m^\dagger\qquad(\text{A-19：再掲})$$

この $X$ は、すべての観測量 $A$ の期待値を $\operatorname{tr}(XA)$ として再現する、ただ1つの行列でした（(A-20)）。一般形（$d=2$）では、$X$ と異なる行列 $Y$ が、少なくとも1つの $A$ で、期待値が一致しないことを、成分で確かめました。補足では、パウリ行列の展開を導き、同じことを、$I,\sigma_x,\sigma_y,\sigma_z$ の4つの $A$ で示しました。

次の数値例では、具体的な $\rho$ と $K_m$ で、$X$ を計算し、測定前の $\rho$（$=Y$）と比べます。

**数値例**：この一般形を、具体的な $X,Y$ で確かめます。これまでの例とは別の値を使います。

測定前の状態と、測定演算子を、次のようにします。

$$
|\Phi\rangle=\frac15\begin{pmatrix}3\\4\end{pmatrix},\qquad K_0=\begin{pmatrix}1&0\\0&\tfrac12\end{pmatrix},\qquad K_1=\begin{pmatrix}0&0\\0&\tfrac{\sqrt3}{2}\end{pmatrix}
$$

$\langle\Phi|\Phi\rangle=\frac{9+16}{25}=1$ です。(A-6) $\sum_mK_m^\dagger K_m=I$ も、成り立ちます。

$$
K_0^\dagger K_0+K_1^\dagger K_1=\begin{pmatrix}1&0\\0&\tfrac14\end{pmatrix}+\begin{pmatrix}0&0\\0&\tfrac34\end{pmatrix}=I
$$

この $K_0,K_1$ は、$|0\rangle$ を必ず結果 $0$ にし、$|1\rangle$ を確率 $\frac14$ で結果 $0$、確率 $\frac34$ で結果 $1$ にする測定です（$\|K_0|1\rangle\|^2=\frac14$、$\|K_1|1\rangle\|^2=\frac34$）。

密度行列は、次のとおりです。

$$
\rho=|\Phi\rangle\langle\Phi|=\frac1{25}\begin{pmatrix}9&12\\12&16\end{pmatrix}
$$

$K_0,K_1$ は対角行列です。$K=\operatorname{diag}(s_1,s_2)$（$s_1,s_2$ は実数）とすると、$K\rho$ は $\rho$ の第 $j$ 行を $s_j$ 倍した行列で、$\rho K^\dagger$（$K^\dagger=K$）は $\rho$ の第 $k$ 列を $s_k$ 倍した行列です。したがって、$K\rho K^\dagger$ の $(j,k)$ 成分は、次のとおりです。

$$
(K\rho K^\dagger)_{jk}=s_j\,\rho_{jk}\,s_k
$$

$(j,k)=(1,1),(1,2),(2,1),(2,2)$ を、上の式に入れると、成分ごとに、かかる係数が違います。$(1,1)$ 成分は $s_1s_1=s_1^2$、$(1,2)$ 成分と $(2,1)$ 成分は $s_1s_2$、$(2,2)$ 成分は $s_2s_2=s_2^2$ です。

$$
K\rho K^\dagger=\begin{pmatrix}s_1^2\,\rho_{11}&s_1s_2\,\rho_{12}\\s_1s_2\,\rho_{21}&s_2^2\,\rho_{22}\end{pmatrix}
$$

$K_0$ では $(s_1,s_2)=(1,\tfrac12)$ なので、係数は $s_1^2=1$、$s_1s_2=\frac12$、$s_2^2=\frac14$ です。$\rho=\frac1{25}\begin{pmatrix}9&12\\12&16\end{pmatrix}$ の各成分にかけます。

$$
K_0\rho K_0^\dagger=\frac1{25}\begin{pmatrix}1\cdot9&\frac12\cdot12\\\frac12\cdot12&\frac14\cdot16\end{pmatrix}=\frac1{25}\begin{pmatrix}9&6\\6&4\end{pmatrix}
$$

$K_1$ では $(s_1,s_2)=(0,\tfrac{\sqrt3}{2})$ なので、係数は $s_1^2=0$、$s_1s_2=0$、$s_2^2=\frac34$ です。

$$
K_1\rho K_1^\dagger=\frac1{25}\begin{pmatrix}0\cdot9&0\cdot12\\0\cdot12&\frac34\cdot16\end{pmatrix}=\frac1{25}\begin{pmatrix}0&0\\0&12\end{pmatrix}
$$

和を、成分ごとにとると、(A-19) の行列 $X$ が得られます。$(1,1)$ 成分は $9+0=9$、$(1,2)$ 成分と $(2,1)$ 成分は $6+0=6$、$(2,2)$ 成分は $4+12=16$ です（$\frac1{25}$ は共通）。

$$
X=K_0\rho K_0^\dagger+K_1\rho K_1^\dagger=\frac1{25}\begin{pmatrix}9&6\\6&16\end{pmatrix}
$$

$X$ と異なる行列として、測定の影響を無視して、測定前の密度行列 $\rho$ をそのまま使う場合を考えます。(A-20) の $Y$ に、$\rho$ を入れます。

$$
Y=\rho=\frac1{25}\begin{pmatrix}9&12\\12&16\end{pmatrix}
$$

一般形の $D=X-Y$ を、成分ごとに計算します。$(1,1)$ 成分は $9-9=0$、$(1,2)$ 成分と $(2,1)$ 成分は $6-12=-6$、$(2,2)$ 成分は $16-16=0$ です（$\frac1{25}$ は共通）。

$$
D=X-Y=\frac1{25}\begin{pmatrix}0&-6\\-6&0\end{pmatrix}
$$

一般形（$d=2$）で選んだ4つの $A$、(1)〜(4) で、$\operatorname{tr}(DA)$ を計算します。一般形で求めた $\operatorname{tr}(DA)$ の式に、この $D$ の成分 $D_{11}=D_{22}=0$、$D_{12}=D_{21}=-\frac6{25}$ を入れます。

| | $A$ | $\operatorname{tr}(DA)$（一般形） | この $D$ での値 |
|---|---|---|---|
| (1) | $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | $D_{11}$ | $0$ |
| (2) | $\begin{pmatrix}0&0\\0&1\end{pmatrix}$ | $D_{22}$ | $0$ |
| (3) | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | $D_{12}+D_{21}$ | $-\frac6{25}-\frac6{25}=-\frac{12}{25}$ |
| (4) | $\begin{pmatrix}0&i\\-i&0\end{pmatrix}$ | $i\,(D_{21}-D_{12})$ | $i\big(-\frac6{25}+\frac6{25}\big)=0$ |

(3) だけが $0$ ではありません。したがって、(3) の $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ だけで、期待値が一致しません。ほかの3つの $A$ では、期待値が一致します。

**パウリ展開で見る**：補足の展開の式（$M=D$）の4つの係数を、成分で求めます。パウリ行列の定義から、トレースは、次のとおりです。

$$\operatorname{tr}(D)=D_{11}+D_{22},\quad\operatorname{tr}(\sigma_xD)=D_{12}+D_{21},\quad\operatorname{tr}(\sigma_yD)=i\,(D_{12}-D_{21}),\quad\operatorname{tr}(\sigma_zD)=D_{11}-D_{22}$$

この $D$ の成分（$D_{11}=D_{22}=0$、$D_{12}=D_{21}=-\frac6{25}$）を入れて、$\frac12$ をかけます。

$$
\begin{aligned}
\tfrac12\operatorname{tr}(D)&=\tfrac12(0+0)=0\\
\tfrac12\operatorname{tr}(\sigma_xD)&=\tfrac12\Big(-\tfrac6{25}-\tfrac6{25}\Big)=-\tfrac6{25}\\
\tfrac12\operatorname{tr}(\sigma_yD)&=\tfrac12\,i\Big(-\tfrac6{25}+\tfrac6{25}\Big)=0\\
\tfrac12\operatorname{tr}(\sigma_zD)&=\tfrac12(0-0)=0
\end{aligned}
$$

これらを、展開の式（$M=D$）に入れると、$\sigma_x$ の項だけが残ります。

$$D=0\cdot I-\tfrac6{25}\sigma_x+0\cdot\sigma_y+0\cdot\sigma_z=-\tfrac6{25}\sigma_x$$

$\sigma_x$ の係数だけが $0$ でないので、選んだ4つの $A$ のうち、期待値が一致しないのは、(3) の $A=\sigma_x$ だけです。

![数値例の X と Y のパウリ展開の係数](figures/mp12_pauli_coefficients.png)

*数値例の $X$（測定後、結果を記録しない）と $Y=\rho$（測定前）を、$I,\sigma_x,\sigma_y,\sigma_z$ で展開したときの係数 $c_j=\frac12\operatorname{tr}(P_jM)$ です。$I$、$\sigma_y$、$\sigma_z$ の係数は等しく、$\sigma_x$ の係数だけが、$X$ で $\frac6{25}$、$Y$ で $\frac{12}{25}$ と違います。差 $D=X-Y$ は、$-\frac6{25}\sigma_x$ です。図を描くときに、$X,Y$ の値、4つの係数、係数から元の行列に戻ること、$D=-\frac6{25}\sigma_x$ を、行列から計算して確かめています。*

ここまでで、数値例の $X$ と $Y$ の差 $D$ を、成分とパウリ展開の2通りで求めました。選んだ4つの $A$ のうち、期待値が一致しないのは、(3) の $A=\sigma_x$ だけです。次に、具体的な $A$ で、$\operatorname{tr}(XA)$ と $\operatorname{tr}(YA)$ の値を計算します。$A=\sigma_x$ では違い、ほかの $A$（たとえば $\sigma_z$）では等しいことを、数で確かめます。そのあとで、$\operatorname{tr}(XA)$ が、(A-8) から直接求めた期待値と一致することを確かめ、$X$ が、結果を記録しない場合の状態であることを確認します。

次の計算で使う $X$ と $Y$ を、再掲します。$X$ は、結果を記録しない場合の状態 $\sum_mK_m\rho K_m^\dagger$（(A-19)）、$Y=\rho$ は、測定前の状態です。

$$X=\frac1{25}\begin{pmatrix}9&6\\6&16\end{pmatrix},\qquad Y=\rho=\frac1{25}\begin{pmatrix}9&12\\12&16\end{pmatrix}$$

$A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ では、一般形の $\operatorname{tr}(MA)=M_{11}A_{11}+M_{22}A_{22}+M_{21}A_{12}+M_{12}A_{12}^\ast$ に、$A_{11}=A_{22}=0$、$A_{12}=1$ を入れて、$\operatorname{tr}(MA)=M_{12}+M_{21}$ です（$M=X,Y$）。

$$
\operatorname{tr}(X A)=X_{12}+X_{21}=\frac{6+6}{25}=\frac{12}{25},\qquad\operatorname{tr}(Y A)=Y_{12}+Y_{21}=\frac{12+12}{25}=\frac{24}{25}\qquad\Big(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\Big)
$$

たとえば、$A=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ では、$A_{11}=1$、$A_{22}=-1$ なので、$\operatorname{tr}(DA)=D_{11}-D_{22}=0$ で、$X$ と $Y$ の期待値は等しくなります。同じ式から、$\operatorname{tr}(MA)=M_{11}-M_{22}$ です。

$$
\operatorname{tr}(X A)=X_{11}-X_{22}=\operatorname{tr}(Y A)=Y_{11}-Y_{22}=\frac{9-16}{25}=-\frac7{25}\qquad\Big(A=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\Big)
$$

このように、期待値が一致する $A$ もあります。$X\neq Y$ を言うには、一致しない $A$ が1つあれば足ります。

結果を記録しない場合の、$A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ の期待値 $\langle A\rangle$ を、(A-8) から直接求めて、$\operatorname{tr}(XA)$ と比べます。

$$
\langle A\rangle=\sum_{m:P(m)>0}P(m)\langle\Phi_m|A|\Phi_m\rangle\qquad(\text{A-8：再掲})
$$

ここで、各記号は次のとおりです。

- $P(m)$：結果 $m$ が出る確率
- $|\Phi_m\rangle$：結果 $m$ が出たあとの状態ベクトル
- $A$：観測量

数値例の、測定前の状態と、測定演算子を、再掲します。

$$|\Phi\rangle=\frac15\begin{pmatrix}3\\4\end{pmatrix},\qquad K_0=\begin{pmatrix}1&0\\0&\tfrac12\end{pmatrix},\qquad K_1=\begin{pmatrix}0&0\\0&\tfrac{\sqrt3}{2}\end{pmatrix}$$

結果 $0$ から計算します。$K_0|\Phi\rangle$ は、次のとおりです。

$$
K_0|\Phi\rangle=\begin{pmatrix}1&0\\0&\tfrac12\end{pmatrix}\frac15\begin{pmatrix}3\\4\end{pmatrix}=\frac15\begin{pmatrix}1\cdot3\\\tfrac12\cdot4\end{pmatrix}=\frac15\begin{pmatrix}3\\2\end{pmatrix}
$$

確率は $P(0)=\|K_0|\Phi\rangle\|^2$ です。

$$
P(0)=\frac1{25}(3^2+2^2)=\frac{13}{25}
$$

測定後の状態ベクトルは、$|\Phi_0\rangle=K_0|\Phi\rangle/\sqrt{P(0)}$ です。

$$
|\Phi_0\rangle=\frac1{\sqrt{13}}\begin{pmatrix}3\\2\end{pmatrix}
$$

この状態での $A$ の期待値を求めます。$A\begin{pmatrix}3\\2\end{pmatrix}$ は、成分を入れ替えて $\begin{pmatrix}2\\3\end{pmatrix}$ です。

$$
\langle\Phi_0|A|\Phi_0\rangle=\frac1{13}\begin{pmatrix}3&2\end{pmatrix}\begin{pmatrix}2\\3\end{pmatrix}=\frac{3\cdot2+2\cdot3}{13}=\frac{12}{13}
$$

次に、結果 $1$ です。$K_1|\Phi\rangle$ は、次のとおりです。

$$
K_1|\Phi\rangle=\begin{pmatrix}0&0\\0&\tfrac{\sqrt3}{2}\end{pmatrix}\frac15\begin{pmatrix}3\\4\end{pmatrix}=\frac15\begin{pmatrix}0\\\tfrac{\sqrt3}{2}\cdot4\end{pmatrix}=\frac{2\sqrt3}{5}\begin{pmatrix}0\\1\end{pmatrix}
$$

$|1\rangle$ の定数倍（ノルム $\frac{2\sqrt3}{5}$）なので、ノルムが $1$ になるように規格化すると $|\Phi_1\rangle=|1\rangle$ です。確率は、$P(0)+P(1)=1$ から求められます。

$$
P(1)=1-\frac{13}{25}=\frac{12}{25}
$$

この状態での $A$ の期待値は、$\langle1|A|1\rangle=A_{22}=0$ です。

$$
\langle\Phi_1|A|\Phi_1\rangle=0
$$

(A-8) に代入します。

$$
\langle A\rangle=\frac{13}{25}\cdot\frac{12}{13}+\frac{12}{25}\cdot0=\frac{12}{25}
$$

直接計算した期待値 $\langle A\rangle=\frac{12}{25}$ は、先に求めた $\operatorname{tr}(XA)=\frac{12}{25}$ と一致し、$\operatorname{tr}(YA)=\frac{24}{25}$ とは一致しません。したがって、結果を記録しない場合の期待値を再現するのは、$Y=\rho$ ではなく、$X$ です。

**測定演算子の具体例**：測定演算子の組 $\{K_m\}$ は、観測量 $A$（$A=A^\dagger$）とは別のものです。観測量は、測る量を表す行列です。$\{K_m\}$ は、結果 $m$ が出る確率と、出たあとの状態を決める行列の組です。条件は、A-5-1 の冒頭の (A-6) でした。

$$\sum_mK_m^\dagger K_m=I\qquad(\text{A-6：再掲})$$

射影測定は、各 $K_m$ が射影演算子（$K_m^2=K_m=K_m^\dagger$）という、強い条件を満たす場合です。測定演算子は、射影演算子という条件をゆるめて、(A-6) だけを求めたものです。射影演算子の組の例と、射影演算子でない組の例を、1つずつ挙げます。

射影測定では、$K_m$ は射影演算子です（入力レジスタを測る場合は $K_m=M_x$）。1量子ビットを基底 $\{|0\rangle,|1\rangle\}$ で測るなら、$M_x$ の代わりに $|x\rangle\langle x|$ そのものを使って、次のとおりです。

$$
K_0=|0\rangle\langle0|,\qquad K_1=|1\rangle\langle1|
$$

これらは、$K_m^2=K_m=K_m^\dagger$ を満たす射影演算子です。また、$K_0^\dagger K_0+K_1^\dagger K_1=|0\rangle\langle0|+|1\rangle\langle1|=I$（(A-14)：$\sum_j|j\rangle\langle j|=I$）なので、(A-6) も満たします。

直前の数値例の測定演算子は、次の2つです。

$$
K_0=\begin{pmatrix}1&0\\0&\tfrac12\end{pmatrix},\qquad K_1=\begin{pmatrix}0&0\\0&\tfrac{\sqrt3}{2}\end{pmatrix}
$$

これらは射影演算子ではありません（$K_0^2=\operatorname{diag}(1,\tfrac14)\neq K_0$、$K_1^2=\operatorname{diag}(0,\tfrac34)\neq K_1$）が、(A-6) を満たします。$K_0,K_1$ は実数の対角行列なので $K_m^\dagger=K_m$ で、次のとおりです。

$$K_0^\dagger K_0+K_1^\dagger K_1=\operatorname{diag}(1,\tfrac14)+\operatorname{diag}(0,\tfrac34)=I$$

したがって、測定演算子です。

---

次に、結果を記録しない場合の状態の行列 $X=\sum_mK_m\rho K_m^\dagger$（(A-19)）の各項 $K_m\rho K_m^\dagger$ と、結果 $m$ が出たときの状態との関係を確かめます。(A-7) は、次の式でした。

$$P(m)=\|K_m\Phi\|^2,\qquad|\Phi_m\rangle=\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}\qquad(\text{A-7：再掲})$$

$P(m)>0$ の結果 $m$ では、$|\Phi_m\rangle$ の式の両辺に $\sqrt{P(m)}$ を掛けて、$K_m|\Phi\rangle=\sqrt{P(m)}\,|\Phi_m\rangle$ です。この式と、$\rho=|\Phi\rangle\langle\Phi|$ を使い、各項 $K_m\rho K_m^\dagger$ を、測定後の状態ベクトル $|\Phi_m\rangle$ と確率 $P(m)$ で書き表します。

$$
K_m\rho K_m^\dagger=K_m|\Phi\rangle\langle\Phi|K_m^\dagger
$$

共役転置 $\big(K_m|\Phi\rangle\big)^\dagger=\langle\Phi|K_m^\dagger$ を使うと、2つの括弧の積になります。

$$
K_m\rho K_m^\dagger=\big(K_m|\Phi\rangle\big)\big(K_m|\Phi\rangle\big)^\dagger
$$

$K_m|\Phi\rangle=\sqrt{P(m)}\,|\Phi_m\rangle$ を代入します。$\sqrt{P(m)}$ は実数なので、共役転置で変わりません。

$$
K_m\rho K_m^\dagger=\sqrt{P(m)}\,|\Phi_m\rangle\;\sqrt{P(m)}\,\langle\Phi_m|=P(m)\,|\Phi_m\rangle\langle\Phi_m|\tag{A-27}
$$

ここまでは、$P(m)>0$ の結果についてでした。$P(m)=0$ の結果では、$\|K_m\Phi\|^2=0$ から $K_m|\Phi\rangle=0$ で、$K_m\rho K_m^\dagger=0$ です。$P(m)=0$ のとき、$|\Phi_m\rangle$ は定まりません。従って、条件付き状態を使う左辺は正の確率の項だけを足します。右辺の規格化前の行列は零の項も含めて足せます。

したがって、次の等式が成り立ちます。

$$
\sum_{m:P(m)>0}P(m)\,|\Phi_m\rangle\langle\Phi_m|=\sum_mK_m\rho K_m^\dagger\tag{A-28}
$$

---

<!-- 出典（アンサンブル）：Preskill, Lecture Notes for Physics 219, Chapter 2 §2.3, 式 (2.69) の直後（「ρ を、状態 |a> が確率 p_a で現れる、純粋状態のアンサンブルを表すものと解釈できる」）。Wikipedia "Density matrix"（確率 p_j で用意された純粋状態 |ψ_j> の集まり、ρ = Σ_j p_j |ψ_j><ψ_j|）。Nielsen & Chuang の Theorem 2.5 に、アンサンブルとその密度演算子の対応がある（二次資料による引用で確認。本文は未確認）。 -->
ここまでで、結果を記録しない場合の状態 $X=\sum_mK_m\rho K_m^\dagger$ は、結果 $m$ ごとの状態 $|\Phi_m\rangle$ を、確率 $P(m)$ で混ぜ合わせた行列 $\sum_{m:P(m)>0}P(m)\,|\Phi_m\rangle\langle\Phi_m|$ に等しいことが分かりました（(A-28)）。このように、状態に確率を割り当てて混ぜ合わせたもの（状態が1つだけの場合も含みます）を、**アンサンブル**と呼びます。次に、アンサンブルを一般の形で考え、その状態を行列（密度行列）で表します。そのあとで、純粋状態と混合状態の区別を述べ、この状態 $X$ が、そのどちらになるかを調べます。

<!-- 出典（密度行列の一般の定義）：Preskill, Ph219, Ch.2 §2.3, 式 (2.56)、(2.62)、(2.69)（すべての観測量 M で <M> = tr(Mρ)。ρ は自己共役、半正定値、トレース 1）。Wikipedia "Density matrix"（<A> = tr(ρA)、半正定値・自己共役・トレース 1）。 -->
一般の形では、アンサンブルの混ぜる $j$ 番目の状態を、規格化された状態ベクトル $|\psi_j\rangle$ とし、その状態にある確率を $p_j$ とします（$p_j\ge0$、$\sum_jp_j=1$）。
ここで、密度行列のそもそもの定義に戻ります。それは、「すべての観測量 $A$（$A=A^\dagger$）の期待値を $\operatorname{tr}(\rho A)$ として再現する行列 $\rho$」というものでした。この条件を満たす行列は、(A-20) から、1つだけです。アンサンブルでも、この定義に従って密度行列を導出します。

アンサンブルでは、確率 $p_j$ で状態 $|\psi_j\rangle$ にあるので、アンサンブルでの $A$ の期待値 $\langle A\rangle$ は、各状態での期待値の、確率 $p_j$ での平均です。(A-8) は、次の式でした。

$$
\langle A\rangle=\sum_{m:P(m)>0}P(m)\,\langle\Phi_m|A|\Phi_m\rangle\qquad(\text{A-8：再掲})
$$

$m\to j$、$P(m)\to p_j$、$|\Phi_m\rangle\to|\psi_j\rangle$ とすると、次の式です。

$$
\langle A\rangle=\sum_jp_j\,\langle\psi_j|A|\psi_j\rangle
$$

各項に (A-15) を使います。(A-15) は、任意の $|\varphi\rangle\in\mathbb C^d$ と $B\in\mathbb C^{d\times d}$ について、次の式でした。

$$
\langle\varphi|B|\varphi\rangle=\operatorname{tr}\big(|\varphi\rangle\langle\varphi|\,B\big)\qquad(\text{A-15：再掲})
$$

$|\varphi\rangle=|\psi_j\rangle$、$B=A$ として、各項を直します。

$$
\langle A\rangle=\sum_jp_j\operatorname{tr}\big(|\psi_j\rangle\langle\psi_j|\,A\big)
$$

トレースの線形性 $\operatorname{tr}(aX+bY)=a\operatorname{tr}X+b\operatorname{tr}Y$ で、確率 $p_j$ と和を、トレースの中に入れます。トレースの中では、行列の積の分配法則 $\sum_jp_j\big(X_jA\big)=\big(\sum_jp_jX_j\big)A$（$X_j=|\psi_j\rangle\langle\psi_j|$）で、共通の $A$ を右にくくり出します。

$$
\langle A\rangle=\operatorname{tr}\Big(\Big[\sum_jp_j\,|\psi_j\rangle\langle\psi_j|\Big]A\Big)
$$

したがって、アンサンブルの密度行列は、各状態の密度行列 $|\psi_j\rangle\langle\psi_j|$ に、確率 $p_j$ を掛けて足した、次の行列です。これを $\rho_{\mathrm{ens}}$ と書きます。

$$
\rho_{\mathrm{ens}}=\sum_jp_j\,|\psi_j\rangle\langle\psi_j|\tag{A-29}
$$

(A-28) の左辺 $\sum_{m:P(m)>0}P(m)\,|\Phi_m\rangle\langle\Phi_m|$ は、この形です。添字 $j$ が結果 $m$、重み $p_j$ が確率 $P(m)$、状態 $|\psi_j\rangle$ が測定後の状態 $|\Phi_m\rangle$ にあたります（$P(m)\ge0$ で、$\sum_mP(m)=1$ は (A-6) から出ます。$P(m)=0$ の結果は $|\Phi_m\rangle$ が定まらないので、左辺の和から除いています）。

<!-- 出典（純粋状態）：Preskill, Ph219, Ch.2 §2.3, 式 (2.67) の後（「状態が ray なら純粋。そのとき ρ = |ψ><ψ|、ρ^2 = ρ」）。Wikipedia "Density matrix"（純粋状態：他の状態の確率的な混合として書けない状態）。 -->
**純粋状態**は、測定前の $|\Phi\rangle$ のように、状態ベクトル $|\psi\rangle$ で記述できる状態です。その密度行列を $\rho_{\mathrm{pure}}$ と書くと、次の形になります。

$$
\rho_{\mathrm{pure}}=|\psi\rangle\langle\psi|\tag{A-30}
$$

<!-- 出典（混合状態）：Preskill, Ph219, Ch.2 §2.3, 式 (2.67) の後（「純粋でなければ混合。純粋でない状態では、和の項が 2 つ以上あり、ρ^2 ≠ ρ」）。Wikipedia "Density matrix"（混合状態は、確率的な混合として書ける状態）。 -->
アンサンブルの密度行列 $\rho_{\mathrm{ens}}$（(A-29)）は、アンサンブル $\{p_j,|\psi_j\rangle\}$ を決めるごとに決まる行列で、(A-29) の形に書ける行列の全体には、純粋状態と混合状態の両方が含まれます。

$\rho_{\mathrm{ens}}$ のうち、ある状態ベクトル $|\psi\rangle$ の $\rho_{\mathrm{pure}}=|\psi\rangle\langle\psi|$ と等しいものが、純粋状態です。たとえば、混ぜる状態が1つだけ（ある $j$ で $p_j=1$、ほかは $p_j=0$）の場合や、混ぜる状態がすべて同じ状態の場合は、$\rho_{\mathrm{ens}}=|\psi_j\rangle\langle\psi_j|$ になるので、純粋状態です。

$\rho_{\mathrm{ens}}$ のうち、どんな状態ベクトル $|\psi\rangle$ の $\rho_{\mathrm{pure}}$ とも等しくないものを、混合状態と呼びます。混合状態は、状態ベクトルでは記述できません。等しくないかどうかは、状態ベクトルで記述できない例（$|+\rangle$ を測って結果を記録しない場合）で、具体的な行列について確かめます。

<a id="A-5-1-5"></a>

#### A-5-1-5. 純粋状態と混合状態を階数で比べる

**純粋状態・アンサンブル・混合状態の違い**：ここまでに出てきた3つの語は、指すものの種類が違います。違いを、次の表と図にまとめます。

| 語 | 何を指すか | 書き方 | 密度行列 |
|---|---|---|---|
| 純粋状態 | 状態ベクトルで記述できる状態 | $\lvert\psi\rangle$ | $\rho_{\mathrm{pure}}=\lvert\psi\rangle\langle\psi\rvert$（(A-30)） |
| アンサンブル | 確率 $p_j$ で状態 $\lvert\psi_j\rangle$ を用意する、という混ぜ合わせ（純粋になる場合を含む） | $\{p_j,\ \lvert\psi_j\rangle\}$ | $\rho_{\mathrm{ens}}=\sum_jp_j\lvert\psi_j\rangle\langle\psi_j\rvert$（(A-29)） |
| 混合状態 | アンサンブルの密度行列 $\rho_{\mathrm{ens}}$ が、どんな $\rho_{\mathrm{pure}}$ とも等しくない状態（状態ベクトルでは記述できない） | 密度行列で書く | $\rho_{\mathrm{ens}}$（(A-29) の形で、$\rho_{\mathrm{pure}}$ の形にならないもの） |

![アンサンブル、密度行列、純粋状態、混合状態の関係](figures/mp13_ensemble_pure_mixed.png)

*アンサンブル $\{p_j,|\psi_j\rangle\}$ から、(A-29) で密度行列 $\rho_{\mathrm{ens}}$ が決まります。$\rho_{\mathrm{ens}}$ が、ある $\rho_{\mathrm{pure}}=|\psi\rangle\langle\psi|$ と等しければ純粋状態、どんな $\rho_{\mathrm{pure}}$ とも等しくなければ混合状態です。混ぜる状態が1つだけ（$p_j=1$）の場合や、すべて同じ状態の場合は、純粋状態になります。図を描くときに、混ぜる状態が1つだけのアンサンブルの密度行列が、$|\psi\rangle\langle\psi|$ の形になることを、行列から計算して確かめています。*

(A-29)、(A-30) と表 1 の定義を使って、結果を記録しない場合の状態 $X=\sum_mK_m\rho K_m^\dagger$ は、純粋状態でしょうか、混合状態でしょうか。答えは場合によります。

状態ベクトルで記述できる例を挙げます。測定前の状態と測定演算子を、次のようにします。

$$
|\Phi\rangle=|0\rangle,\qquad K_0=|0\rangle\langle0|,\qquad K_1=|1\rangle\langle1|
$$

このとき $\rho=|0\rangle\langle0|$ で、$K_1|0\rangle=|1\rangle\langle1|0\rangle=0$ なので、$K_1\rho K_1^\dagger=0$ です。$K_0|0\rangle=|0\rangle\langle0|0\rangle=|0\rangle$ なので、(A-27) の前半の形から、次のとおりです。

$$
\sum_mK_m\rho K_m^\dagger=K_0\rho K_0^\dagger=\big(K_0|0\rangle\big)\big(K_0|0\rangle\big)^\dagger=|0\rangle\langle0|
$$

で、状態ベクトル $|0\rangle$ の純粋状態です。(A-28) の形で見ると、$P(0)=\|K_0|0\rangle\|^2=1$、$P(1)=\|K_1|0\rangle\|^2=0$ なので、混ぜる状態が $|\Phi_0\rangle=|0\rangle$ の1つだけの場合です（$P(1)=0$ なので左辺には $m=1$ の項がありません）。

**$\pm$ 基底の復習**：次の例では、状態 $|+\rangle$ を使います。そこで、付録A-5-1 の初めの例（(A-8) の後）で定義した、次の状態を復習します。

$$
|\pm\rangle=\frac1{\sqrt2}\big(|0\rangle\pm|1\rangle\big)
$$

$|+\rangle$ と $|-\rangle$ は、$|0\rangle$ と $|1\rangle$ の**重ね合わせ**です。アダマールゲート

$$
H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}
$$

は、$|0\rangle=(1,0)^T$ に掛けると第1列を、$|1\rangle=(0,1)^T$ に掛けると第2列を取り出すので、$|0\rangle,|1\rangle$ を $|\pm\rangle$ に移します。

$$
H|0\rangle=\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}=|+\rangle,\qquad H|1\rangle=\frac1{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix}=|-\rangle
$$

$\pm$ 基底 $\{|+\rangle,|-\rangle\}$ は、**アダマール基底**とも呼ばれます。パウリ行列 $\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ は成分を入れ替えるので、$\sigma_x|+\rangle=|+\rangle$、$\sigma_x|-\rangle=-|-\rangle$ で、$|\pm\rangle$ は $\sigma_x$ の固有値 $\pm1$ の固有状態です。$|\pm\rangle$ は正規直交で、

$$
\langle+|+\rangle=\frac12(1+1)=1,\qquad\langle+|-\rangle=\frac12(1-1)=0
$$

です。

状態ベクトルで記述できない例を挙げます。測定前の状態と測定演算子を、次のようにします。測定演算子は、先の例と同じです。

$$
|\Phi\rangle=|+\rangle,\qquad\rho=|+\rangle\langle+|,\qquad K_0=|0\rangle\langle0|,\qquad K_1=|1\rangle\langle1|
$$

測定前の $|+\rangle$ は、重ね合わせですが、状態ベクトルで書けるので、純粋状態です。次に確かめるのは、測定前の状態 $|+\rangle$ から作った、結果を記録しない場合の状態 $X$ が、どんな状態ベクトル $|\psi\rangle$ の $|\psi\rangle\langle\psi|$ でも書けないことです。

**方針**：

1. $X$ を計算して、$X=\frac12I$ になること。
2. 行列の階数（列ベクトルから選べる、一次独立な列の最大の本数）を復習して、零でない状態ベクトル $|\psi\rangle$ の $|\psi\rangle\langle\psi|$ の階数が $1$ であること。
3. $\frac12I$ の階数が $2$ であることから、$X$ が、どんな $|\psi\rangle\langle\psi|$ とも等しくないこと。

以上の3つを、この順に示します。

**1. $X$ の計算**：規格化前のケットは、$\langle0|+\rangle=\langle1|+\rangle=\frac1{\sqrt2}$ から、次のとおりです。

$$
K_0|+\rangle=|0\rangle\langle0|+\rangle=\frac1{\sqrt2}|0\rangle,\qquad K_1|+\rangle=|1\rangle\langle1|+\rangle=\frac1{\sqrt2}|1\rangle
$$

なので、結果ごとの状態は

$$
K_0\rho K_0^\dagger=\frac12|0\rangle\langle0|,\qquad K_1\rho K_1^\dagger=\frac12|1\rangle\langle1|
$$

です。結果を区別せずに足すと、次のようになります。

$$
\sum_mK_m\rho K_m^\dagger=\frac12|0\rangle\langle0|+\frac12|1\rangle\langle1|
$$

$|0\rangle\langle0|+|1\rangle\langle1|=I$（(A-14)、$d=2$）なので、次の式が成り立ちます。

$$
X=\sum_mK_m\rho K_m^\dagger=\frac12I\tag{A-31}
$$

これで、方針の 1（$X=\frac12I$）が示せました。

**2. 階数（ランク）の復習**：先に、$|\psi\rangle\langle\psi|$ の列を求めます。そのあとで、階数の定義を復習して、階数が $1$ であることを示します。零でない状態ベクトルを、成分が $a,b$ の列ベクトルとして、次のように書きます。

$$
|\psi\rangle=\begin{pmatrix}a\\b\end{pmatrix},\qquad(a,b)\neq(0,0)
$$

そのブラは、転置を取って成分を複素共役にした行ベクトル

$$
\langle\psi|=|\psi\rangle^\dagger=\begin{pmatrix}a^\ast&b^\ast\end{pmatrix}
$$

です。列×行の積を作り、$aa^\ast=|a|^2$、$bb^\ast=|b|^2$（複素数の絶対値の2乗）で書き直すと

$$
|\psi\rangle\langle\psi|=\begin{pmatrix}a\\b\end{pmatrix}\begin{pmatrix}a^\ast&b^\ast\end{pmatrix}=\begin{pmatrix}aa^\ast&ab^\ast\\ba^\ast&bb^\ast\end{pmatrix}=\begin{pmatrix}|a|^2&ab^\ast\\ba^\ast&|b|^2\end{pmatrix}
$$

で、第1列を $c_1$、第2列を $c_2$ と書くと（3 でも、行列の第1列・第2列を $c_1,c_2$ と書きます）、次のように、どちらも $|\psi\rangle$ の定数倍です。

$$
c_1=a^\ast|\psi\rangle,\qquad c_2=b^\ast|\psi\rangle
$$

<!-- 出典（階数の定義）：Wikipedia「Rank (linear algebra)」冒頭「the rank of a matrix A is the dimension of the vector space generated (or spanned) by its columns. This corresponds to the maximal number of linearly independent columns of A.」。そこで引かれている S. Axler, Linear Algebra Done Right, 3rd ed. (2015), pp. 111–112。 -->
**階数の定義**：一次独立と一次従属は、(A-11) のあとで、$d$ 本の列ベクトルについて定義しました。ここで使うのは、$\mathbb C^2$ の列ベクトルが1本、2本の場合です。2本の列 $u,w\in\mathbb C^2$ と、係数 $v_1,v_2\in\mathbb C$ について、次の式を考えます。

$$
v_1u+v_2w=0
$$

係数の少なくとも1つが $0$ でなく、この式が成り立つとき、$u,w$ は一次従属です。この式が成り立つのが、$v_1=v_2=0$ のときだけなら、一次独立です。1本の列 $u$ では、式を $v_1u=0$ にして、同じように決めます。

行列の**階数**（ランク）は、その行列の列ベクトルの中から、一次独立なものを選ぶとき、選べる最大の本数です。$\operatorname{rank}$ と書きます。$2\times2$ の行列は、列が2本なので、階数は $0$、$1$、$2$ のどれかです。1本、2本の列が一次独立かどうかは、定義から、次のように判定できます。

- 1本の列 $u$：$u\neq0$ なら、一次独立です。$v_1u=0$ のとき、$u$ の $0$ でない成分を見ると、$v_1$ とその成分の積が $0$ なので、$v_1=0$ だからです。$u=0$ なら、$1\cdot u=0$ なので、一次従属です。
- 2本の列 $u,w$：一次従属なら、少なくとも1つが $0$ でない係数 $v_1,v_2$ で、$v_1u+v_2w=0$ となります。$v_2\neq0$ なら $w=-\frac{v_1}{v_2}u$、$v_1\neq0$ なら $u=-\frac{v_2}{v_1}w$ で、一方が他方の定数倍です。したがって、どちらも他方の定数倍でない2本の列は、一次独立です。

1本と2本の判定から、$2\times2$ の行列の階数は、次のように決まります。

- 2本の列が一次独立なら、2本とも選べるので、階数は $2$ です。
- 2本の列が一次従属なら、2本は選べません。零でない列が1本でもあれば、その1本は一次独立なので、階数は $1$ です。
- 2本とも零なら、どの1本も一次従属なので、階数は $0$ です。

**$|\psi\rangle\langle\psi|$ の階数**：$c_1=a^\ast|\psi\rangle$ と $c_2=b^\ast|\psi\rangle$ に、係数 $b^\ast$ と $-a^\ast$ を掛けて足すと、次のように $0$ になります。

$$
b^\ast c_1-a^\ast c_2=b^\ast a^\ast|\psi\rangle-a^\ast b^\ast|\psi\rangle=0
$$

$(a,b)\neq(0,0)$ なので、係数 $b^\ast$、$-a^\ast$ の少なくとも1つは $0$ でありません。したがって、$c_1,c_2$ は一次従属です。一方、$c_1$ の第1成分は $|a|^2$、$c_2$ の第2成分は $|b|^2$ です。$(a,b)\neq(0,0)$ なので、$|a|^2$ と $|b|^2$ のどちらかは $0$ でなく、零でない列があります。したがって、$|\psi\rangle\langle\psi|$ の階数は $1$ です。$|\psi\rangle=0$ なら零行列で、階数は $0$ です。

$|\psi\rangle\langle\psi|$ の行列式を、計算します。$(ab^\ast)(ba^\ast)=|a|^2|b|^2$ なので、次のとおり $0$ です。

$$
|a|^2|b|^2-(ab^\ast)(ba^\ast)=0
$$

$|\psi\rangle\langle\psi|$ は $2\times2$ の行列で、行列式は $0$ です。行列式が $0$ であることから、$c_1,c_2$ が一次従属であることを導きます。まず、一般の $2\times2$ の行列 $M$ について、行列式が $0$ ならば、2本の列が一次従属であることを示し、次に、$M=|\psi\rangle\langle\psi|$ に当てはめます。

$M\in\mathbb C^{2\times2}$ の第1列を $u$、第2列を $w$ とし、成分を次のように書きます。

$$
M=\begin{pmatrix}u_1&w_1\\u_2&w_2\end{pmatrix}
$$

$2\times2$ の行列の行列式は、(1,1) 成分と (2,2) 成分の積から、(1,2) 成分と (2,1) 成分の積を引いたものです。

$$
\det M=u_1w_2-w_1u_2
$$

$u$ に $w_2$、$w$ に $-u_2$ を掛けて足すと、第1成分は $\det M$、第2成分は $0$ になります。

$$
w_2u-u_2w=\begin{pmatrix}w_2u_1-u_2w_1\\w_2u_2-u_2w_2\end{pmatrix}=\begin{pmatrix}\det M\\0\end{pmatrix}
$$

$u$ に $w_1$、$w$ に $-u_1$ を掛けて足すと、第1成分は $0$、第2成分は $-\det M$ になります。

$$
w_1u-u_1w=\begin{pmatrix}w_1u_1-u_1w_1\\w_1u_2-u_1w_2\end{pmatrix}=\begin{pmatrix}0\\-\det M\end{pmatrix}
$$

$\det M=0$ ならば、2つの線形結合 $w_2u-u_2w$ と $w_1u-u_1w$ は、次のように、どちらも $0$ です。

$$
w_2u-u_2w=0,\qquad w_1u-u_1w=0
$$

$w_2u-u_2w=0$ の係数は、$w_2$ と $-u_2$ です。$(w_2,u_2)\neq(0,0)$ ならば、係数の少なくとも1つが $0$ でない線形結合が $0$ になるので、$u,w$ は一次従属です。$w_1u-u_1w=0$ の係数は、$w_1$ と $-u_1$ です。$(w_1,u_1)\neq(0,0)$ ならば、同じく、$u,w$ は一次従属です。

残るのは、$u_1,u_2,w_1,w_2$ がすべて $0$ の場合で、$u=w=0$ です。$u$ に $1$、$w$ に $0$ を掛けて足すと、次のように $0$ になります。

$$
1\cdot u+0\cdot w=0
$$

係数 $1$ は $0$ でないので、やはり一次従属です。したがって、$\det M=0$ ならば、$M$ の2本の列は一次従属です。

$M=|\psi\rangle\langle\psi|$、$u=c_1$、$w=c_2$ とすると、行列式は次のとおり $0$ なので、$c_1,c_2$ は一次従属です。

$$
\det M=|a|^2|b|^2-(ab^\ast)(ba^\ast)=0
$$

2本の列が一次従属ならば、2本は選べないので、階数は $1$ 以下です。零でない列が1本でもあれば、その1本は一次独立なので、階数は $1$ 以上です。$|\psi\rangle\neq0$ ならば、$c_1$ の第1成分 $|a|^2$ と $c_2$ の第2成分 $|b|^2$ のどちらかは $0$ でないので、零でない列があります。したがって、零でない状態ベクトル $|\psi\rangle$ について、次が成り立ちます。

$$
\operatorname{rank}\big(|\psi\rangle\langle\psi|\big)=1\qquad(|\psi\rangle\neq0)\tag{A-32}
$$

**3. $\frac12I$ と $|\psi\rangle\langle\psi|$ の比較**：結果を記録しない場合の状態は、(A-31) の次の行列でした。

$$
\frac12I=\frac12\begin{pmatrix}1&0\\0&1\end{pmatrix}
$$

$\frac12I$ の第1列を $c_1$、第2列を $c_2$ とすると、次のとおりです。

$$
c_1=\begin{pmatrix}\frac12\\0\end{pmatrix},\qquad c_2=\begin{pmatrix}0\\\frac12\end{pmatrix}
$$

$c_1,c_2$ が一次独立であることを示します。係数を $v_1,v_2\in\mathbb C$ として、$c_1,c_2$ の線形結合が $0$ になるとします。

$$
v_1c_1+v_2c_2=0
$$

左辺に $c_1,c_2$ を入れると、次のようになります。

$$
v_1c_1+v_2c_2=\begin{pmatrix}\frac12v_1\\\frac12v_2\end{pmatrix}
$$

右辺の零ベクトルと成分を比べると、次の2つの式です。

$$
\frac12v_1=0,\qquad\frac12v_2=0
$$

どちらの式も $\frac12$ で割れるので、$v_1=0$、$v_2=0$ です。$v_1c_1+v_2c_2=0$ が成り立つのは、係数がすべて $0$ のときだけなので、$c_1,c_2$ は一次独立です。2本の列が一次独立ならば、2本とも選べるので、$\frac12I$ の階数は $2$ です。

零でない状態ベクトルの外積は、(A-32) から、階数が $1$ です。$\frac12I$ の階数は $2$ なので、階数が違います。したがって、どんな状態ベクトル $|\psi\rangle$ についても、次が成り立ちます。

$$
\frac12I\neq|\psi\rangle\langle\psi|\tag{A-33}
$$

$\frac12I$ は、$|+\rangle$ を $|0\rangle,|1\rangle$ の基底で測って、結果を記録しない場合の状態 $X$ です。

$$
X=\sum_mK_m\rho K_m^\dagger=\frac12I\qquad(\text{A-31：再掲})
$$

和の2つの項は、結果ごとの状態 $K_0\rho K_0^\dagger=\frac12|0\rangle\langle0|$ と $K_1\rho K_1^\dagger=\frac12|1\rangle\langle1|$ なので、$X$ は次の和です。

$$
X=\frac12|0\rangle\langle0|+\frac12|1\rangle\langle1|
$$

右辺を、アンサンブルの密度行列と比べます。

$$
\rho_{\mathrm{ens}}=\sum_jp_j\,|\psi_j\rangle\langle\psi_j|\qquad(\text{A-29：再掲})
$$

$j=0,1$ として、$p_0=p_1=\frac12$、$|\psi_0\rangle=|0\rangle$、$|\psi_1\rangle=|1\rangle$ とすると、(A-29) の右辺は $X$ の右辺と同じです。$p_0,p_1\ge0$、$p_0+p_1=1$ で、$|0\rangle,|1\rangle$ は規格化されているので、$\{p_j,|\psi_j\rangle\}$ は、アンサンブルの条件を満たします。したがって、$X=\frac12I$ は、アンサンブル $\{p_j,|\psi_j\rangle\}$ の密度行列 $\rho_{\mathrm{ens}}$ です。

一方、(A-33) から、$X=\frac12I$ は、どんな状態ベクトル $|\psi\rangle$ の $\rho_{\mathrm{pure}}=|\psi\rangle\langle\psi|$ とも等しくありません。$\rho_{\mathrm{ens}}$ のうち、どんな $\rho_{\mathrm{pure}}$ とも等しくないものが混合状態なので、$X=\frac12I$ は、状態ベクトルでは記述できない**混合状態**です。

<!-- 出典（同じ密度行列を作る複数のアンサンブル）：Preskill, Ph219, Ch.2 §2.5「Ambiguity of the ensemble interpretation」（2 つの異なるアンサンブルが、まったく同じ密度演算子で記述される）。 -->
アンサンブルと密度行列の関係を、もう1つ確かめます。同じ密度行列を作るアンサンブルが、複数あることがあります。たとえば、次の2つのアンサンブルは、どちらも $\frac12I$ を作ります。

$$
\frac12|0\rangle\langle0|+\frac12|1\rangle\langle1|=\frac12I,\qquad\frac12|+\rangle\langle+|+\frac12|-\rangle\langle-|=\frac12I
$$

左の式は (A-31) です。右の式は、$|+\rangle\langle+|$ と $|-\rangle\langle-|$ を、成分で足して確かめます。

$$
|+\rangle\langle+|+|-\rangle\langle-|=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}+\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}=I
$$

両辺を $\frac12$ 倍すると、右の式です。アンサンブルを決めると、(A-29) で、密度行列が1つに決まります。しかし、例の2つの異なるアンサンブルは、同じ密度行列 $\frac12I$ を作るので、密度行列から、アンサンブルは1つに決まりません。密度行列が同じなら、すべての観測量の期待値 $\operatorname{tr}(\rho A)$ が同じなので、系を測るだけでは、2つのアンサンブルを区別できません。状態を表すのは、アンサンブルではなく、密度行列です。

![同じ密度行列を作るアンサンブルは、複数ある](figures/mp14_ensemble_many_to_one.png)

*3つのアンサンブルと、その密度行列です。アは、純粋状態 $|+\rangle\langle+|$（階数 $1$）を作ります。イとウは、混ぜる状態が違うのに、どちらも $\frac12I$（階数 $2$、混合状態）を作ります。図を描くときに、3つの密度行列、階数、イとウの期待値の一致（ランダムなエルミート行列 5 つ）を、行列から計算して確かめています。*

<!-- 出典（純粋化）：Preskill, Ph219, Ch.2 §2.5, 式 (2.111)〜(2.119)（アンサンブル ρ_A = Σ p_i |ψ_i><ψ_i| に対して、|Φ>_AB = Σ √p_i |ψ_i>_A |i>_B は、B の部分トレースで ρ_A を与える。B を |i> の基底で測ると、そのアンサンブルが実現する。別の基底で測ると、別のアンサンブルが実現する）。Wikipedia "Purification of quantum state"（混合状態を、より大きな空間の純粋状態として表すこと。部分トレースで元の混合状態に戻る）。Preskill 同章のまとめ（アンサンブルは、系 A だけを観測する限り、実験で区別できない）。 -->
<a id="A-5-1-6"></a>

#### A-5-1-6. ベル状態から取り出す二つのアンサンブル

**同じ $\frac12I$ を作る2つのアンサンブルは、1つの状態から取り出せます**：2つの量子ビットの状態を考えます。2つの量子ビットの状態は、テンソル積 $|a\rangle\otimes|b\rangle$（$|a\rangle,|b\rangle\in\mathbb C^2$）の和で書けます（Part III §2-c）。各項の1つ目（左）の因子が表す量子ビットを系1、2つ目（右）の因子が表す量子ビットを系2とします。

$$
|\Phi^+\rangle=\frac1{\sqrt2}\big(|0\rangle|0\rangle+|1\rangle|1\rangle\big)
$$

$|\Phi^+\rangle$ について、次の3つを、この順に示します。

1. 系1だけを見たときの密度行列が、$\frac12I$ であること。
2. 系2を $\{|0\rangle,|1\rangle\}$ で測ると、系1に、$|0\rangle$ と $|1\rangle$ を確率 $\frac12$ ずつ混ぜたアンサンブルが現れること。
3. 系2を $\{|+\rangle,|-\rangle\}$ で測ると、系1に、$|+\rangle$ と $|-\rangle$ を確率 $\frac12$ ずつ混ぜたアンサンブルが現れること。

**1. 系1だけを見たときの密度行列**：系1だけを見たときの状態が、$2\times2$ の密度行列で書けることを示します。導出では、2つの量子ビットの状態を、$|\Phi^+\rangle$ に限らない一般の係数 $c_{x,y}$ で展開して計算し、最後に $|\Phi^+\rangle$ の係数を入れます。2つの量子ビットの一般の状態を $|\Phi\rangle\in\mathbb C^4$ とし、系1の計算基底 $|x\rangle$ と系2の計算基底 $|y\rangle$（$x,y\in\{0,1\}$）のテンソル積で展開します。係数は $c_{x,y}\in\mathbb C$、$\sum_{x,y}|c_{x,y}|^2=1$ で、$|x\rangle|y\rangle$ は $|x\rangle\otimes|y\rangle$ の略記です。

$$
|\Phi\rangle=\sum_{x,y}c_{x,y}\,|x\rangle\otimes|y\rangle
$$

系1の観測量 $A=A^\dagger\in\mathbb C^{2\times2}$ を測ることは、系2に何もしない、全体の観測量 $A\otimes I$ を測ることとします。入力レジスタだけを測る射影 $P_{x^\ast}\otimes I$（Part III）と同じ形です。$A\otimes I$ は、$A\in\mathbb C^{2\times2}$ と単位行列 $I\in\mathbb C^{2\times2}$ のテンソル積で、$\mathbb C^4$ に作用する $4\times4$ の行列です。「系2に何もしない」は、系2の因子が単位行列 $I$ であることを指します。$(A\otimes B)^\dagger=A^\dagger\otimes B^\dagger$（付録A-1 の補題3）と $A^\dagger=A$、$I^\dagger=I$ から、$A\otimes I$ はエルミート行列です。

$$
(A\otimes I)^\dagger=A^\dagger\otimes I^\dagger=A\otimes I
$$

規格化された状態ベクトル $|\varphi\rangle\in\mathbb C^d$ での、観測量 $O=O^\dagger\in\mathbb C^{d\times d}$ の期待値は、次の式です。

$$
\langle O\rangle=\langle\varphi|O|\varphi\rangle\qquad(\text{①：再掲})
$$

$d=4$、$O=A\otimes I$、$|\varphi\rangle=|\Phi\rangle$ とすると、系1の観測量 $A$ の期待値は、次の式です。右辺は ① と同じ形ですが、ベクトルは $\mathbb C^4$ の $|\Phi\rangle$、行列は $4\times4$ の $A\otimes I$ です。

$$
\langle A\otimes I\rangle=\langle\Phi|(A\otimes I)|\Phi\rangle\tag{A-34}
$$

密度行列の定義から、系1の密度行列は、系1のすべての観測量 $A$ について、(A-34) の期待値を $\operatorname{tr}(\rho A)$ として再現する $2\times2$ の行列 $\rho$ です。そこで、(A-34) を $c_{x,y}$ で書き、$\operatorname{tr}(\rho A)$ の形に直します。

テンソル積の行列を、テンソル積のベクトルに掛けると、因子ごとに掛けたテンソル積になります。

$$
(A\otimes B)\big(|u\rangle\otimes|v\rangle\big)=A|u\rangle\otimes B|v\rangle\qquad(\text{III-1：再掲})
$$

(III-1) の $|u\rangle$ を $|x\rangle$、$|v\rangle$ を $|y\rangle$、2つ目の因子 $B$ を $I$ とすると、$A\otimes I$ を $|x\rangle\otimes|y\rangle$ に掛けた結果は、系1の因子に $A$ を、系2の因子に $I$ を掛けたテンソル積です。$I|y\rangle=|y\rangle$ なので、系2の因子は $|y\rangle$ のままです。

$$
(A\otimes I)\big(|x\rangle\otimes|y\rangle\big)=\big(A|x\rangle\big)\otimes\big(I|y\rangle\big)=\big(A|x\rangle\big)\otimes|y\rangle\tag{A-35}
$$

(A-35) の右辺は、$A|x\rangle\in\mathbb C^2$ と $|y\rangle\in\mathbb C^2$ のテンソル積で、$\mathbb C^4$ のベクトルのままです。(A-35) と線形性から、$|\Phi\rangle$ に $A\otimes I$ を掛けると、次のとおりです。

$$
(A\otimes I)|\Phi\rangle=\sum_{x,y}c_{x,y}\,\big(A|x\rangle\big)\otimes|y\rangle
$$

$|x\rangle\otimes|y\rangle$ の成分は、$|x\rangle$ の成分と $|y\rangle$ の成分の積です。ブラは、成分を複素共役にして横に並べたもので、積の複素共役は複素共役の積なので、$|x\rangle\otimes|y\rangle$ のブラは $\langle x|\otimes\langle y|$ です。したがって、$|\Phi\rangle$ のブラは、係数を複素共役にした $\langle\Phi|=\sum_{x',y'}c_{x',y'}^\ast\,\langle x'|\otimes\langle y'|$ です。左から、$\langle\Phi|$ を掛けます。テンソル積どうしの内積は、系ごとの内積の積です。

$$
\big(\langle a|\langle b|\big)\big(|c\rangle|d\rangle\big)=\langle a|c\rangle\,\langle b|d\rangle\qquad(\text{IV-2：再掲})
$$

各項の内積は、(IV-2) で $\langle a|=\langle x'|$、$\langle b|=\langle y'|$、$|c\rangle=A|x\rangle$、$|d\rangle=|y\rangle$ とすると、系ごとの内積の積になり、テンソル積が数の積に変わります。

$$
\big(\langle x'|\otimes\langle y'|\big)\Big(\big(A|x\rangle\big)\otimes|y\rangle\Big)=\langle x'|A|x\rangle\,\langle y'|y\rangle
$$

各項に係数を掛けて足すと、次のとおりです。

$$
\langle\Phi|(A\otimes I)|\Phi\rangle=\sum_{x',y'}\sum_{x,y}c_{x',y'}^\ast c_{x,y}\,\langle x'|A|x\rangle\,\langle y'|y\rangle
$$

**和の書き方の補足**：$\sum_{x',y'}$ は、$\sum_{x'}\sum_{y'}$ をまとめて書いたもので、$x',y'\in\{0,1\}$ の組すべての和です。したがって、右辺の $\sum_{x',y'}\sum_{x,y}$ は、$\sum_{x'}\sum_{y'}\sum_x\sum_y$ の4重の和で、4つの添字 $x',y',x,y$ がそれぞれ $0,1$ を取る、$2^4=16$ 通りの組すべての和です。有限個の和なので、足す順番を入れ替えても、値は変わりません。

$y'$ の和を一番内側に置き、$y'$ を含む因子 $c_{x',y'}^\ast$ と $\langle y'|y\rangle$ を、$y'$ の和の中にまとめます。

$$
\langle\Phi|(A\otimes I)|\Phi\rangle=\sum_{x'}\sum_x\sum_y\Big(\sum_{y'}c_{x',y'}^\ast\,\langle y'|y\rangle\Big)c_{x,y}\,\langle x'|A|x\rangle
$$

系2の計算基底は正規直交なので、$\langle y'|y\rangle$ はクロネッカーのデルタ $\delta_{y',y}$（$y'=y$ なら $1$、それ以外は $0$）です。かっこの中の $y'$ の和を、$y'=0,1$ の2項に書き出します。

$$
\sum_{y'}c_{x',y'}^\ast\,\delta_{y',y}=c_{x',0}^\ast\,\delta_{0,y}+c_{x',1}^\ast\,\delta_{1,y}
$$

$y=0$ なら、$\delta_{0,0}=1$、$\delta_{1,0}=0$ で、右辺は $c_{x',0}^\ast$ です。$y=1$ なら、$\delta_{0,1}=0$、$\delta_{1,1}=1$ で、右辺は $c_{x',1}^\ast$ です。どちらの場合も、$y'$ を $y$ に置き換えた $c_{x',y}^\ast$ になります。

$$
\sum_{y'}c_{x',y'}^\ast\,\delta_{y',y}=c_{x',y}^\ast
$$

かっこの中を $c_{x',y}^\ast$ に置き換えると、$y'$ の和がなくなり、4重の和が、$x',x,y$ の3重の和になります。

$$
\langle\Phi|(A\otimes I)|\Phi\rangle=\sum_{x'}\sum_x\sum_yc_{x',y}^\ast\,c_{x,y}\,\langle x'|A|x\rangle
$$

$\langle x'|A|x\rangle$ は $y$ を含まないので、分配法則で、$y$ の和の外に出せます。$c_{x',y}^\ast c_{x,y}$ は数の積なので、順序を入れ替えて $c_{x,y}c_{x',y}^\ast$ と書きます。$\sum_{x'}\sum_x$ を、まとめて $\sum_{x,x'}$ と書くと、次の式です。$y$ の和はかっこの中に残るので、$\sum$ の記号は2つですが、和は3重のままです。

$$
\langle\Phi|(A\otimes I)|\Phi\rangle=\sum_{x,x'}\Big(\sum_yc_{x,y}c_{x',y}^\ast\Big)\langle x'|A|x\rangle\tag{A-36}
$$

$A|x\rangle$ は $A$ の第 $x$ 列で、$\langle x'|A|x\rangle$ は、第 $x$ 列の第 $x'$ 成分なので、$A$ の $(x',x)$ 成分 $A_{x',x}$ です。かっこの中の和は、$x,x'$ だけで決まり、$A$ によりません。かっこの中の和を $(x,x')$ 成分とする $2\times2$ の行列を、$\rho_1$ と書きます。

$$
(\rho_1)_{x,x'}=\sum_yc_{x,y}c_{x',y}^\ast\tag{A-37}
$$

(A-36) の $\langle x'|A|x\rangle$ を $A_{x',x}$ に、かっこの中を (A-37) の $(\rho_1)_{x,x'}$ に置き換えると、次の式です。

$$
\langle\Phi|(A\otimes I)|\Phi\rangle=\sum_{x,x'}(\rho_1)_{x,x'}A_{x',x}
$$

右辺を、トレースで書き直します。トレースは、対角成分の和です。

$$
\operatorname{tr}M=\sum_{j=1}^dM_{jj}\qquad(\text{トレースの定義：再掲})
$$

$M=\rho_1A$、$d=2$ とし、添字を $x$ と書きます。

$$
\operatorname{tr}(\rho_1A)=\sum_x(\rho_1A)_{x,x}
$$

行列の積の定義から、$\rho_1A$ の $(x,x)$ 成分は、$\rho_1$ の第 $x$ 行の成分と、$A$ の第 $x$ 列の成分を、順に掛けて足したものです。

$$
(\rho_1A)_{x,x}=\sum_{x'}(\rho_1)_{x,x'}A_{x',x}
$$

$\operatorname{tr}(\rho_1A)$ の式の $(\rho_1A)_{x,x}$ に入れ、$\sum_x\sum_{x'}$ を $\sum_{x,x'}$ とまとめて書きます。

$$
\operatorname{tr}(\rho_1A)=\sum_x\sum_{x'}(\rho_1)_{x,x'}A_{x',x}=\sum_{x,x'}(\rho_1)_{x,x'}A_{x',x}
$$

右辺は、置き換えた期待値の式の右辺と同じです。したがって、期待値 $\langle\Phi|(A\otimes I)|\Phi\rangle$ は、次の式です。

$$
\langle\Phi|(A\otimes I)|\Phi\rangle=\operatorname{tr}(\rho_1A)\tag{A-38}
$$

(A-38) は、系1のすべての観測量 $A$ で成り立ち、$\rho_1$ は $A$ によりません。つまり、$\rho_1$ は、系1のすべての観測量 $A$ について、全体の期待値 $\langle\Phi|(A\otimes I)|\Phi\rangle$ を $\operatorname{tr}(\rho_1A)$ として再現します。

同じく再現する行列が、$\rho_1$ のほかにないことを示します。$2\times2$ の行列 $\rho'$ も、すべての $A$ で $\langle\Phi|(A\otimes I)|\Phi\rangle=\operatorname{tr}(\rho'A)$ を満たすとします。(A-38) と比べると、すべての $A$ で、次の式が成り立ちます。

$$
\operatorname{tr}(\rho_1A)=\operatorname{tr}(\rho'A)
$$

トレースの等式から、行列が等しいことを導く式は、(A-20) です。

$$
\Big[\ \operatorname{tr}(XA)=\operatorname{tr}(YA)\ \ (\forall A=A^\dagger\in\mathbb C^{d\times d})\ \Big]\ \Longrightarrow\ X=Y\qquad(\text{A-20：再掲})
$$

$d=2$、$X=\rho_1$、$Y=\rho'$ とすると、$\rho'=\rho_1$ です。$\langle\Phi|(A\otimes I)|\Phi\rangle$ を再現する行列は $\rho_1$ だけなので、$\rho_1$ が、系1の密度行列です。

**部分トレースで同じ行列を求める**　全体の状態を $|\Phi\rangle=\sum_{x,y}c_{x,y}|x,y\rangle$ と書きます。(XI-2) で系2の同じ基底を左右に入れて足すと、

$$
\begin{aligned}
\bigl(\operatorname{tr}_2(|\Phi\rangle\langle\Phi|)\bigr)_{x,x'}
&=\sum_y\langle x,y|\Phi\rangle\langle\Phi|x',y\rangle\\
&=\sum_y c_{x,y}c_{x',y}^\ast=(\rho_1)_{x,x'} .
\end{aligned}\tag{A-37a}
$$

第2行では、右側の内積を $\langle x',y|\Phi\rangle$ の複素共役に直し、最後に (A-37) を使いました。系1の期待値を再現するという条件と、系2について和をとるという操作が、ここで結びつきます。

**関連資料**　[振幅行列から縮約密度行列を求める（Part III §1）](partial_trace_reduced_density_matrix.md#p3-1)

**$\langle\psi|A|\psi\rangle$ の形との関係**：(A-34) の $\langle\Phi|(A\otimes I)|\Phi\rangle$ は、$\mathbb C^4$ のベクトル $|\Phi\rangle$ で、$4\times4$ の $A\otimes I$ を挟んだ形です。$A$ によらない1つの状態ベクトル $|\psi\rangle\in\mathbb C^2$ で、系1のすべての観測量 $A$ の期待値を、$2\times2$ の $A$ を挟んだ形 $\langle\psi|A|\psi\rangle$ に戻せるのは、$\rho_1=|\psi\rangle\langle\psi|$ のときだけです。状態ベクトルで挟んだ形は、ケットとブラの積とのトレースで書けます。

$$
\langle\varphi|B|\varphi\rangle=\operatorname{tr}\big(|\varphi\rangle\langle\varphi|\,B\big)\qquad(\text{A-15：再掲})
$$

$\rho_1=|\psi\rangle\langle\psi|$ ならば、(A-38) と、(A-15) の $|\varphi\rangle$ を $|\psi\rangle$、$B$ を $A$ としたものから、次の式が成り立ちます。

$$
\langle\Phi|(A\otimes I)|\Phi\rangle=\operatorname{tr}\big(|\psi\rangle\langle\psi|\,A\big)=\langle\psi|A|\psi\rangle
$$

逆に、ある1つの $|\psi\rangle$ について、すべての $A$ で $\langle\Phi|(A\otimes I)|\Phi\rangle=\langle\psi|A|\psi\rangle$ ならば、(A-38) と (A-15) から、すべての $A$ で $\operatorname{tr}(\rho_1A)=\operatorname{tr}\big(|\psi\rangle\langle\psi|\,A\big)$ です。(A-20) から、$\rho_1=|\psi\rangle\langle\psi|$ です。

たとえば、積状態 $|\Phi\rangle=|u\rangle\otimes|v\rangle$（$|u\rangle,|v\rangle\in\mathbb C^2$ は規格化）では、$\rho_1=|u\rangle\langle u|$ となり、系1の観測量 $A$ の期待値 $\langle\Phi|(A\otimes I)|\Phi\rangle$ は、$\langle u|A|u\rangle$ の形に戻ります。$|u\rangle\otimes|v\rangle$ の係数 $c_{x,y}$ を求め、(A-37) に入れて示します。

$|u\rangle$ と $|v\rangle$ を、計算基底 $|x\rangle$、$|y\rangle$（$x,y\in\{0,1\}$）で展開します。成分は $u_x,v_y\in\mathbb C$ です。

$$
|u\rangle=\sum_xu_x|x\rangle,\qquad|v\rangle=\sum_yv_y|y\rangle
$$

テンソル積は、各因子について線形（双線形）です（Part III §2-c）。左の因子、右の因子の順に、和と数 $u_x$、$v_y$ を、テンソル積の外に出します。

$$
|u\rangle\otimes|v\rangle=\Big(\sum_xu_x|x\rangle\Big)\otimes\Big(\sum_yv_y|y\rangle\Big)=\sum_xu_x\Big(|x\rangle\otimes\sum_yv_y|y\rangle\Big)=\sum_{x,y}u_xv_y\,|x\rangle\otimes|y\rangle
$$

2つの量子ビットの状態 $|\Phi\rangle$ の、計算基底での展開は、次の式です（$c_{x,y}\in\mathbb C$、$\sum_{x,y}|c_{x,y}|^2=1$）。

$$
|\Phi\rangle=\sum_{x,y}c_{x,y}\,|x\rangle\otimes|y\rangle\qquad(\text{$|\Phi\rangle$ の展開：再掲})
$$

$|\Phi\rangle=|u\rangle\otimes|v\rangle$ なので、2つの展開は、同じベクトルの展開です。Part III §2-c の成分の式から、$|x\rangle\otimes|y\rangle$（$x,y\in\{0,1\}$）の4つは、$(x,y)$ 成分だけが $1$ で、残りが $0$ の、$\mathbb C^4$ の標準基底です。したがって、展開の係数は1通りに決まります。2つの展開の係数を比べると、次の式です。係数の比較では、規格化を使いません。

$$
c_{x,y}=u_xv_y
$$

$|u\rangle$ と $|v\rangle$ が規格化されているので、$|\Phi\rangle$ の規格化の条件も満たされます。積の絶対値は絶対値の積なので $|u_xv_y|^2=|u_x|^2|v_y|^2$ で、分配法則で、$x$ の和と $y$ の和に分けます。

$$
\sum_{x,y}|c_{x,y}|^2=\sum_{x,y}|u_x|^2|v_y|^2=\sum_x|u_x|^2\sum_y|v_y|^2=1\cdot1=1
$$

系1の密度行列の成分は、次の式です。

$$
(\rho_1)_{x,x'}=\sum_yc_{x,y}c_{x',y}^\ast\qquad(\text{A-37：再掲})
$$

$c_{x',y}=u_{x'}v_y$ で、積の複素共役は複素共役の積なので、$c_{x',y}^\ast=u_{x'}^\ast v_y^\ast$ です。(A-37) の $c_{x,y}$ に $u_xv_y$ を、$c_{x',y}^\ast$ に $u_{x'}^\ast v_y^\ast$ を入れると、次の式です。

$$
(\rho_1)_{x,x'}=\sum_yu_xv_y\,u_{x'}^\ast v_y^\ast
$$

数の積なので、順序を入れ替えて $u_xu_{x'}^\ast\,v_yv_y^\ast$ とします。$u_xu_{x'}^\ast$ は $y$ を含まないので、分配法則で、$y$ の和の外に出します。$v_yv_y^\ast=|v_y|^2$ です。

$$
(\rho_1)_{x,x'}=u_xu_{x'}^\ast\sum_y|v_y|^2
$$

$|v\rangle$ が規格化されていること（$\sum_y|v_y|^2=\langle v|v\rangle=1$）を使うと、次の式です。

$$
(\rho_1)_{x,x'}=u_xu_{x'}^\ast
$$

$|u\rangle\langle u|$ は、ケット $|u\rangle$（列ベクトル、成分 $u_x$）と、ブラ $\langle u|$（行ベクトル、成分 $u_{x'}^\ast$）の積なので、$(x,x')$ 成分は $u_xu_{x'}^\ast$ です。すべての $x,x'$ で成分が等しいので、次の式です。

$$
\rho_1=|u\rangle\langle u|
$$

(A-38) の $\langle\Phi|(A\otimes I)|\Phi\rangle=\operatorname{tr}(\rho_1A)$ の $\rho_1$ に、$|u\rangle\langle u|$ を入れます。さらに、(A-15) の $\langle\varphi|B|\varphi\rangle=\operatorname{tr}\big(|\varphi\rangle\langle\varphi|\,B\big)$ を、$|\varphi\rangle=|u\rangle$、$B=A$ として、右辺から左辺へ使うと、次の式です。

$$
\langle\Phi|(A\otimes I)|\Phi\rangle=\operatorname{tr}\big(|u\rangle\langle u|\,A\big)=\langle u|A|u\rangle
$$

規格化された状態ベクトル $|\varphi\rangle$ での観測量 $O$ の期待値は $\langle\varphi|O|\varphi\rangle$ です（①）。$|u\rangle$ も規格化されているので、右辺は、① で $d=2$、$O=A$、$|\varphi\rangle=|u\rangle$ としたもの、つまり、状態ベクトル $|u\rangle$ での $A$ の期待値です。

(A-37) を、$|\Phi^+\rangle$ に当てはめます。

$$
(\rho_1)_{x,x'}=\sum_yc_{x,y}c_{x',y}^\ast\qquad(\text{A-37：再掲})
$$

$|\Phi^+\rangle$ の係数は $c_{0,0}=c_{1,1}=\frac1{\sqrt2}$、$c_{0,1}=c_{1,0}=0$ なので、成分は次のとおりです。

$$
(\rho_1)_{0,0}=\sum_y|c_{0,y}|^2=\frac12,\qquad(\rho_1)_{1,1}=\sum_y|c_{1,y}|^2=\frac12,\qquad(\rho_1)_{0,1}=\sum_yc_{0,y}c_{1,y}^\ast=0,\qquad(\rho_1)_{1,0}=\sum_yc_{1,y}c_{0,y}^\ast=0
$$

したがって、次の式が成り立ちます。

$$
\rho_1=\frac12\begin{pmatrix}1&0\\0&1\end{pmatrix}=\frac12I
$$

$\frac12I$ は、どんな状態ベクトル $|\psi\rangle$ の $|\psi\rangle\langle\psi|$ とも等しくありません。

$$
\frac12I\neq|\psi\rangle\langle\psi|\qquad(\text{A-33：再掲})
$$

したがって、$|\Phi^+\rangle$ では、$A$ によらない1つの状態ベクトル $|\psi\rangle$ で、系1のすべての観測量 $A$ の期待値 $\langle\Phi^+|(A\otimes I)|\Phi^+\rangle$ を $\langle\psi|A|\psi\rangle$ と書くことはできません。

これで、1（系1だけを見たときの密度行列が $\frac12I$ であること）が示せました。

**系1（再掲）**：2つの量子ビットの状態をテンソル積の和で書いたときの、各項の1つ目（左）の因子が表す量子ビットです。2つ目（右）の因子が表す量子ビットが、系2です。$|\Phi^+\rangle=\frac1{\sqrt2}\big(|0\rangle|0\rangle+|1\rangle|1\rangle\big)$ では、各項 $|x\rangle|x\rangle=|x\rangle\otimes|x\rangle$ の左の $|x\rangle$ が系1、右の $|x\rangle$ が系2です。

**2. 系2を $\{|0\rangle,|1\rangle\}$ で測る**：結果 $y$ の測定演算子は、系1に何もせず、系2を $|y\rangle$ に射影する $K_y=I\otimes|y\rangle\langle y|$ です。$|\Phi^+\rangle=\frac1{\sqrt2}\sum_{x=0,1}|x\rangle|x\rangle$ の各項に掛けます。(III-1) から、系1に $I$、系2に $|y\rangle\langle y|$ が掛かります。

$$
K_y|x\rangle|x\rangle=I|x\rangle\otimes|y\rangle\langle y|x\rangle=\delta_{y,x}\,|x\rangle|y\rangle
$$

$x=y$ の項だけが残ります。

$$
K_y|\Phi^+\rangle=\frac1{\sqrt2}\sum_{x=0,1}\delta_{y,x}|x\rangle|y\rangle=\frac1{\sqrt2}|y\rangle|y\rangle\qquad(y=0,1)
$$

結果ごとの確率と、測定後の状態は、次の式で求めます。

$$
P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle,\qquad|\Phi_m\rangle=\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}\qquad(\text{A-7：再掲})
$$

$m=y$、$|\Phi\rangle=|\Phi^+\rangle$ とします。(IV-2) から $|y\rangle|y\rangle$ のノルムは $1$ なので、確率は次のとおりです。

$$
P(y)=\Big\|\tfrac1{\sqrt2}|y\rangle|y\rangle\Big\|^2=\tfrac12
$$

測定後の状態は、$\frac1{\sqrt2}|y\rangle|y\rangle$ を $\sqrt{P(y)}=\frac1{\sqrt2}$ で割ったものです。

$$
|\Phi_y\rangle=\frac{\frac1{\sqrt2}|y\rangle|y\rangle}{\frac1{\sqrt2}}=|y\rangle|y\rangle
$$

系1は $|y\rangle$ です。つまり、系1には、$|0\rangle$ と $|1\rangle$ が確率 $\frac12$ ずつで現れます。$|0\rangle$ と $|1\rangle$ を確率 $\frac12$ ずつ混ぜたアンサンブルの密度行列は、$\frac12|0\rangle\langle0|+\frac12|1\rangle\langle1|$ です。完全性関係で、$d=2$ とします。

$$
\sum_j|j\rangle\langle j|=I\qquad(\text{A-14：再掲})
$$

$|0\rangle\langle0|+|1\rangle\langle1|=I$ なので、次の式が成り立ちます。

$$
\frac12|0\rangle\langle0|+\frac12|1\rangle\langle1|=\frac12I
$$

これで、2（系2を $\{|0\rangle,|1\rangle\}$ で測ると、系1に、$|0\rangle$ と $|1\rangle$ を確率 $\frac12$ ずつ混ぜたアンサンブルが現れること）が示せました。

**3. 系2を $\{|+\rangle,|-\rangle\}$ で測る**：$|\Phi^+\rangle$ を $|\pm\rangle$ で書き直します。$|{+}{+}\rangle:=|+\rangle|+\rangle$、$|{-}{-}\rangle:=|-\rangle|-\rangle$ と略記し、$|+\rangle=\frac1{\sqrt2}(|0\rangle+|1\rangle)$、$|-\rangle=\frac1{\sqrt2}(|0\rangle-|1\rangle)$ を使うと、$|{+}{+}\rangle+|{-}{-}\rangle$ は次のとおりです。

$$
|{+}{+}\rangle+|{-}{-}\rangle=\frac12\big(|00\rangle+|01\rangle+|10\rangle+|11\rangle\big)+\frac12\big(|00\rangle-|01\rangle-|10\rangle+|11\rangle\big)=|00\rangle+|11\rangle
$$

したがって、次の式が成り立ちます。

$$
|\Phi^+\rangle=\frac1{\sqrt2}\big(|{+}\rangle|{+}\rangle+|{-}\rangle|{-}\rangle\big)
$$

結果 $\pm$ の測定演算子 $I\otimes|\pm\rangle\langle\pm|$ を、$|\Phi^+\rangle$ に掛けます。系2の部分は、$\langle\pm|\pm\rangle=1$、$\langle+|-\rangle=\langle-|+\rangle=0$ から、一致する項だけが残ります。

$$
\big(I\otimes|+\rangle\langle+|\big)|\Phi^+\rangle=\tfrac1{\sqrt2}|+\rangle|+\rangle,\qquad\big(I\otimes|-\rangle\langle-|\big)|\Phi^+\rangle=\tfrac1{\sqrt2}|-\rangle|-\rangle
$$

(IV-2) から、ノルムの2乗はどちらも $\frac12$ なので、結果 $\pm$ は確率 $\frac12$ ずつで出ます。測定後の状態は、$\frac1{\sqrt2}|\pm\rangle|\pm\rangle$ を $\sqrt{1/2}$ で割った $|\pm\rangle|\pm\rangle$ で、系1は $|\pm\rangle$ です。

$$
\frac12|+\rangle\langle+|+\frac12|-\rangle\langle-|=\frac12I
$$

この式は、先に成分で確かめた $|+\rangle\langle+|+|-\rangle\langle-|=I$ の $\frac12$ 倍です。これで、3（系2を $\{|+\rangle,|-\rangle\}$ で測ると、系1に、$|+\rangle$ と $|-\rangle$ を確率 $\frac12$ ずつ混ぜたアンサンブルが現れること）が示せました。

系1の密度行列 $\rho_1=\frac12I$ は同じで、系2を $\{|0\rangle,|1\rangle\}$ と $\{|+\rangle,|-\rangle\}$ のどちらの基底で測るかによって、2つのアンサンブルのどちらも現れます。密度行列 $\rho_1$ を系1に作る、2つの系の純粋状態（例では $|\Phi^+\rangle$）を、$\rho_1$ の**純粋化**と呼びます。系1だけを調べる限り、2つのアンサンブルを区別できないのは、密度行列が同じなら、すべての観測量の期待値 $\operatorname{tr}(\rho A)$ が同じだからです。

どちらのアンサンブルが現れたかは、系2を測った基底で分かります。系1の測定後の状態まで1つに決めるには、出た結果も要ります。基底 $\{|0\rangle,|1\rangle\}$ で測って結果が $y$ なら、系1は $|y\rangle$ です（2 の結果）。基底 $\{|+\rangle,|-\rangle\}$ で測って結果が $\pm$ なら、系1は $|\pm\rangle$ です（3 の結果）。

<a id="A-5-1-7"></a>

#### A-5-1-7. 測定基底を変えて干渉を調べる

**重ね合わせと混合状態の違い**：2つのアンサンブルは区別できませんでしたが、純粋状態 $|+\rangle$ と混合状態 $\frac12I$ は、区別できます。$\pm$ 基底で測ると、違いが出ます。そのために、$\pm$ 基底で測ったときの確率の式を、先に求めます。

**$\pm$ 基底で測ったときの確率**：「$\pm$ 基底で測る」とは、測定演算子を次のようにすることです。

$$
|+\rangle\langle+|,\qquad|-\rangle\langle-|
$$

状態が $\rho$ のとき、結果 $\pm$ の確率を求めます。

**前提**：

- 状態を行列 $\rho$ で表すと、すべての観測量 $A$ で $\langle A\rangle=\operatorname{tr}(\rho A)$ です（(A-18)、(A-20)）。
- 観測量は、エルミート行列（$A^\dagger=A$）です。
- $2\times2$ 行列 $X$ の共役転置は、行と列の番号を入れ替えて、複素共役を取ったものです（$(X^\dagger)_{\alpha\beta}=X_{\beta\alpha}^\ast$、$\alpha,\beta=1,2$。付録A-1 の補題3）。
- ケットは、成分を縦に並べたものです。ブラは、ケットの成分を複素共役にして、横に並べたものです。

**方針**：

1. $|\pm\rangle\langle\pm|$ が観測量（エルミート）であることを示す。
2. $A=|\pm\rangle\langle\pm|$ の期待値が、結果 $\pm$ の確率 $p_\pm$ になることを示す。
3. $\langle A\rangle=\operatorname{tr}(\rho A)$ に入れる。

**主張**：$|+\rangle\langle+|$ と $|-\rangle\langle-|$ は、エルミートで、観測量です。

**導出**：2次元の任意のケット $|u\rangle,|v\rangle$ で $(|u\rangle\langle v|)^\dagger=|v\rangle\langle u|$ を示し、$|u\rangle=|v\rangle=|\pm\rangle$ とします。$|u\rangle,|v\rangle$ は、項目 1 の積状態の $|u\rangle,|v\rangle$ とは別のもので、規格化も仮定しません。成分を次のように書きます（$a,b,c,d$ は複素数で、次元の $d$、係数 $c_{x,y}$、固有値 $a_j$ とは別の文字です）。

$$
|u\rangle=\begin{pmatrix}a\\b\end{pmatrix},\qquad|v\rangle=\begin{pmatrix}c\\d\end{pmatrix}
$$

ケット $|u\rangle$ に、右からブラ $\langle v|=\begin{pmatrix}c^\ast&d^\ast\end{pmatrix}$ を掛けます。

$$
|u\rangle\langle v|=\begin{pmatrix}a\\b\end{pmatrix}\begin{pmatrix}c^\ast&d^\ast\end{pmatrix}=\begin{pmatrix}ac^\ast&ad^\ast\\bc^\ast&bd^\ast\end{pmatrix}
$$

行と列の番号を入れ替え（$(1,2)$ 成分に $bc^\ast$、$(2,1)$ 成分に $ad^\ast$。対角の $ac^\ast$、$bd^\ast$ は動かない）、複素共役を取ります（積の複素共役は複素共役の積で、たとえば $(ac^\ast)^\ast=a^\ast(c^\ast)^\ast=a^\ast c$）。

$$
\big(|u\rangle\langle v|\big)^\dagger=\begin{pmatrix}a^\ast c&b^\ast c\\a^\ast d&b^\ast d\end{pmatrix}
$$

ケット $|v\rangle$ に、右からブラ $\langle u|=\begin{pmatrix}a^\ast&b^\ast\end{pmatrix}$ を掛けます。

$$
|v\rangle\langle u|=\begin{pmatrix}c\\d\end{pmatrix}\begin{pmatrix}a^\ast&b^\ast\end{pmatrix}=\begin{pmatrix}ca^\ast&cb^\ast\\da^\ast&db^\ast\end{pmatrix}
$$

数の積は順序によらない（$a^\ast c=ca^\ast$ など）ので、2つの行列は成分ごとに等しくなります。

$$
\big(|u\rangle\langle v|\big)^\dagger=|v\rangle\langle u|
$$

$|u\rangle=|v\rangle=|+\rangle$ と、$|u\rangle=|v\rangle=|-\rangle$ の、それぞれを入れます（成分は $a=c=\frac1{\sqrt2}$、$b=d=\pm\frac1{\sqrt2}$。複号同順）。

$$
\big(|\pm\rangle\langle\pm|\big)^\dagger=|\pm\rangle\langle\pm|
$$

これで、主張（$|\pm\rangle\langle\pm|$ がエルミートで、観測量であること）が示せました。

**行列での確かめ**：$|\pm\rangle=\frac1{\sqrt2}\begin{pmatrix}1\\\pm1\end{pmatrix}$ の成分は実数なので、ブラは転置だけで $\langle\pm|=\frac1{\sqrt2}\begin{pmatrix}1&\pm1\end{pmatrix}$ です。ケット $|\pm\rangle$ に、右からブラ $\langle\pm|$ を掛けます。

$$
|+\rangle\langle+|=\frac12\begin{pmatrix}1\\1\end{pmatrix}\begin{pmatrix}1&1\end{pmatrix}=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad|-\rangle\langle-|=\frac12\begin{pmatrix}1\\-1\end{pmatrix}\begin{pmatrix}1&-1\end{pmatrix}=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
$$

$(1,2)$ 成分と $(2,1)$ 成分が等しく、成分も $\frac12$ も実数なので、共役転置で変わりません。

$$
\big(|+\rangle\langle+|\big)^\dagger=\frac12\begin{pmatrix}1^\ast&1^\ast\\1^\ast&1^\ast\end{pmatrix}=|+\rangle\langle+|,\qquad\big(|-\rangle\langle-|\big)^\dagger=\frac12\begin{pmatrix}1^\ast&(-1)^\ast\\(-1)^\ast&1^\ast\end{pmatrix}=|-\rangle\langle-|
$$

主張と一致します。

**$A=|+\rangle\langle+|$ の固有値と期待値**：$A$ を $|\pm\rangle$ に掛けると、内積 $\langle+|\pm\rangle$ が現れます。成分から、次のとおりです。

$$
\langle+|+\rangle=\tfrac12(1\cdot1+1\cdot1)=1,\qquad\langle+|-\rangle=\tfrac12\big(1\cdot1+1\cdot(-1)\big)=0
$$

$$
A|+\rangle=|+\rangle\langle+|+\rangle=1\cdot|+\rangle,\qquad A|-\rangle=|+\rangle\langle+|-\rangle=|+\rangle\cdot0=0\cdot|-\rangle
$$

$|+\rangle$ は $1$ 倍、$|-\rangle$ は $0$ 倍なので、固有値は $1$（固有ベクトル $|+\rangle$）と $0$（固有ベクトル $|-\rangle$）です。固有値を、① の期待値 $\sum_ja_jp_j$（$a_j$ は $A$ の固有値、$p_j$ は固有ベクトルの基底で測ったときの結果 $j$ の確率）に入れると、結果 $+$ の確率 $p_+$ になります。

$$
\langle A\rangle=1\cdot p_++0\cdot p_-=p_+\qquad(A=|+\rangle\langle+|)
$$

**$A=|-\rangle\langle-|$ の固有値と期待値**：$A$ を $|\pm\rangle$ に掛けると、内積 $\langle-|\pm\rangle$ が現れます。成分から、次のとおりです。

$$
\langle-|+\rangle=\tfrac12\big(1\cdot1+(-1)\cdot1\big)=0,\qquad\langle-|-\rangle=\tfrac12\big(1\cdot1+(-1)\cdot(-1)\big)=1
$$

$$
A|+\rangle=|-\rangle\langle-|+\rangle=|-\rangle\cdot0=0\cdot|+\rangle,\qquad A|-\rangle=|-\rangle\langle-|-\rangle=1\cdot|-\rangle
$$

$|+\rangle$ は $0$ 倍、$|-\rangle$ は $1$ 倍なので、固有値は $0$（固有ベクトル $|+\rangle$）と $1$（固有ベクトル $|-\rangle$）です。固有値を、① の期待値に入れます。

$$
\langle A\rangle=0\cdot p_++1\cdot p_-=p_-\qquad(A=|-\rangle\langle-|)
$$

**確率の式**：前提の $\langle A\rangle=\operatorname{tr}(\rho A)$ に $A=|\pm\rangle\langle\pm|$ を入れると、左辺の $\langle A\rangle$ は $p_\pm$ です。

$$
p_\pm=\operatorname{tr}\big(\rho\,|\pm\rangle\langle\pm|\big)
$$

(A-16) は、任意の行列 $S,T$ で $\operatorname{tr}(ST)=\operatorname{tr}(TS)$ という式でした。$S=\rho$、$T=|\pm\rangle\langle\pm|$ として、積の順序を入れ替えます。(A-15) は、任意の行列 $B$ とベクトル $|\varphi\rangle$ で $\langle\varphi|B|\varphi\rangle=\operatorname{tr}(|\varphi\rangle\langle\varphi|B)$ という式でした。これを、$|\varphi\rangle=|\pm\rangle$、$B=\rho$ として使います。

$$
p_\pm=\operatorname{tr}\big(|\pm\rangle\langle\pm|\,\rho\big)=\langle\pm|\rho|\pm\rangle\tag{A-39}
$$

純粋状態 $\rho=|\psi\rangle\langle\psi|$ では、$\langle\psi|\pm\rangle$ が $\langle\pm|\psi\rangle$ の複素共役なので、$\langle\pm|\psi\rangle\langle\psi|\pm\rangle=|\langle\pm|\psi\rangle|^2$ です。これは、基底で測ったときの結果の確率が、係数の絶対値の2乗になる、というボルン則（Part IV §2）と同じです。

(A-39) に、$\rho=|+\rangle\langle+|$ と $\rho=\frac12I$ を入れると、次のように違いが出ます。

| 状態 | $+$ の確率 | $-$ の確率 |
|---|---|---|
| 重ね合わせ $\lvert+\rangle$（$\rho=\lvert+\rangle\langle+\rvert$） | $\lvert\langle+\vert+\rangle\rvert^2=1$ | $\lvert\langle-\vert+\rangle\rvert^2=0$ |
| 混合状態 $\frac12I$ | $\langle+\vert\frac12I\vert+\rangle=\frac12$ | $\langle-\vert\frac12I\vert-\rangle=\frac12$ |

**なぜ密度行列とクラウス表現が必要か**：

- 結果を記録しない（忘れる）と、状態は混合状態になる場合があります。たとえば、$|+\rangle$ を $|0\rangle,|1\rangle$ の基底で測って結果を忘れると、$\frac12I$ になります（(A-31)）。混合状態は、状態ベクトルでは記述できず、密度行列なら記述できます。測定前の状態が $|0\rangle$ で、$|0\rangle,|1\rangle$ の基底で測る場合のように、結果を忘れても純粋状態のままのときもあります。
- 現実の測定には、読み出し誤差があります。後の [付録A-5-3](#A-5-3) では、射影測定のあと、確率 $\epsilon$ で結果の取り違えが起きる読み出し誤差の模型を調べます。1つの結果に至る経路が、取り違えが起きない経路と起きる経路の2つあり、経路ごとに演算子が要ります。結果のあとの状態が混合状態になる場合があり、1つの $K_m|\Phi\rangle$ では表せません。
- 環境と相互作用したあと、系だけの状態を求めるときにも同じ和が現れます。

**環境の記録を使わないとき**　系の入力を $\rho$、環境の初期状態を入力に依存しない $|0_E\rangle$ とし、初めに両者は積状態だと仮定します。全体にユニタリ行列 $U$ を掛けます。(XIII-1) の環境の基底を一つの添字 $m$ で数え、$K_m=(I\otimes{}_E\langle m|)U(I\otimes|0_E\rangle)$ と書くと、相互作用後の全体の状態は

$$
U(\rho\otimes|0_E\rangle\langle0_E|)U^\dagger
=\sum_{m,n}K_m\rho K_n^\dagger\otimes |m\rangle_E\,{}_E\langle n| .
$$

純粋入力では (XIII-1) のケットとブラの積を展開した式です。混合入力でも、各純粋状態の式に準備の確率を掛けて足せば、両辺の線形性から同じ式になります。

環境の部分トレースをとると、$\operatorname{tr}(|m\rangle_E\,{}_E\langle n|)={}_E\langle n|m\rangle_E=\delta_{nm}$ なので、$m=n$ の項だけが残ります。系の状態は $\sum_m K_m\rho K_m^\dagger$ です。環境を実際に測らなくても、この和が得られます。

**関連資料**　[環境の部分トレースと測定演算子（Part VI）](partial_trace_reduced_density_matrix.md#p6)

<a id="A-5-1-8"></a>

#### A-5-1-8. 規格化前の行列のトレースと測定確率

**結果 $m$ が出たあとの状態と、確率**：純粋状態 $\rho=|\Phi\rangle\langle\Phi|$ で、結果 $m$ が出たあとの状態を表す行列から、確率 $P(m)$ を取り出す式を求めます。

**前提**：

- $K_m\rho K_m^\dagger$ は、規格化前のケット $K_m|\Phi\rangle$ と、$K_m|\Phi\rangle$ のブラの積です（(A-27) の前半）。$\rho$ のケット側（左）に $K_m$、ブラ側（右）に $K_m^\dagger$ が掛かり、測定後のケットを $K_m|\Phi\rangle$ にすることを、ケットとブラの両方で行った形です。
- $K_m\rho K_m^\dagger$ は $d\times d$ の行列で、結果 $m$ が出たあとの状態（規格化前）を表します（(A-27)：$P(m)>0$ の結果で $K_m\rho K_m^\dagger=P(m)\,|\Phi_m\rangle\langle\Phi_m|$。$P(m)=0$ の結果では、両辺とも $0$ と約束します）。
- ケット $|a\rangle\in\mathbb C^d$（列ベクトル）とブラ $\langle b|$（行ベクトル。$|b\rangle$ の成分を複素共役にして横に並べたもの）の積 $|a\rangle\langle b|$ は、$d\times d$ の行列で、外積と呼びます。
- 結果 $m$ の確率は $P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle$ です（(A-7)）。
- トレースは対角成分の和で、計算基底 $\{|j\rangle\}$ で $\operatorname{tr}M=\sum_j\langle j|M|j\rangle$ と書けます。完全性関係は $\sum_j|j\rangle\langle j|=I$ です（(A-14)）。
- ノルムの2乗は、自分自身との内積 $\|\psi\|^2=\langle\psi|\psi\rangle$ です。

**方針**：

1. 2つのケット $|a\rangle,|b\rangle$ の外積 $|a\rangle\langle b|$ のトレースが、内積 $\langle b|a\rangle$ になることを示す（(T1)）。
2. $|a\rangle=|b\rangle=K_m|\Phi\rangle$ として $K_m\rho K_m^\dagger$ のトレースを求め、(A-7) と比べる（(T2)）。

**主張**：結果 $m$ が出たあとの状態を表す行列 $K_m\rho K_m^\dagger$ のトレースは、結果 $m$ の確率 $P(m)$ です。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\langle\Phi|K_m^\dagger K_m|\Phi\rangle=P(m)\tag{A-40}
$$

**導出**：

*(T1) 外積のトレースは内積*：$|a\rangle,|b\rangle\in\mathbb C^d$ を、任意のケットとします。トレースを計算基底で書いた式を再掲します。

$$
\operatorname{tr}M=\sum_j\langle j|M|j\rangle\qquad(\text{トレースを計算基底で書いた式：再掲})
$$

$M=|a\rangle\langle b|$ を入れます。

$$
\operatorname{tr}\big(|a\rangle\langle b|\big)=\sum_j\langle j|\big(|a\rangle\langle b|\big)|j\rangle
$$

行列の積の結合法則で、括弧を外すと、$\langle j|a\rangle$ と $\langle b|j\rangle$ の積になります。

$$
\operatorname{tr}\big(|a\rangle\langle b|\big)=\sum_j\langle j|a\rangle\langle b|j\rangle
$$

$\langle j|a\rangle$ と $\langle b|j\rangle$ は数なので、順序を入れ替えます。

$$
\operatorname{tr}\big(|a\rangle\langle b|\big)=\sum_j\langle b|j\rangle\langle j|a\rangle
$$

和を、$\langle b|$ と $|a\rangle$ の間の、$\sum_j|j\rangle\langle j|$ にまとめます。

$$
\operatorname{tr}\big(|a\rangle\langle b|\big)=\langle b|\Big(\sum_j|j\rangle\langle j|\Big)|a\rangle
$$

完全性関係 (A-14) $\sum_j|j\rangle\langle j|=I$ を使います。

$$
\operatorname{tr}\big(|a\rangle\langle b|\big)=\langle b|a\rangle\tag{A-41}
$$

これで、1（外積 $|a\rangle\langle b|$ のトレースが、内積 $\langle b|a\rangle$ になること）が示せました。

*(T2) 純粋状態の確率*：(A-27) の前半を使います。

$$
K_m\rho K_m^\dagger=K_m|\Phi\rangle\langle\Phi|K_m^\dagger=\big(K_m|\Phi\rangle\big)\big(K_m|\Phi\rangle\big)^\dagger\qquad(\text{A-27：前半の再掲})
$$

両辺のトレースを取り、右辺に (A-41) を $|a\rangle=|b\rangle=K_m|\Phi\rangle$ として使います。同じケットどうしの内積は、ノルムの2乗です（前提）。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\big\langle K_m\Phi\big|K_m\Phi\big\rangle=\big\|K_m\Phi\big\|^2
$$

(A-7) の確率の式を並べます。

$$
P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle\qquad(\text{A-7：前半の再掲})
$$

$\operatorname{tr}\big(K_m\rho K_m^\dagger\big)$ と $P(m)$ は、どちらも $\|K_m\Phi\|^2$ に等しく、(A-7) から $\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle$ なので、次の式が成り立ちます。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle=P(m)
$$

これで、2（$K_m\rho K_m^\dagger$ のトレースが、(A-7) の確率 $P(m)$ に等しいこと）が示せました。主張 (A-40) が示せました。**トレースが確率になる理由は、「外積のトレースが内積（ケットのノルムの2乗）になる」ことです。**

**数値例での確かめ**：

(A-41) を、実数の $a=(1,2)^T$、$b=(3,4)^T$ で確かめます。

$$
|a\rangle\langle b|=\begin{pmatrix}1\\2\end{pmatrix}\begin{pmatrix}3&4\end{pmatrix}=\begin{pmatrix}3&4\\6&8\end{pmatrix},\qquad\operatorname{tr}\big(|a\rangle\langle b|\big)=3+8=11,\qquad\langle b|a\rangle=3\cdot1+4\cdot2=11
$$

トレースと内積が一致し、(A-41) と一致します。

(A-40) を、1量子ビットで、$|\Phi\rangle=\frac1{\sqrt2}(|0\rangle+|1\rangle)$、$K_0=|0\rangle\langle0|=\begin{pmatrix}1&0\\0&0\end{pmatrix}$（結果 $0$ の測定演算子。射影演算子の場合）として確かめます。密度行列は、ケット $|\Phi\rangle=\frac1{\sqrt2}(1,1)^T$ とブラ $\langle\Phi|=\frac1{\sqrt2}(1,1)$ の積（列×行）です。

$$
\rho=|\Phi\rangle\langle\Phi|=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}
$$

左から $K_0$ を掛けると、$K_0$ の第2行が零なので、$\rho$ の第2行が零になります。

$$
K_0\rho=\frac12\begin{pmatrix}1&0\\0&0\end{pmatrix}\begin{pmatrix}1&1\\1&1\end{pmatrix}=\frac12\begin{pmatrix}1&1\\0&0\end{pmatrix}
$$

さらに右から $K_0^\dagger=K_0$ を掛けると、$K_0^\dagger$ の第2列が零なので、第2列が零になります。

$$
K_0\rho K_0^\dagger=\frac12\begin{pmatrix}1&1\\0&0\end{pmatrix}\begin{pmatrix}1&0\\0&0\end{pmatrix}=\frac12\begin{pmatrix}1&0\\0&0\end{pmatrix}=\frac12|0\rangle\langle0|
$$

ケットで見ても、$K_0|\Phi\rangle=\frac1{\sqrt2}|0\rangle$ で、$\big(K_0|\Phi\rangle\big)\big(K_0|\Phi\rangle\big)^\dagger=\frac1{\sqrt2}|0\rangle\cdot\frac1{\sqrt2}\langle0|=\frac12|0\rangle\langle0|$ と一致します。**結果 $0$ が出る確率は $\frac12$**（$|\Phi\rangle$ の $|0\rangle$ の係数 $\frac1{\sqrt2}$ の2乗）で、$K_0\rho K_0^\dagger$ のトレース（対角成分の和）$\frac12+0=\frac12$ に一致し、主張と一致します。

行列 $K_0\rho K_0^\dagger=\frac12|0\rangle\langle0|$ からは、測定後の状態 $|0\rangle$ と確率 $\frac12$ の両方が分かります。結果 $1$ の測定演算子 $K_1=|1\rangle\langle1|=\begin{pmatrix}0&0\\0&1\end{pmatrix}$ でも、同じ手順で計算します。左から $K_1$ を掛けると、第1行が零になります。

$$
K_1\rho=\frac12\begin{pmatrix}0&0\\0&1\end{pmatrix}\begin{pmatrix}1&1\\1&1\end{pmatrix}=\frac12\begin{pmatrix}0&0\\1&1\end{pmatrix}
$$

さらに右から $K_1^\dagger=K_1$ を掛けると、第1列が零になります。

$$
K_1\rho K_1^\dagger=\frac12\begin{pmatrix}0&0\\1&1\end{pmatrix}\begin{pmatrix}0&0\\0&1\end{pmatrix}=\frac12\begin{pmatrix}0&0\\0&1\end{pmatrix}=\frac12|1\rangle\langle1|
$$

確率は同じ $\frac12$ ですが、測定後の状態は $|1\rangle$ です。確率 $\frac12$ という数だけからは、測定後の状態は分からないので、状態を保つには、行列の形で持つ必要があります。

**アンサンブルの場合と、確率の和**：(A-40) は、純粋状態 $\rho=|\Phi\rangle\langle\Phi|$ についての式です。$\rho$ をアンサンブルの密度行列に広げたときの、$K_m\rho K_m^\dagger$ のトレースと、すべての結果にわたるトレースの和を求めます。

**前提**：

- $\rho$ は、アンサンブル $\{p_j,|\psi_j\rangle\}$ の密度行列 $\rho_{\mathrm{ens}}$ です：$\rho=\rho_{\mathrm{ens}}=\sum_jp_j|\psi_j\rangle\langle\psi_j|$（(A-29)。$p_j\ge0$、$\sum_jp_j=1$。$|\psi_j\rangle$ は規格化された状態ベクトル）。(A-40) の純粋状態 $\rho=|\Phi\rangle\langle\Phi|$ は、$j$ が1つで、$p_1=1$、$|\psi_1\rangle=|\Phi\rangle$ の場合です。
- アンサンブルでは、確率 $p_j$ で状態 $|\psi_j\rangle$ にあります。状態 $|\psi_j\rangle$ で結果 $m$ が出る確率は、(A-7) で $|\Phi\rangle=|\psi_j\rangle$ とした $\|K_m\psi_j\|^2$ です。全確率の法則から、アンサンブルで結果 $m$ が出る確率は、$\sum_jp_j\,\|K_m\psi_j\|^2$ です。
- $K_m|\Phi\rangle\langle\Phi|K_m^\dagger=\big(K_m|\Phi\rangle\big)\big(K_m|\Phi\rangle\big)^\dagger$ です（(A-27) の前半）。
- 外積のトレースは内積です：$\operatorname{tr}\big(|a\rangle\langle b|\big)=\langle b|a\rangle$（(A-41)）。
- ノルムの2乗は、自分自身との内積 $\|\psi\|^2=\langle\psi|\psi\rangle$ です。
- トレースの線形性：行列の和のトレースは、各行列のトレースの和です。行列を数倍したもののトレースは、トレースの数倍です。
- (A-16)：任意の行列 $S,T$ で $\operatorname{tr}(ST)=\operatorname{tr}(TS)$ です（トレースの巡回性）。
- (A-6)：$\sum_mK_m^\dagger K_m=I$ です。

**方針**：

1. $K_m\rho K_m^\dagger$ に (A-29) の $\rho$ を入れ、トレースの線形性で、$|\psi_j\rangle$ ごとの項に分け、各項に (A-41) を使う（(T3)）。
2. (A-16) で、$K_m$ を右端へ移し、続けて $\rho$ を右端へ移して、$\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)$ の形にする（(T4)）。
3. (T4) の形を $m$ で足し、(A-6) を使い、$\operatorname{tr}\rho=1$ を求めて使う（(T5)）。

**主張**：

アンサンブルでも、$K_m\rho K_m^\dagger$ のトレースは、結果 $m$ の確率（各状態 $|\psi_j\rangle$ で結果 $m$ が出る確率の、重み $p_j$ による平均）です。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\sum_jp_j\,\|K_m\psi_j\|^2\tag{A-42}
$$

$K_m\rho K_m^\dagger$ のトレースは、$K_m^\dagger K_m$ と $\rho$ の積のトレースに等しいです。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\operatorname{tr}\big(\rho K_m^\dagger K_m\big)=\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)\tag{A-43}
$$

すべての結果 $m$ にわたって、$K_m\rho K_m^\dagger$ のトレースを足すと、$1$ です。

$$
\sum_m\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=1\tag{A-44}
$$

**導出**：

*(T3) アンサンブルの場合の確率*：(A-29) の $\rho$ を $K_m\rho K_m^\dagger$ に入れ、行列の積の分配法則で、$K_m$ と $K_m^\dagger$ を、和の中に入れます。

$$
K_m\rho K_m^\dagger=\sum_jp_j\,K_m|\psi_j\rangle\langle\psi_j|K_m^\dagger
$$

両辺のトレースを取り、トレースの線形性で、和と $p_j$ を、トレースの外に出します。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\sum_jp_j\operatorname{tr}\big(K_m|\psi_j\rangle\langle\psi_j|K_m^\dagger\big)
$$

各項の行列は、(A-27) の前半の $|\Phi\rangle$ を $|\psi_j\rangle$ に置き換えたものです。$(K_m|\psi_j\rangle)^\dagger=\langle\psi_j|K_m^\dagger$ なので、ケット $K_m|\psi_j\rangle$ と、$K_m|\psi_j\rangle$ のブラの積です。

$$
K_m|\psi_j\rangle\langle\psi_j|K_m^\dagger=\big(K_m|\psi_j\rangle\big)\big(K_m|\psi_j\rangle\big)^\dagger
$$

トレースを取り、(A-41) を $|a\rangle=|b\rangle=K_m|\psi_j\rangle$ として使います。同じケットどうしの内積は、ノルムの2乗です。

$$
\operatorname{tr}\big(K_m|\psi_j\rangle\langle\psi_j|K_m^\dagger\big)=\big\langle K_m\psi_j\big|K_m\psi_j\big\rangle=\big\|K_m\psi_j\big\|^2
$$

和の各項のトレースを、$\|K_m\psi_j\|^2$ に置き換えます。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\sum_jp_j\,\|K_m\psi_j\|^2
$$

右辺は、前提の、アンサンブルで結果 $m$ が出る確率です。これで、1（アンサンブルでも、$K_m\rho K_m^\dagger$ のトレースが、結果 $m$ の確率になること）が示せました。

*(T4) トレースの巡回性*：(A-16) を、$S=K_m$、$T=\rho K_m^\dagger$ として使います。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\operatorname{tr}\big(\rho K_m^\dagger K_m\big)
$$

(A-16) を、もう一度、$S=\rho$、$T=K_m^\dagger K_m$ として使います。

$$
\operatorname{tr}\big(\rho K_m^\dagger K_m\big)=\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)
$$

したがって、$\operatorname{tr}\big(K_m\rho K_m^\dagger\big)$ は、次のように書き換えられます。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\operatorname{tr}\big(\rho K_m^\dagger K_m\big)=\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)
$$

これで、2（$K_m\rho K_m^\dagger$ のトレースが、$K_m^\dagger K_m$ と $\rho$ の積のトレースに等しいこと）が示せました。

*(T5) 確率の和*：(T4) の $\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)$ を、$m$ で足します。

$$
\sum_m\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\sum_m\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)
$$

トレースの線形性で、和を、トレースの中に入れます。

$$
\sum_m\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)=\operatorname{tr}\Big(\sum_mK_m^\dagger K_m\,\rho\Big)
$$

行列の積の分配法則で、右端の $\rho$ を、和の外にくくり出します。

$$
\operatorname{tr}\Big(\sum_mK_m^\dagger K_m\,\rho\Big)=\operatorname{tr}\Big(\Big[\sum_mK_m^\dagger K_m\Big]\rho\Big)
$$

(A-6) $\sum_mK_m^\dagger K_m=I$ を使います。

$$
\sum_m\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\operatorname{tr}\rho
$$

$\operatorname{tr}\rho$ を求めます。(A-29) の $\rho$ にトレースの線形性を使い、各項に (A-41)（$|a\rangle=|b\rangle=|\psi_j\rangle$）を使います。

$$
\operatorname{tr}\rho=\sum_jp_j\operatorname{tr}\big(|\psi_j\rangle\langle\psi_j|\big)=\sum_jp_j\langle\psi_j|\psi_j\rangle
$$

$|\psi_j\rangle$ は規格化されているので $\langle\psi_j|\psi_j\rangle=1$ で、確率の和は $\sum_jp_j=1$ です。

$$
\operatorname{tr}\rho=\sum_jp_j=1
$$

$\operatorname{tr}\rho=1$ を入れます。

$$
\sum_m\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=1
$$

これで、3（すべての結果 $m$ にわたって、$K_m\rho K_m^\dagger$ のトレースを足すと $1$ になること）が示せました。主張 (A-42)〜(A-44) が示せました。

**数値例での確かめ**：

1量子ビットで、$|0\rangle$ と $|+\rangle$ を確率 $\frac12$ ずつ混ぜたアンサンブル（$p_1=p_2=\frac12$、$|\psi_1\rangle=|0\rangle$、$|\psi_2\rangle=|+\rangle$）と、$K_0=|0\rangle\langle0|$、$K_1=|1\rangle\langle1|$（$K_0^\dagger K_0=K_0$、$K_1^\dagger K_1=K_1$ で、$K_0+K_1=I$ なので、(A-6) を満たします）で確かめます。$|+\rangle\langle+|=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$ なので、密度行列は次のとおりです。

$$
\rho=\frac12|0\rangle\langle0|+\frac12|+\rangle\langle+|=\frac12\begin{pmatrix}1&0\\0&0\end{pmatrix}+\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix}=\frac14\begin{pmatrix}3&1\\1&1\end{pmatrix}
$$

左から $K_0$ を掛けると、$K_0$ の第2行が零なので、$\rho$ の第2行が零になります。さらに右から $K_0^\dagger=K_0$ を掛けると、$K_0^\dagger$ の第2列が零なので、第2列が零になります。

$$
K_0\rho=\frac14\begin{pmatrix}3&1\\0&0\end{pmatrix},\qquad K_0\rho K_0^\dagger=\frac14\begin{pmatrix}3&0\\0&0\end{pmatrix}
$$

(A-42) の左辺は $\operatorname{tr}\big(K_0\rho K_0^\dagger\big)=\frac34$ です。右辺は、$K_0|0\rangle=|0\rangle$、$K_0|+\rangle=\frac1{\sqrt2}|0\rangle$ から、次のとおりです。

$$
\sum_jp_j\,\|K_0\psi_j\|^2=\frac12\cdot1+\frac12\cdot\frac12=\frac34
$$

左辺と右辺が一致し、(A-42) と一致します。

(A-43) の右端は、$K_0^\dagger K_0=K_0$ なので、$\operatorname{tr}\big(K_0^\dagger K_0\,\rho\big)=\operatorname{tr}\big(K_0\rho\big)=\frac34$ です。行列 $K_0\rho$ と $K_0\rho K_0^\dagger$ は、$(1,2)$ 成分（$\frac14$ と $0$）が違いますが、トレースは一致し、(A-43) と一致します。

結果 $1$ では、$K_1=|1\rangle\langle1|=\begin{pmatrix}0&0\\0&1\end{pmatrix}$ を、結果 $0$ と同じ手順で掛けます。左から掛けると第1行が、右から掛けると第1列が零になります。

$$
K_1\rho=\frac14\begin{pmatrix}0&0\\1&1\end{pmatrix},\qquad K_1\rho K_1^\dagger=\frac14\begin{pmatrix}0&0\\0&1\end{pmatrix}
$$

トレースは $\frac14$ です（右辺は $\frac12\cdot0+\frac12\cdot\frac12=\frac14$）。2つの結果のトレースの和は $\frac34+\frac14=1$ で、(A-44) と一致します。

(A-42) と (A-43) から、結果 $m$ の確率は $\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)$ と書けます。確率の分布であるための2つの条件（各結果の値が $0$ 以上であること、すべての結果にわたる和が $1$ であること）を確かめます。

$0$ 以上であることを確かめます。(A-43) で積の順序を戻し、(A-42) を使います。(A-42) の右辺は、$0$ 以上の数 $\|K_m\psi_j\|^2$ に、$0$ 以上の重み $p_j$ を掛けて足したものなので、$0$ 以上です。

$$
\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)=\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\sum_jp_j\,\|K_m\psi_j\|^2\ge0
$$

和が $1$ であることを確かめます。(A-43) で積の順序を戻し、(A-44) を使います。

$$
\sum_m\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)=\sum_m\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=1
$$

**$\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)$ は、$0$ 以上であること（(A-42) から）と、すべての結果にわたる和が $1$ であること（(A-44) から）の両方を満たすので、確率の分布になっています。**

$K_m^\dagger K_m$ は、確率の式 $\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)$ と、条件 (A-6) の両方に現れます。次の A-5-2 節で、$K_m^\dagger K_m$ に名前を付けます。

<a id="A-5-2"></a>

### A-5-2. POVM とは

**POVM の定義**：(A-6) $\sum_mK_m^\dagger K_m=I$ を満たす測定演算子の組 $\{K_m\}$ から、結果 $m$ ごとに、次の行列 $E_m$ を作ります。

$$
E_m:=K_m^\dagger K_m
$$

組 $\{E_m\}$ を **POVM**（正作用素値測度、Positive Operator-Valued Measure）と呼びます。$K_m\in\mathbb C^{d\times d}$ なので、$E_m$ も $d\times d$ の行列です。

**$E_m$ の2つの性質**

**前提**：

- 共役転置は、転置して、複素共役を取る操作です。行列 $S$ の $(r,s)$ 成分を $S_{rs}$ と書くと、$(S^\dagger)_{rs}=(S_{sr})^\ast$ です（添字 $r,s,t$ は、成分の番号にだけ使います）。2回行うと元に戻ります（$(S^\dagger)^\dagger=S$）。
- ケット $|v\rangle\in\mathbb C^d$ は $d\times1$ の行列で、ブラ $\langle v|$ は、$|v\rangle$ の共役転置 $\big(|v\rangle\big)^\dagger$ です。
- 行列 $S$ がエルミートとは、$S^\dagger=S$ のことです。
- 零でないケット $|v\rangle$ と複素数 $\lambda$ が $E_m|v\rangle=\lambda|v\rangle$ を満たすとき、$|v\rangle$ を $E_m$ の固有ベクトル、$\lambda$ を固有値と呼びます。
- ノルムの2乗は、自分自身との内積で、$0$ 以上です（$\|v\|^2=\langle v|v\rangle\ge0$）。$|v\rangle\neq0$ なら $\|v\|^2>0$ です。
- (A-6)：$\sum_mK_m^\dagger K_m=I$ です。

**方針**：

1. 積の共役転置が、順序を逆にした共役転置の積になること（$(ST)^\dagger=T^\dagger S^\dagger$）を、成分で示す（(P1)）。
2. (P1) で、$E_m^\dagger=E_m$ を示す（(P2)）。
3. (P1) で、$\langle v|E_m|v\rangle=\|K_mv\|^2$ を示し、固有ベクトルに使って、固有値が $0$ 以上であることを示す（(P3)）。
4. (A-6) から、$\sum_mE_m=I$ を示す（(P4)）。

**主張**：各 $E_m$ は、エルミートで、固有値が $0$ 以上です。また、$E_m$ を、すべての結果 $m$ にわたって足すと、単位行列です（2つを合わせて、$E_m$ の2つの性質と呼びます）。

$$
E_m^\dagger=E_m,\qquad E_m|v\rangle=\lambda|v\rangle\ (|v\rangle\neq0)\ \text{なら}\ \lambda\ge0,\qquad\sum_mE_m=I
$$

**導出**：

*(P1) 積の共役転置*：(IV-6)と、(A-27) の前半で使っている式を、成分で示します。$S$ を $n_1\times n_2$、$T$ を $n_2\times n_3$ の行列とします（$S$ の列の数と $T$ の行の数が等しいので、積 $ST$ が定義できます）。$(ST)^\dagger$ は $n_3\times n_1$ の行列で、成分の添字は $r=1,\dots,n_3$、$s=1,\dots,n_1$、積の和の添字は $t=1,\dots,n_2$ です。共役転置の定義から、$(ST)^\dagger$ の $(r,s)$ 成分は、$ST$ の $(s,r)$ 成分の複素共役です。

$$
\big((ST)^\dagger\big)_{rs}=\big((ST)_{sr}\big)^\ast
$$

行列の積の成分 $(ST)_{sr}=\sum_tS_{st}T_{tr}$ を入れます。

$$
\big((ST)^\dagger\big)_{rs}=\Big(\sum_tS_{st}T_{tr}\Big)^\ast
$$

和の複素共役は複素共役の和で、積の複素共役は複素共役の積です。

$$
\big((ST)^\dagger\big)_{rs}=\sum_t(S_{st})^\ast(T_{tr})^\ast
$$

数の積の順序を入れ替えます。

$$
\big((ST)^\dagger\big)_{rs}=\sum_t(T_{tr})^\ast(S_{st})^\ast
$$

共役転置の定義から $(T_{tr})^\ast=(T^\dagger)_{rt}$、$(S_{st})^\ast=(S^\dagger)_{ts}$ です。右辺の2つの数を置き換えます。

$$
\big((ST)^\dagger\big)_{rs}=\sum_t(T^\dagger)_{rt}(S^\dagger)_{ts}
$$

右辺は、行列の積の成分の定義で、$T^\dagger$ と $S^\dagger$ の積の $(r,s)$ 成分です。

$$
\big((ST)^\dagger\big)_{rs}=\big(T^\dagger S^\dagger\big)_{rs}
$$

すべての成分が等しいので、次の式が成り立ちます。

$$
(ST)^\dagger=T^\dagger S^\dagger
$$

これで、1（積の共役転置が、順序を逆にした共役転置の積になること）が示せました。

*(P2) エルミート*：(P1) を、$S=K_m^\dagger$、$T=K_m$ として使います。

$$
E_m^\dagger=\big(K_m^\dagger K_m\big)^\dagger=K_m^\dagger\big(K_m^\dagger\big)^\dagger
$$

共役転置を2回行うと元に戻る（$(K_m^\dagger)^\dagger=K_m$）ので、定義 $E_m=K_m^\dagger K_m$ に戻ります。

$$
E_m^\dagger=K_m^\dagger K_m=E_m
$$

これで、2（$E_m$ がエルミートであること）が示せました。

*(P3) 固有値が $0$ 以上*：$|v\rangle\in\mathbb C^d$ を、任意のケットとします。(P1) を、$S=K_m$、$T=|v\rangle$ として使うと、ケット $K_m|v\rangle$ のブラが求まります。

$$
\big(K_m|v\rangle\big)^\dagger=\big(|v\rangle\big)^\dagger K_m^\dagger=\langle v|K_m^\dagger
$$

ケット $K_m|v\rangle$ のブラは、(A-7) の確率の式で $|\Phi\rangle$ を $|v\rangle$ に置き換えた式を確かめるのに使います。(A-7) の確率の式を再掲します。

$$
P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle\qquad(\text{A-7：前半の再掲})
$$

右端の $\langle\Phi|K_m^\dagger K_m|\Phi\rangle$ の $K_m^\dagger K_m$ を、定義 $E_m:=K_m^\dagger K_m$ で、$E_m$ に置き換えます。

$$
P(m)=\langle\Phi|E_m|\Phi\rangle
$$

固有値 $\lambda$ を調べるには、$\langle\Phi|E_m|\Phi\rangle$ の $|\Phi\rangle$ の位置に固有ベクトル $|v\rangle$ を入れ、$E_m|v\rangle$ を $\lambda|v\rangle$ に置き換えます（方針 3）。(A-7) の $|\Phi\rangle$ は規格化された状態ベクトルですが、固有ベクトルの定義（前提）が求めるのは $|v\rangle\neq0$ だけで、規格化されているとは限りません。固有ベクトルに使えるように、$|\Phi\rangle$ を、任意のケット $|v\rangle$ に置き換えた $\langle v|E_m|v\rangle$ を考えます。

$|v\rangle$ が規格化されていれば、$\langle v|E_m|v\rangle$ は、状態 $|v\rangle$ で結果 $m$ が出る確率で、$0$ 以上です（A-5-1 の最後の式 $\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)=\sum_jp_j\,\|K_m\psi_j\|^2\ge0$ で、$j$ が1つ、$p_1=1$、$|\psi_1\rangle=|v\rangle$ の場合）。規格化されていない（$\langle v|v\rangle\neq1$）ときは、確率ではありません。(A-7) の直後の確率の和の式で、$|\Phi\rangle$ を $|v\rangle$ に置き換えて、$m$ で足した和を求めます。行列の積の分配法則で、和を $\langle v|$ と $|v\rangle$ の間に入れます。

$$
\sum_m\langle v|K_m^\dagger K_m|v\rangle=\Big\langle v\Big|\Big(\sum_mK_m^\dagger K_m\Big)\Big|v\Big\rangle
$$

(A-6) から、真ん中の和は $I$ です。$m$ で足した和は $\|v\|^2$ で、$1$ ではありません。

$$
\sum_m\langle v|K_m^\dagger K_m|v\rangle=\langle v|v\rangle=\|v\|^2
$$

確率でなくても、(A-7) の確率の2つの形 $\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle$ と同じ形の等式が成り立つことを、(P1) で求めた $K_m|v\rangle$ のブラ $\big(K_m|v\rangle\big)^\dagger=\langle v|K_m^\dagger$ で確かめます。左辺の $E_m$ に、定義 $E_m=K_m^\dagger K_m$ を戻します。

$$
\langle v|E_m|v\rangle=\langle v|K_m^\dagger K_m|v\rangle
$$

$\langle v|K_m^\dagger$ を $\big(K_m|v\rangle\big)^\dagger$ に置き換えると、同じケット $K_m|v\rangle$ どうしの内積で、ノルムの2乗です。ノルムの2乗は $0$ 以上です。

$$
\langle v|E_m|v\rangle=\big(K_m|v\rangle\big)^\dagger\big(K_m|v\rangle\big)=\|K_mv\|^2\ge0
$$

$|v\rangle$ を、固有値 $\lambda$ の固有ベクトル（$E_m|v\rangle=\lambda|v\rangle$、$|v\rangle\neq0$）とします。$\langle v|E_m|v\rangle$ の $E_m|v\rangle$ を $\lambda|v\rangle$ に置き換え、内積がケットについて線形であることから、数 $\lambda$ を内積の外に出します。

$$
\langle v|E_m|v\rangle=\lambda\langle v|v\rangle=\lambda\|v\|^2
$$

2つの式から、$\lambda\|v\|^2=\|K_mv\|^2$ です。$|v\rangle\neq0$ なので $\|v\|^2>0$ で、両辺を $\|v\|^2$ で割ります。分子 $\|K_mv\|^2$ は $0$ 以上、分母 $\|v\|^2$ は正なので、商は $0$ 以上です。

$$
\lambda=\frac{\|K_mv\|^2}{\|v\|^2}\ge0
$$

これで、3（$E_m$ の固有値が $0$ 以上であること）が示せました。

*(P4) 和*：$E_m=K_m^\dagger K_m$ を $m$ で足します。

$$
\sum_mE_m=\sum_mK_m^\dagger K_m
$$

(A-6) から、右辺は $I$ です。

$$
\sum_mE_m=I
$$

これで、4（$E_m$ をすべての結果にわたって足すと、単位行列になること）が示せました。$E_m$ の2つの性質が示せました。

**数値例での確かめ**：

$K_m$ 自体がエルミートでなくても $E_m$ はエルミートになることを確かめる例として、1量子ビットで、$K_0=|+\rangle\langle0|$、$K_1=|+\rangle\langle1|$ とします。$|+\rangle=\frac1{\sqrt2}(1,1)^T$ なので、行列は次のとおりです。

$$
K_0=\frac1{\sqrt2}\begin{pmatrix}1&0\\1&0\end{pmatrix},\qquad K_1=\frac1{\sqrt2}\begin{pmatrix}0&1\\0&1\end{pmatrix}
$$

$K_0^\dagger=\frac1{\sqrt2}\begin{pmatrix}1&1\\0&0\end{pmatrix}$ は $K_0$ と違うので、$K_0$ はエルミートではありません。$E_0$ を求めます。

$$
E_0=K_0^\dagger K_0=\frac12\begin{pmatrix}1&1\\0&0\end{pmatrix}\begin{pmatrix}1&0\\1&0\end{pmatrix}=\frac12\begin{pmatrix}2&0\\0&0\end{pmatrix}=\begin{pmatrix}1&0\\0&0\end{pmatrix}
$$

$E_1$ も同じ手順で求めます。$K_1^\dagger=\frac1{\sqrt2}\begin{pmatrix}0&0\\1&1\end{pmatrix}$ です。

$$
E_1=K_1^\dagger K_1=\frac12\begin{pmatrix}0&0\\1&1\end{pmatrix}\begin{pmatrix}0&1\\0&1\end{pmatrix}=\frac12\begin{pmatrix}0&0\\0&2\end{pmatrix}=\begin{pmatrix}0&0\\0&1\end{pmatrix}
$$

$E_0,E_1$ は実数の対角行列なので、エルミートで、固有値は対角成分の $1$ と $0$ で、$0$ 以上です。和は $E_0+E_1=I$ です。$K_0$ がエルミートでなくても、$E_0$ はエルミートで、主張と一致します。

(P3) の式を、$|v\rangle=(1,2)^T$ で確かめます。$\langle v|E_0|v\rangle=1\cdot1\cdot1=1$ です。$K_0|v\rangle=\frac1{\sqrt2}(1,1)^T$ なので、$\|K_0v\|^2=\frac12+\frac12=1$ で、一致します。

<a id="A-5-2-1"></a>

#### A-5-2-1. 効果と状態更新を分ける

**確率と測定後の状態は、$E_m$ と $K_m$ のどちらで決まるか**：結果の確率と測定後の状態が、$E_m$ と $K_m$ のどちらで決まるかを調べます。

**前提**：

- 純粋状態 $|\Phi\rangle$ では、結果 $m$ の確率は $P(m)=\langle\Phi|K_m^\dagger K_m|\Phi\rangle$ で、$P(m)>0$ の結果の測定後の状態は $|\Phi_m\rangle=K_m|\Phi\rangle/\sqrt{P(m)}$ です（(A-7)）。
- アンサンブルの密度行列 $\rho$ では、結果 $m$ の確率は $\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)$ です（(A-42)、(A-43)）。
- $d\times d$ の行列 $W$ がユニタリとは、$W^\dagger W=I$ のことです（付録A-1）。
- (P1)：$(ST)^\dagger=T^\dagger S^\dagger$ です。
- 絶対値が $1$ の複素数（全体の位相）を掛けても、状態は変わりません（(A-5) のあと）。

**方針**：

1. 確率の式に $K_m^\dagger K_m=E_m$ を入れ、$K_m$ が $E_m$ の形でしか現れないことを確かめる。
2. 結果 $m$ ごとに、$d\times d$ のユニタリ行列 $W_m$ を選び、$K_m$ を $W_mK_m$ に置き換えたときの $E_m$ と、測定後の状態を求める。

**主張**：

1. 結果 $m$ の確率は、$E_m$ だけで決まります。

$$
P(m)=\langle\Phi|E_m|\Phi\rangle,\qquad\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)=\operatorname{tr}\big(E_m\rho\big)
$$

2. $K_m$ を $W_mK_m$ に置き換えても、$E_m$ と確率は変わりません。$P(m)>0$ の結果の測定後の状態は $W_m|\Phi_m\rangle$ になり、変わることがあります。

$$
\big(W_mK_m\big)^\dagger\big(W_mK_m\big)=E_m,\qquad\frac{W_mK_m|\Phi\rangle}{\sqrt{P(m)}}=W_m|\Phi_m\rangle
$$

**導出**：

*確率*：(A-7) の確率の式に、$K_m^\dagger K_m=E_m$ を入れます。

$$
P(m)=\langle\Phi|K_m^\dagger K_m|\Phi\rangle=\langle\Phi|E_m|\Phi\rangle
$$

(A-43) の右端の式にも、同じく入れます。

$$
\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)=\operatorname{tr}\big(E_m\rho\big)
$$

右辺には $E_m$ だけが現れ、$K_m$ 自体は現れません。これで、1（結果 $m$ の確率が、$E_m$ だけで決まること）が示せました。

*$W_m$ による置き換え*：(P1) を、$S=W_m$、$T=K_m$ として使うと、$\big(W_mK_m\big)^\dagger=K_m^\dagger W_m^\dagger$ です。

$$
\big(W_mK_m\big)^\dagger\big(W_mK_m\big)=K_m^\dagger W_m^\dagger W_mK_m
$$

$W_m$ はユニタリなので、真ん中の $W_m^\dagger W_m$ は $I$ で、$E_m$ の定義に戻ります。

$$
\big(W_mK_m\big)^\dagger\big(W_mK_m\big)=K_m^\dagger K_m=E_m
$$

$m$ で足すと、(A-6) から、組 $\{W_mK_m\}$ も (A-6) を満たす測定演算子の組です。

$$
\sum_m\big(W_mK_m\big)^\dagger\big(W_mK_m\big)=\sum_mE_m=I
$$

$E_m$ が同じなので、1 から、確率 $P(m)$ も同じです。測定後の状態は、(A-7) の $K_m$ を $W_mK_m$ に置き換えたものです。数 $1/\sqrt{P(m)}$ は行列 $W_m$ と可換なので、$W_m$ を前に出し、(A-7) の $|\Phi_m\rangle$ にまとめます。

$$
\frac{W_mK_m|\Phi\rangle}{\sqrt{P(m)}}=W_m\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}=W_m|\Phi_m\rangle
$$

これで、2（$K_m$ を $W_mK_m$ に置き換えても $E_m$ と確率は変わらず、測定後の状態は $W_m|\Phi_m\rangle$ になること）が示せました。$W_m|\Phi_m\rangle$ が $|\Phi_m\rangle$ と違う状態になる例を、次の数値例で確かめます。

**数値例での確かめ**：

$Z$ 測定の測定演算子 $|0\rangle\langle0|$、$|1\rangle\langle1|$ と、$E_m$ の性質の数値例の $K_0=|+\rangle\langle0|$、$K_1=|+\rangle\langle1|$ を比べます。

$K_m=|+\rangle\langle m|$ は、$Z$ 測定の $|m\rangle\langle m|$ に、$|m\rangle$ を $|+\rangle$ に移すユニタリ行列 $W_m$ を左から掛けた形 $W_m|m\rangle\langle m|$ です。$W_0,W_1$ を選び、ユニタリであることを確かめます。$W_0$ には、アダマールゲート $H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ を選びます。$H$ は実数の対称行列なので、$H^\dagger=H$ です。

$$
H^\dagger H=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}1&1\\1&-1\end{pmatrix}=\frac12\begin{pmatrix}2&0\\0&2\end{pmatrix}=I
$$

$W_1$ には、次の行列を選びます。

$$
W_1=\frac1{\sqrt2}\begin{pmatrix}1&1\\-1&1\end{pmatrix}
$$

$W_1$ は実数の行列なので、$W_1^\dagger$ は転置です。

$$
W_1^\dagger W_1=\frac12\begin{pmatrix}1&-1\\1&1\end{pmatrix}\begin{pmatrix}1&1\\-1&1\end{pmatrix}=\frac12\begin{pmatrix}2&0\\0&2\end{pmatrix}=I
$$

$H|0\rangle$ は $H$ の第1列、$W_1|1\rangle$ は $W_1$ の第2列です。

$$
H|0\rangle=\tfrac1{\sqrt2}(1,1)^T=|+\rangle,\qquad W_1|1\rangle=\tfrac1{\sqrt2}(1,1)^T=|+\rangle
$$

$W_0=H$ とすると、$W_0|0\rangle\langle0|=|+\rangle\langle0|=K_0$、$W_1|1\rangle\langle1|=|+\rangle\langle1|=K_1$ です。

$Z$ 測定の $E_m$ を求めます。(P1) を $S=|m\rangle$、$T=\langle m|$ として使うと、$\big(|m\rangle\langle m|\big)^\dagger=\big(\langle m|\big)^\dagger\big(|m\rangle\big)^\dagger=|m\rangle\langle m|$ です。$\langle m|m\rangle=1$ を使います。

$$
\big(|m\rangle\langle m|\big)^\dagger|m\rangle\langle m|=|m\rangle\langle m|m\rangle\langle m|=|m\rangle\langle m|
$$

$Z$ 測定の $E_0=|0\rangle\langle0|$、$E_1=|1\rangle\langle1|$ は、$E_m$ の性質の数値例の $E_0,E_1$ と同じです。

$|\Phi\rangle=\alpha|0\rangle+\beta|1\rangle$（$\alpha,\beta\in\mathbb C$、$|\alpha|^2+|\beta|^2=1$、$\alpha\neq0$）とします。$E_0$ が同じなので、どちらの測定でも、結果 $0$ の確率は $\langle\Phi|E_0|\Phi\rangle=|\alpha|^2$ です。$\langle0|\Phi\rangle=\alpha$ なので、規格化前の測定後の状態は、次のとおりです。

$$
|0\rangle\langle0|\Phi\rangle=\alpha\,|0\rangle,\qquad K_0|\Phi\rangle=|+\rangle\langle0|\Phi\rangle=\alpha\,|+\rangle
$$

$\sqrt{P(0)}=|\alpha|$ で割ると、測定後の状態は次のとおりです。

$$
Z\ \text{測定}:\ \frac{\alpha}{|\alpha|}|0\rangle,\qquad K_0=|+\rangle\langle0|:\ \frac{\alpha}{|\alpha|}|+\rangle
$$

$\frac{\alpha}{|\alpha|}$ は全体の位相で、状態を変えません。$|+\rangle=\frac1{\sqrt2}(|0\rangle+|1\rangle)$ は $|1\rangle$ の成分を持つので、$|0\rangle$ の数倍ではなく、2つの測定後の状態は違います。

たとえば $|\Phi\rangle=|+\rangle$（$\alpha=\beta=\frac1{\sqrt2}$）では、結果 $0$ の確率と、2つの測定後の状態は次のとおりです。

$$
P(0)=\Big|\tfrac1{\sqrt2}\Big|^2=\tfrac12,\qquad\frac{|0\rangle\langle0|+\rangle}{\sqrt{1/2}}=|0\rangle,\qquad\frac{K_0|+\rangle}{\sqrt{1/2}}=\frac{\frac1{\sqrt2}|+\rangle}{\frac1{\sqrt2}}=|+\rangle
$$

確率は同じで、測定後の状態は違い、主張と一致します。

**入力レジスタの射影測定の場合**：入力レジスタの射影測定は、結果 $m$ を入力の値 $x$ とし、$K_m=M_x$（$M_x=P_x\otimes I$）とする場合です。(IV-5) をテンソル積の計算でも確かめます。補題3 $(A\otimes B)^\dagger=A^\dagger\otimes B^\dagger$ で共役転置を各因子に分け、(A-1) $(A\otimes B)(A'\otimes B')=AA'\otimes BB'$ で積を各因子の積にし、$P_x^\dagger=P_x$、$P_x^2=P_x$、$I^\dagger=I$、$I^2=I$ を使います。

$$
(P_x\otimes I)^\dagger(P_x\otimes I)=(P_x^\dagger\otimes I^\dagger)(P_x\otimes I)=P_x^\dagger P_x\otimes I^\dagger I=P_x\otimes I\qquad(\text{(IV-5) をテンソル積で表示})
$$

$M_x=P_x\otimes I$ なので、入力レジスタの射影測定では、$E_m$ は測定演算子 $M_x$ に等しいです。

$$
E_m=M_x^\dagger M_x=M_x
$$

<a id="A-5-2-2"></a>

#### A-5-2-2. 半正定値行列の平方根による構成

(XII-2c) では平方完成を使い、効果ごとに上三角行列を作りました。ここでは (A-8c)、(A-12a) が使えるので、同じ効果に対して行列自体が半正定値となる測定演算子を選びます。確率が一致することと、状態の更新が一致することを分けて確かめます。

**$E_m$ から測定演算子を作る**：$E_m$ の2つの性質を満たす行列の組 $\{E_m\}$ が与えられたとき、$G_m^\dagger G_m=E_m$ を満たし、組 $\{G_m\}$ が測定演算子の組になる行列 $G_m$ を作ります。$G_m$ は、与えられた $E_m$ から新しく定める行列なので、(A-6)・(A-7) と、POVM の定義 $E_m:=K_m^\dagger K_m$ の測定演算子 $K_m$ とは別の文字を使います。

**前提**：

- 各 $E_m$ は $d\times d$ のエルミート行列で、固有値が $0$ 以上です。$\sum_mE_m=I$ です。
- スペクトル分解 (A-8c)、(A-12a)：エルミート行列 $E_m$ は、固有値 $\lambda_j\in\mathbb R$ と、正規直交な固有ベクトル $|u_j\rangle$（$j,k=1,\dots,d$ で $\langle u_j|u_k\rangle=\delta_{jk}$。$\delta_{jk}$ は $j=k$ で $1$、それ以外で $0$）で、$E_m=\sum_j\lambda_j|u_j\rangle\langle u_j|$ と書けます。$\lambda_j$ と $|u_j\rangle$ は $m$ に依存し得ます。
- 共役転置は、和を和に移し、数倍を、複素共役の数倍に移します（$(cS)^\dagger=c^\ast S^\dagger$）。
- (P1)：$(ST)^\dagger=T^\dagger S^\dagger$ です。

**方針**：

1. エルミートな $G_m$ なら $G_m^\dagger G_m=G_m^2$ なので、$G_m^2=E_m$ となるエルミート行列を、スペクトル分解の固有値を平方根にして作る（*$E_m$ と $G_m$ の固有ベクトルと固有値*、*エルミート*）。
2. $G_m^\dagger G_m=E_m$ を確かめ、$m$ で足して、(A-6) の $K_m$ を $G_m$ に置き換えた式を確かめる（*$G_m^\dagger G_m=E_m$*、*$\sum_mG_m^\dagger G_m=I$*）。

**主張**：次の $G_m$（$E_m$ の平方根）は、エルミートで、$G_m^\dagger G_m=E_m$ を満たし、組 $\{G_m\}$ は (A-6) の $K_m$ を $G_m$ に置き換えた式を満たします。組 $\{G_m\}$ は測定演算子の組です。

$$
G_m:=\sum_j\sqrt{\lambda_j}\,|u_j\rangle\langle u_j|,\qquad G_m^\dagger G_m=E_m,\qquad\sum_mG_m^\dagger G_m=I.\tag{A-44a}
$$

$G_m$ についての主張と、「$E_m$ の2つの性質」の主張（(P1)〜(P4)）を合わせると、次のことが言えます。任意の測定演算子の組 $\{K_m\}$（POVM の定義の $K_m$ と同じく任意の組で、$G_m$ に限りません）から $E_m=K_m^\dagger K_m$ として作れる組 $\{E_m\}$ の全体と、$E_m$ の2つの性質を満たす組 $\{E_m\}$ の全体は、ちょうど一致します。「2つの性質を満たす組は、どれも、測定演算子の組から作れる」向きを、組 $\{G_m\}$ が与えます。逆の「測定演算子の組から作った組は、2つの性質を満たす」向きを、「$E_m$ の2つの性質」の主張が与えます。

**導出**：

$|u_j\rangle\in\mathbb C^d$ なので、$G_m$ は $d\times d$ の行列です。(A-6) を満たす演算子の組が測定演算子なので、(A-6) の $K_m$ を $G_m$ に置き換えた式 $\sum_mG_m^\dagger G_m=I$ を示せば、組 $\{G_m\}$ は測定演算子の組で、(A-7) の $K_m$ に $G_m$ を入れて使えます。

*$E_m$ と $G_m$ の固有ベクトルと固有値*：方針 1 の「スペクトル分解の固有値を平方根にする」が、固有値で見て何を意味するかを、固有ベクトルの定義で確かめます。「$E_m$ の2つの性質」の前提の、固有ベクトルの定義を再掲します。

$$
E_m|v\rangle=\lambda|v\rangle\quad(|v\rangle\neq0,\ \lambda\in\mathbb C)\ \text{のとき、}|v\rangle\ \text{を}\ E_m\ \text{の固有ベクトル、}\lambda\ \text{を固有値と呼ぶ}\qquad(\text{「}E_m\text{ の2つの性質」の前提：再掲})
$$

$E_m$ を、前提のスペクトル分解 $E_m=\sum_j\lambda_j|u_j\rangle\langle u_j|$ の形で、$|u_k\rangle$（$k$ は $j$ の範囲の1つ）に作用させます。$\langle u_j|u_k\rangle=\delta_{jk}$ から、$j=k$ の項だけが残ります。

$$
E_m|u_k\rangle=\sum_j\lambda_j\,|u_j\rangle\langle u_j|u_k\rangle=\lambda_k\,|u_k\rangle
$$

$E_m|u_k\rangle=\lambda_k|u_k\rangle$ は、定義の $|v\rangle$ を $|u_k\rangle$、$\lambda$ を $\lambda_k$ とした式で、$\langle u_k|u_k\rangle=1$ なので $|u_k\rangle\neq0$ です。$|u_k\rangle$ は、$E_m$ の固有値 $\lambda_k$ の固有ベクトルです。主張の $G_m$ の定義を再掲します。

$$
G_m:=\sum_j\sqrt{\lambda_j}\,|u_j\rangle\langle u_j|\qquad\text{(A-44a) の定義の再掲}
$$

$G_m$ は、スペクトル分解の $\lambda_j$ を $\sqrt{\lambda_j}$ に置き換えた行列です。同じ $|u_k\rangle$ に $G_m$ を作用させ、$\langle u_j|u_k\rangle=\delta_{jk}$ を入れます。

$$
G_m|u_k\rangle=\sum_j\sqrt{\lambda_j}\,|u_j\rangle\langle u_j|u_k\rangle=\sum_j\sqrt{\lambda_j}\,\delta_{jk}\,|u_j\rangle
$$

$\delta_{jk}$ は $j=k$ のときだけ $1$ なので、$j=k$ の項だけが残ります。

$$
G_m|u_k\rangle=\sqrt{\lambda_k}\,|u_k\rangle
$$

$G_m|u_k\rangle=\sqrt{\lambda_k}|u_k\rangle$ は、固有ベクトルの定義の $E_m$ を $G_m$ に、$|v\rangle$ を $|u_k\rangle$ に、$\lambda$ を $\sqrt{\lambda_k}$ にした式です。$|u_k\rangle$ は、どれも $E_m$ と $G_m$ に共通の固有ベクトルで、$G_m$ の固有値 $\sqrt{\lambda_k}$ は、$E_m$ の固有値 $\lambda_k$ の平方根です。固有値が平方根になるのは、$G_m$ の定義から出る性質です。測定演算子 $K_m$ の固有値は、$E_m=K_m^\dagger K_m$ の固有値の平方根になるとは限りません。

たとえば、$E_m$ の性質の数値例の測定演算子 $|+\rangle\langle0|$ から作った $E_0=|0\rangle\langle0|$ は、$E_0|0\rangle=|0\rangle$、$E_0|1\rangle=0$ なので、スペクトル分解は $\lambda_1=1$、$|u_1\rangle=|0\rangle$、$\lambda_2=0$、$|u_2\rangle=|1\rangle$ です。$G_m$ の定義で作る行列は、次のとおりです。

$$
\sum_j\sqrt{\lambda_j}\,|u_j\rangle\langle u_j|=\sqrt1\,|0\rangle\langle0|+\sqrt0\,|1\rangle\langle1|=|0\rangle\langle0|
$$

$|0\rangle\langle0|$ は $Z$ 測定の測定演算子で、元の $|+\rangle\langle0|$ には戻りません（「確率と測定後の状態は、$E_m$ と $K_m$ のどちらで決まるか」の数値例の $W_0=H$ で $W_0|0\rangle\langle0|=|+\rangle\langle0|$ なので、2つは同じ $E_0$ を与えます）。

$|+\rangle\langle0|$ の固有値を調べます。$|+\rangle=\frac1{\sqrt2}(1,1)^T$ なので $\langle0|+\rangle=\frac1{\sqrt2}$ で、$|+\rangle\langle0|$ を $|+\rangle$ に作用させると、次のとおりです。

$$
\big(|+\rangle\langle0|\big)|+\rangle=|+\rangle\langle0|+\rangle=\frac1{\sqrt2}|+\rangle
$$

固有ベクトルの定義で、$E_m$ を $|+\rangle\langle0|$ に置き換えると、$|+\rangle\langle0|$ は固有値 $\frac1{\sqrt2}$ を持ち（固有ベクトル $|+\rangle$）、$\frac1{\sqrt2}$ は、$E_0$ の固有値の平方根の $1$ と $0$ のどちらでもありません。

*エルミート*：$G_m$ の共役転置を、項ごとに取ります（共役転置は和を和に移します）。各項の係数 $\sqrt{\lambda_j}$ は数なので、$(cS)^\dagger=c^\ast S^\dagger$ で、共役転置の外に出ると複素共役 $(\sqrt{\lambda_j})^\ast$ になります。

$$
G_m^\dagger=\sum_j\big(\sqrt{\lambda_j}\,|u_j\rangle\langle u_j|\big)^\dagger=\sum_j(\sqrt{\lambda_j})^\ast\big(|u_j\rangle\langle u_j|\big)^\dagger
$$

$\lambda_j\ge0$ なので、$\sqrt{\lambda_j}$ は実数で、$(\sqrt{\lambda_j})^\ast=\sqrt{\lambda_j}$ です。(P1) を $S=|u_j\rangle$、$T=\langle u_j|$ として使うと、$\big(|u_j\rangle\langle u_j|\big)^\dagger=\big(\langle u_j|\big)^\dagger\big(|u_j\rangle\big)^\dagger=|u_j\rangle\langle u_j|$ です。2つを入れます。

$$
G_m^\dagger=\sum_j\sqrt{\lambda_j}\,|u_j\rangle\langle u_j|=G_m
$$

*$G_m^\dagger G_m=E_m$*：$G_m^\dagger$ を、エルミートの段の $G_m^\dagger=G_m$ で置き換えると、$G_m^\dagger G_m=G_mG_m$ です。2つの $G_m$ の和の添字を $j$ と $k$ に分けて書き、積を展開します。数 $\sqrt{\lambda_k}$ は、任意の行列と可換なので、$\sqrt{\lambda_j}$ の隣にまとめます。

$$
G_m^\dagger G_m=G_mG_m=\Big(\sum_j\sqrt{\lambda_j}\,|u_j\rangle\langle u_j|\Big)\Big(\sum_k\sqrt{\lambda_k}\,|u_k\rangle\langle u_k|\Big)=\sum_j\sum_k\sqrt{\lambda_j}\sqrt{\lambda_k}\,|u_j\rangle\langle u_j|u_k\rangle\langle u_k|
$$

ブラとケットの積 $\langle u_j|u_k\rangle$ は数で、任意の行列と可換なので、係数の位置に移し、$\langle u_j|u_k\rangle=\delta_{jk}$ を入れます。

$$
G_m^\dagger G_m=\sum_j\sum_k\sqrt{\lambda_j}\sqrt{\lambda_k}\,\delta_{jk}\,|u_j\rangle\langle u_k|
$$

$k=j$ の項だけが残ります。$\sqrt{\lambda_j}$ は $\lambda_j\ge0$ の平方根なので、$\sqrt{\lambda_j}\sqrt{\lambda_j}=\lambda_j$ です。残る和は、$E_m$ のスペクトル分解です。

$$
G_m^\dagger G_m=\sum_j\lambda_j\,|u_j\rangle\langle u_j|=E_m
$$

*$\sum_mG_m^\dagger G_m=I$*：$m$ で足し、$\sum_mE_m=I$ を使います。

$$
\sum_mG_m^\dagger G_m=\sum_mE_m=I
$$

これで、1（エルミートな $G_m$ で、$G_m^2=E_m$ となるものを作ること）と、2（$G_m^\dagger G_m=E_m$ と $\sum_mG_m^\dagger G_m=I$）が示せました。組 $\{G_m\}$ は測定演算子の組なので、$E_m$ の2つの性質を満たす組は、どれも、測定演算子の組から作れます。逆の向き（測定演算子の組から作った $E_m$ が2つの性質を満たすこと）は、(P1)〜(P4) の結果です。2つの向きから、主張の「ちょうど一致する」が示せました。

**一意に決まる範囲**。半正定値な平方根を選ぶ条件を調べます。(A-44a) から任意の $v$ に対して $v^\dagger G_m v=\sum_j\sqrt{\lambda_j}\,|\langle u_j|v\rangle|^2\ge0$ なので、$G_m$ は半正定値です。

ほかに半正定値な $H$ で $H^2=E_m$ を満たすものがあるとします。(A-8c) により $H$ の正規直交固有基底を $|h_l\rangle$、固有値を $\mu_l$ とします。$\mu_l=\langle h_l|H|h_l\rangle\ge0$ です。$E_m$ の固有ベクトル $|u_j\rangle$ に $H^2$ を作用させ、左から $\langle h_l|$ を掛けます。$H$ が自己共役なので左側に作用させれば $\mu_l^2$ が出ます。右側に作用させると $H^2|u_j\rangle=E_m|u_j\rangle=\lambda_j|u_j\rangle$ です。

$$
(\mu_l^2-\lambda_j)\langle h_l|u_j\rangle=0 .
$$

$|u_j\rangle$ の展開に現れる零でない係数では、非負性から $\mu_l=\sqrt{\lambda_j}$ です。$\lambda_j=0$ でもこの結論は変わりません。各項に $H$ を作用させると

$$
H|u_j\rangle=\sum_l\mu_l\langle h_l|u_j\rangle|h_l\rangle
=\sqrt{\lambda_j}|u_j\rangle=G_m|u_j\rangle .
$$

基底の全ベクトルで一致するので $H=G_m$ です。これが半正定値な平方根の一意性です。IBM Quantum の教材 [Naimark's theorem](https://github.com/Qiskit/documentation/blob/2db4b69bc63ae937e9649973b9d9d46b92c17262/learning/courses/general-formulation-of-quantum-information/general-measurements/naimark-theorem.ipynb) の冒頭で、半正定値という条件とスペクトル分解による構成を照合しました。

**同じ効果で更新を比較する**。(XII-2d) の $\eta=1$ を取ります。$|v_m\rangle=(|0\rangle+mi|1\rangle)/\sqrt2$ とすると、外積の非対角成分は $-mi/2,mi/2$ なので $E_m=|v_m\rangle\langle v_m|$ です。単位ベクトルへの射影は半正定値で $E_m^2=E_m$ なので、その半正定値な平方根は $G_m=E_m$ です。(XII-2d) の上三角行列 $K_m$ と比べます。

$$
G_m|0\rangle=\frac{|v_m\rangle}{\sqrt2},\qquad
K_m|0\rangle=\frac{|0\rangle}{\sqrt2} .\tag{A-44b}
$$

入力 $|0\rangle$ で最初に $m$ が出る確率は両方とも $1/2$ です。(A-44b) を規格化して同じ装置で測り直すと、同じ $m$ が出る確率は $G_m$ では $\langle v_m|E_m|v_m\rangle=1$、$K_m$ では $\langle0|E_m|0\rangle=1/2$ です。半正定値な平方根が一意でも、同じ効果を与える測定演算子は複数あります。

**数値例での確かめ**：

射影演算子でない $E_m$ からも測定演算子が作れることを確かめる例として、1量子ビットで、$0\le\epsilon\le1$ として、次の $E_0,E_1$ を考えます（$0<\epsilon<1$ では射影演算子ではありません）。

$$
E_0=\begin{pmatrix}1-\epsilon&0\\0&\epsilon\end{pmatrix},\qquad E_1=\begin{pmatrix}\epsilon&0\\0&1-\epsilon\end{pmatrix}
$$

どちらも実数の対角行列なのでエルミートで、固有値（対角成分）は $0$ 以上です。和は $E_0+E_1=I$ です。$E_0$ のスペクトル分解は、$\lambda_1=1-\epsilon$、$|u_1\rangle=|0\rangle$、$\lambda_2=\epsilon$、$|u_2\rangle=|1\rangle$ です。

$$
G_0=\sqrt{1-\epsilon}\,|0\rangle\langle0|+\sqrt\epsilon\,|1\rangle\langle1|=\begin{pmatrix}\sqrt{1-\epsilon}&0\\0&\sqrt\epsilon\end{pmatrix},\qquad G_0^\dagger G_0=G_0^2=\begin{pmatrix}1-\epsilon&0\\0&\epsilon\end{pmatrix}=E_0
$$

$E_1$ のスペクトル分解は、$\lambda_1=\epsilon$、$|u_1\rangle=|0\rangle$、$\lambda_2=1-\epsilon$、$|u_2\rangle=|1\rangle$ で、同じ手順で次のとおりです。

$$
G_1=\sqrt\epsilon\,|0\rangle\langle0|+\sqrt{1-\epsilon}\,|1\rangle\langle1|=\begin{pmatrix}\sqrt\epsilon&0\\0&\sqrt{1-\epsilon}\end{pmatrix},\qquad G_1^\dagger G_1=G_1^2=\begin{pmatrix}\epsilon&0\\0&1-\epsilon\end{pmatrix}=E_1
$$

数で確かめます。$\epsilon=0.1$ では、$G_0=\mathrm{diag}(\sqrt{0.9},\sqrt{0.1})$、$G_1=\mathrm{diag}(\sqrt{0.1},\sqrt{0.9})$ で、2乗すると対角成分が $0.9,0.1$ と $0.1,0.9$ になります。

$$
G_0^2=\begin{pmatrix}0.9&0\\0&0.1\end{pmatrix}=E_0,\qquad G_1^2=\begin{pmatrix}0.1&0\\0&0.9\end{pmatrix}=E_1,\qquad G_0^2+G_1^2=I
$$

主張と一致します。

**POVM という見方が役に立つ理由**：

- **確率を定めるだけなら、$E_m$ だけで測定を指定できます。** 結果 $m$ の確率は $E_m$ だけで決まり、$E_m$ の2つの性質を満たす組は、どれも、ある測定演算子の組から作れます。
- **$E_m$ は射影演算子でなくてかまいません。** 射影測定では $E_m=M_x$ で、$x\neq x'$ なら $M_xM_{x'}=0$ です（(A-2)）。$E_m$ から測定演算子を作る数値例の $E_0,E_1$ は、$0<\epsilon<1$ では、$E_0^2\neq E_0$、$E_0E_1\neq0$ です（$\epsilon=0$ と $\epsilon=1$ では、$E_0^2=E_0$ の射影演算子です）。

$$
E_0^2=\begin{pmatrix}(1-\epsilon)^2&0\\0&\epsilon^2\end{pmatrix}\neq E_0,\qquad E_0E_1=\begin{pmatrix}\epsilon(1-\epsilon)&0\\0&\epsilon(1-\epsilon)\end{pmatrix}=\epsilon(1-\epsilon)I\neq0
$$

- **結果の個数が、空間の次元より多くてもかまいません。** たとえば、1量子ビット（$d=2$）で、次の3つの $E_m$ は、どれも実数の対角行列なのでエルミートで、固有値（対角成分）は $0$ 以上です。和は $I$ です。

$$
E_0=\begin{pmatrix}\frac12&0\\0&0\end{pmatrix},\qquad E_1=\begin{pmatrix}0&0\\0&\frac12\end{pmatrix},\qquad E_2=\begin{pmatrix}\frac12&0\\0&\frac12\end{pmatrix},\qquad E_0+E_1+E_2=\begin{pmatrix}1&0\\0&1\end{pmatrix}=I
$$

- **同じ $E_m$ を与える測定でも、測定後の状態は違うことがあります。** $K_m$ を $W_mK_m$ に置き換えると、$E_m$ は同じで、測定後の状態は $W_m|\Phi_m\rangle$ になります（$Z$ 測定と、$K_m=|+\rangle\langle m|$ の数値例）。付録A-5-3 では、同じ $E_m$ で測定後の状態が違う、別の例（誤差のある $Z$ 測定と、射影測定のあと結果の取り違えが起きる読み出し誤差の模型）を扱います。

<a id="A-5-3"></a>

### A-5-3. 誤差のある $Z$ 測定と、環境から導く一般の測定

**誤差のある $Z$ 測定**：1量子ビット（$d=2$）で、A-5-2 の「$E_m$ から測定演算子を作る」の数値例の $G_0,G_1$ を、測定演算子として使う測定を調べます。数値例の $E_0,E_1$ と $G_0,G_1$ を再掲します。

$$
E_0=\begin{pmatrix}1-\epsilon&0\\0&\epsilon\end{pmatrix},\qquad E_1=\begin{pmatrix}\epsilon&0\\0&1-\epsilon\end{pmatrix},\qquad G_0=\begin{pmatrix}\sqrt{1-\epsilon}&0\\0&\sqrt\epsilon\end{pmatrix},\qquad G_1=\begin{pmatrix}\sqrt\epsilon&0\\0&\sqrt{1-\epsilon}\end{pmatrix}\qquad(\text{A-5-2 の数値例：再掲。}0\le\epsilon\le1)
$$

$E_0,E_1$ は実数の対角行列なのでエルミートで、固有値（対角成分の $1-\epsilon$ と $\epsilon$）は、$0\le\epsilon\le1$ から $0$ 以上です。和は単位行列です。

$$
E_0+E_1=\begin{pmatrix}(1-\epsilon)+\epsilon&0\\0&\epsilon+(1-\epsilon)\end{pmatrix}=I
$$

つまり、$E_0,E_1$ は A-5-2 の「$E_m$ の2つの性質」（各 $E_m$ がエルミートで固有値が $0$ 以上、すべての $m$ で足すと $I$）を満たします。2つの性質を満たす $E_m$ から、スペクトル分解の固有値を平方根にして $G_m$ を作ると、$G_m^\dagger G_m=E_m$ と $\sum_mG_m^\dagger G_m=I$ が成り立ちます（A-5-2 の「$E_m$ から測定演算子を作る」）。再掲の $G_0,G_1$ は、$E_0,E_1$ から同じ作り方で作った行列なので、次の式が成り立ちます。

$$
G_0^\dagger G_0=E_0,\qquad G_1^\dagger G_1=E_1,\qquad G_0^\dagger G_0+G_1^\dagger G_1=I
$$

3つ目の式は (A-6) の $K_m$ を $G_m$ にした式なので、組 $\{G_0,G_1\}$ は測定演算子の組です。(A-7) の $K_m$ として使うので、$K_0:=G_0$、$K_1:=G_1$ と書きます。$K_m^\dagger K_m=E_m$ です。

測定前の状態 $|\Phi\rangle$ を、変数 $\theta$ を使って、次のように書きます。

$$
|\Phi\rangle=\cos\frac\theta2|0\rangle+\sin\frac\theta2|1\rangle\qquad(0\le\theta\le\pi)
$$

$\theta=0$ で $|0\rangle$、$\theta=\pi$ で $|1\rangle$ で、$0<\theta<\pi$ では、$|0\rangle$ と $|1\rangle$ の重ね合わせ（係数は正の実数）です。$\cos^2\frac\theta2+\sin^2\frac\theta2=1$ なので、どの $\theta$ でも $|\Phi\rangle$ は規格化されています。$\theta$ は測定前の状態を選ぶ変数で、$K_0,K_1$ の中の $\epsilon$（測定の誤差）とは別に、範囲の中で自由に選べます。

角を $\theta/2$ と半分にするのは、$\theta$ が $0$ から $\pi$ まで動くとき、$|\Phi\rangle$ が $|0\rangle$ から $|1\rangle$ まで動くようにするためです。$|1\rangle$ の係数に位相 $e^{i\varphi}$ を付けた状態は扱いません。$E_0$ は対角行列なので、$P(0)=\langle\Phi|E_0|\Phi\rangle$ には係数の絶対値の2乗だけが入り、位相は入らないからです。

結果 $0$ の確率は、(A-7) の $P(m)=\langle\Phi|K_m^\dagger K_m|\Phi\rangle$ に $K_0^\dagger K_0=E_0$ を入れた $\langle\Phi|E_0|\Phi\rangle$ です。$E_0$ と $|\Phi\rangle$ の成分を入れます。

$$
P(0)=\begin{pmatrix}\cos\frac\theta2&\sin\frac\theta2\end{pmatrix}\begin{pmatrix}1-\epsilon&0\\0&\epsilon\end{pmatrix}\begin{pmatrix}\cos\frac\theta2\\\sin\frac\theta2\end{pmatrix}=(1-\epsilon)\cos^2\frac\theta2+\epsilon\sin^2\frac\theta2
$$

$\epsilon$ がどんな測定を表すかを見るため、端の $\epsilon=0$ と $\epsilon=1$ で、$K_0$、$K_1$ と $P(0)$ を求めます。$\mathrm{diag}(1,0)=|0\rangle\langle0|$、$\mathrm{diag}(0,1)=|1\rangle\langle1|$ です。

$$
\epsilon=0:\ K_0=|0\rangle\langle0|,\ K_1=|1\rangle\langle1|,\ P(0)=\cos^2\frac\theta2,\qquad\epsilon=1:\ K_0=|1\rangle\langle1|,\ K_1=|0\rangle\langle0|,\ P(0)=\sin^2\frac\theta2
$$

$\epsilon=0$ では、$K_0=|0\rangle\langle0|$、$K_1=|1\rangle\langle1|$ が計算基底への射影演算子なので、計算基底 $|0\rangle,|1\rangle$ での射影測定です。計算基底での射影測定を、通常の $Z$ 測定と呼びます。

$\epsilon=1$ では、結果 $0$ に $|1\rangle\langle1|$、結果 $1$ に $|0\rangle\langle0|$ が対応します。結果 $0$ の確率 $P(0)=\sin^2\frac\theta2$ は、どの $\theta$ でも、通常の $Z$ 測定で結果 $1$ が出る確率 $1-\cos^2\frac\theta2=\sin^2\frac\theta2$（$\epsilon=0$ の $P(0)=\cos^2\frac\theta2$ を $1$ から引いたもの）と等しくなります。$\epsilon=1$ は、誤差 $\epsilon$ が範囲 $0\le\epsilon\le1$ の中で最大の場合で、どの測定前の状態でも、結果 $0$ と $1$ の確率が、通常の $Z$ 測定と入れ替わります。

通常の $Z$ 測定で結果が確実に決まる $|0\rangle$（$\theta=0$ で $P(0)=\cos^20=1$）と $|1\rangle$（$\theta=\pi$ で $P(0)=\cos^2\frac\pi2=0$）では、$\epsilon=1$ の測定でも結果は確実に決まり、通常の $Z$ 測定とは逆の結果が出ます。$|0\rangle$ では、$P(0)=\sin^20=0$、$P(1)=1-P(0)=1$ なので、必ず $1$ が出ます。$|1\rangle$ では、$P(0)=\sin^2\frac\pi2=1$ なので、必ず $0$ が出ます。

$0<\epsilon<1$ の測定が、通常の $Z$ 測定とどう違うかを調べます。

通常の $Z$ 測定では $P(0)=\cos^2\frac\theta2$ で、$0<P(0)<1$ になるのは、測定前の状態が $|0\rangle$ と $|1\rangle$ の重ね合わせ（$0<\theta<\pi$）のときだけです。通常の $Z$ 測定の結果のばらつきは、測定前の状態の重ね合わせから来ます。$0<\epsilon<1$ の測定で、どの測定前の状態でも結果がばらつくかを調べるため、すべての $\theta$ で $P(0)$ がとる値の範囲を求めます。範囲を求めやすいように、$\sin^2\frac\theta2=1-\cos^2\frac\theta2$ を入れて、$P(0)$ を $\cos^2\frac\theta2$ だけの式にします。

$$
P(0)=(1-\epsilon)\cos^2\frac\theta2+\epsilon\Big(1-\cos^2\frac\theta2\Big)=\epsilon+(1-2\epsilon)\cos^2\frac\theta2
$$

$\theta$ が $0$ から $\pi$ まで動くと、$\frac\theta2$ は $0$ から $\frac\pi2$ まで動き、$\cos^2\frac\theta2$ は $1$ から $0$ まで減ります。$P(0)$ は $\cos^2\frac\theta2$ の1次式で、係数 $1-2\epsilon$ が正なら $\cos^2\frac\theta2$ とともに増え、負なら減り、零（$\epsilon=\frac12$）なら一定です。$\cos^2\frac\theta2$ が $0$ から $1$ まで動くとき、$P(0)$ は両端で最大と最小になります。両端は、$\cos^2\frac\theta2=1$ の $\theta=0$（測定前の状態 $|0\rangle$）と、$\cos^2\frac\theta2=0$ の $\theta=\pi$（測定前の状態 $|1\rangle$）です。

$$
\theta=0:\ P(0)=\epsilon+(1-2\epsilon)=1-\epsilon,\qquad\theta=\pi:\ P(0)=\epsilon
$$

どの測定前の状態でも、$P(0)$ は $\epsilon$ と $1-\epsilon$ の間（両端を含む）にあります。$0<\epsilon<1$ では、$\epsilon$ と $1-\epsilon$ はどちらも $0$ より大きく $1$ より小さいので、どの測定前の状態でも $0<P(0)<1$ で、結果はばらつきます。

![誤差のある Z 測定の、結果 0 の確率の範囲](figures/mp15_unsharp_p0_range.png)

*左：横軸を $\theta$ にした $P(0)$ です。図の4本のうち、$0$ と $1$ に届くのは、$\epsilon=0$（通常の $Z$ 測定）だけです。$0<\epsilon<1$ の曲線は、$0$ にも $1$ にも届きません。$\epsilon=0.1$ の曲線は、帯（$0.1\le P(0)\le0.9$）の中にとどまります。右：横軸を $\cos^2\frac\theta2$ にすると、$P(0)=\epsilon+(1-2\epsilon)\cos^2\frac\theta2$ は直線になり、両端の点（右端が $\theta=0$ の $|0\rangle$、左端が $\theta=\pi$ の $|1\rangle$）で最大と最小になります。$\epsilon=0.5$ では傾きが零で、$P(0)=0.5$ で一定です。図を描くときに、$P(0)$ の2つの式と範囲を、本文の式で確かめています。*

通常の $Z$ 測定なら結果が確実に決まる $|0\rangle$、$|1\rangle$ でも、結果 $0$ は確実には出ず（$P(0)=1-\epsilon<1$）、出ないとも限りません（$P(0)=\epsilon>0$）。$|0\rangle$、$|1\rangle$ には重ね合わせによるばらつきがないので、測定前の状態が $|0\rangle$、$|1\rangle$ のときの結果のばらつきは、測定の誤差 $\epsilon$ だけから来ています（図 A-1 の右下）。

付録A-2〜A-4 の測定は、射影演算子 $M_x$ を測定演算子とする射影測定です。誤差のある $Z$ 測定が射影測定と違うことを、$0<\epsilon<1$ では、結果 $0$ の測定演算子が射影演算子にならないことで示します。射影演算子は、2乗しても変わらないエルミート行列です（A-5-1 の冒頭の $M_x^2=M_x=M_x^\dagger$）。$K_0$ は実数の対角行列なのでエルミートで、$K_0^2$ は対角成分を2乗した対角行列です。

$$
K_0^2=\begin{pmatrix}1-\epsilon&0\\0&\epsilon\end{pmatrix}
$$

行列は、成分が1つでも違えば等しくないので、(1,1) 成分を比べます。$K_0^2$ の (1,1) 成分 $1-\epsilon$ が、$K_0$ の (1,1) 成分 $\sqrt{1-\epsilon}$ と等しいのは、$1-\epsilon=(\sqrt{1-\epsilon})^2$ から $\sqrt{1-\epsilon}\,(\sqrt{1-\epsilon}-1)=0$ のときで、$\sqrt{1-\epsilon}$ が $0$ か $1$（$\epsilon=1$ か $\epsilon=0$）のときだけです。$0<\epsilon<1$ では $K_0^2\neq K_0$ で、$K_0$ は射影演算子ではありません。

ただし、A-5-2 のとおり、$K_0$ をユニタリ行列 $W_0$ を掛けた $W_0K_0$ に置き換えても、$E_0$ と確率は変わりません。$W_0K_0$ が射影演算子になる場合を除くため、$E_0$ を見ます。$W_0K_0$ が射影演算子 $M$（$M^\dagger=M$、$M^2=M$）なら、$W_0^\dagger W_0=I$ から、$E_0$ も $M$ に等しくなります。

$$
E_0=K_0^\dagger K_0=K_0^\dagger W_0^\dagger W_0K_0=(W_0K_0)^\dagger(W_0K_0)=M^\dagger M=M^2=M
$$

$E_0=\mathrm{diag}(1-\epsilon,\ \epsilon)$ は対角行列なので、$E_0^2$ の (1,1) 成分は $(1-\epsilon)^2$ です。$0<\epsilon<1$ では $(1-\epsilon)^2\neq1-\epsilon$ なので、$E_0^2\neq E_0$ で、$E_0$ は射影演算子ではありません。$W_0K_0$ が射影演算子 $M$ なら、$E_0=M$ から $E_0$ も射影演算子になります。$0<\epsilon<1$ では $E_0$ が射影演算子でないので、どのユニタリ行列 $W_0$ を選んでも、$W_0K_0$ は射影演算子になりません。$W_0=I$ の場合が、$K_0$ が射影演算子でないことにあたります。

$\epsilon=0$ では、$K_0=|0\rangle\langle0|$ から $K_0|\Phi\rangle=\cos\frac\theta2|0\rangle$、$P(0)=\cos^2\frac\theta2$ です。$0\le\theta<\pi$ では $\cos\frac\theta2>0$ なので、結果 $0$ のあとの状態は次のとおりです（$\theta=\pi$ では $P(0)=0$ で、結果 $0$ は出ません）。

$$
\frac{K_0|\Phi\rangle}{\sqrt{P(0)}}=\frac{\cos\frac\theta2\,|0\rangle}{\cos\frac\theta2}=|0\rangle\qquad(\epsilon=0,\ 0\le\theta<\pi)
$$

通常の $Z$ 測定では、結果 $0$ が出れば、結果 $0$ のあとの状態は $\theta$ によらず $|0\rangle$ です。誤差のある $Z$ 測定で、結果 $0$ のあとの状態を求めます。$0<\epsilon<1$ では、どの測定前の状態でも $P(0)>0$ なので、(A-7) から、結果 $0$ のあとの状態は $K_0|\Phi\rangle/\sqrt{P(0)}$ です。

$$
K_0|\Phi\rangle=\begin{pmatrix}\sqrt{1-\epsilon}&0\\0&\sqrt\epsilon\end{pmatrix}\begin{pmatrix}\cos\frac\theta2\\\sin\frac\theta2\end{pmatrix}=\begin{pmatrix}\sqrt{1-\epsilon}\,\cos\frac\theta2\\\sqrt\epsilon\,\sin\frac\theta2\end{pmatrix}
$$

結果 $0$ のあとの状態を、通常の $Z$ 測定の $|0\rangle$ と比べます。$\sqrt{P(0)}$ で割っても、零の成分は零のまま、零でない成分は零でないままなので、結果 $0$ のあとの状態が $|0\rangle$ や $|1\rangle$ になるのは、$K_0|\Phi\rangle$ の一方の成分が零のときだけです。どの成分が零になるかで、$\theta$ の範囲を3つに分けます。$0<\epsilon<1$ では $\sqrt{1-\epsilon},\sqrt\epsilon\neq0$ です。$0\le\theta\le\pi$ では $\frac\theta2$ は $0$ から $\frac\pi2$ まで動くので、$\cos\frac\theta2$ は $\theta=\pi$ でだけ零、$\sin\frac\theta2$ は $\theta=0$ でだけ零です。

- $\theta=0$（測定前の状態 $|0\rangle$）：2つ目の成分が零です。
- $\theta=\pi$（測定前の状態 $|1\rangle$）：1つ目の成分が零です。
- $0<\theta<\pi$（重ね合わせ）：どちらの成分も零ではありません。

$\theta=0$ と $\theta=\pi$ では、$P(0)=1-\epsilon$、$P(0)=\epsilon$ の平方根で割ると、測定前の状態の $|0\rangle$、$|1\rangle$ のままです。

$$
\theta=0:\ \frac{K_0|\Phi\rangle}{\sqrt{P(0)}}=\frac{\sqrt{1-\epsilon}\,|0\rangle}{\sqrt{1-\epsilon}}=|0\rangle,\qquad\theta=\pi:\ \frac{K_0|\Phi\rangle}{\sqrt{P(0)}}=\frac{\sqrt\epsilon\,|1\rangle}{\sqrt\epsilon}=|1\rangle\qquad(0<\epsilon<1)
$$

$\theta=\pi$ では、結果 $0$ が出ても、状態は $|1\rangle$ のままです。通常の $Z$ 測定では、結果 $0$ のあとの状態は、結果のラベルと同じ $|0\rangle$ です（$\theta=\pi$ では結果 $0$ は出ません）。誤差のある $Z$ 測定では、結果 $0$ のラベルと、結果 $0$ のあとの状態 $|1\rangle$ が食い違います。

$0<\theta<\pi$ では、$K_0|\Phi\rangle$ の2つの成分がどちらも零ではないので、結果 $0$ が出ても、結果 $0$ のあとの状態は $|0\rangle$ の数倍にはならず、$|1\rangle$ の成分が残ります。

3つの場合を、表にまとめます（$0<\epsilon<1$）。

| $\theta$ | 測定前の状態 | $K_0\lvert\Phi\rangle$ | $P(0)$ | 結果 $0$ のあとの状態 | 通常の $Z$ 測定（$\epsilon=0$）での結果 $0$ のあとの状態 |
|---|---|---|---|---|---|
| $0$ | $\lvert0\rangle$ | $\sqrt{1-\epsilon}\,\lvert0\rangle$ | $1-\epsilon$ | $\lvert0\rangle$ | $\lvert0\rangle$ |
| $\pi$ | $\lvert1\rangle$ | $\sqrt\epsilon\,\lvert1\rangle$ | $\epsilon$ | $\lvert1\rangle$ | 結果 $0$ は出ない（$P(0)=0$） |
| $0<\theta<\pi$ | 重ね合わせ | 2つの成分がどちらも零でない | $\epsilon+(1-2\epsilon)\cos^2\frac\theta2$ | $\lvert0\rangle$ と $\lvert1\rangle$ の重ね合わせ | $\lvert0\rangle$ |

![測定前の状態と、結果 0 のあとの状態](figures/mp16_unsharp_post_state.png)

*横軸が $|0\rangle$ の係数、縦軸が $|1\rangle$ の係数で、破線が測定前の状態、実線が結果 $0$ のあとの状態です。左（$\epsilon=0$、通常の $Z$ 測定）：結果 $0$ のあとの状態は、$\theta$ によらず $|0\rangle$ に重なります（$\theta=\pi$ では結果 $0$ は出ません）。右（$\epsilon=0.1$）：$0<\theta<\pi$ では、$|1\rangle$ の係数に掛かる $\sqrt{0.1}$ が、$|0\rangle$ の係数に掛かる $\sqrt{0.9}$ より小さいので、結果 $0$ のあとの状態は、測定前の状態より $|0\rangle$ の側に倒れますが、$|1\rangle$ の係数は残ります。$\theta=0$ と $\theta=\pi$ では、測定前の状態のままです。*

*点線は、ノルムが $1$ の状態の先端が並ぶ円弧で、測定前の状態も結果 $0$ のあとの状態も、先端が円弧の上にあります。図を描くときに、結果 $0$ のあとの状態を、本文の $K_0|\Phi\rangle/\sqrt{P(0)}$ で確かめています。*

<a id="A-5-3-1"></a>

#### A-5-3-1. 環境と経路を区別する設定

**環境から導く一般の測定**：(A-7) では、結果 $m$ に測定演算子 $K_m$ が1つ対応し、結果 $m$ のあとの状態は、純粋状態 $K_m|\Phi\rangle/\sqrt{P(m)}$ です。一方、同じ結果 $m$ に至る経路が複数ある測定があります。たとえば、射影測定の結果を取り違える可能性がある測定では、結果 $m$ に至る経路として、射影測定の結果が $m$ で取り違えが起きない経路と、射影測定の結果が $m$ と違い、取り違えが起きて結果 $m$ になる経路があります。

経路の区別が残ると、結果 $m$ のあとの系の状態が混合状態になることがあります（「読み出し誤差との違い」で、具体例を計算します）。混合状態は、純粋状態 $K_m|\Phi\rangle/\sqrt{P(m)}$ では書けません。系に環境を付けて全体にユニタリ演算子を掛け、環境を射影測定する操作から、結果 $m$ に演算子の組 $\{K_{m\alpha}\}_\alpha$（$\alpha$ は経路）が対応する測定を導きます。

**設定**：系の空間を $\mathcal H=\mathbb C^d$、系の状態を規格化された $|\Phi\rangle\in\mathcal H$、$\rho=|\Phi\rangle\langle\Phi|$ とします。環境の空間を $\mathcal H_E=\mathbb C^r$ とし、環境を規格化された状態 $|0_E\rangle$ に用意して、系に付けます。全体の空間 $\mathcal H\otimes\mathcal H_E$ のユニタリ演算子 $U\in\mathbb C^{dr\times dr}$（$U^\dagger U=I$）を掛けたあとの全体の状態を、次のように書きます。

$$
|\Omega\rangle:=U\big(|\Phi\rangle\otimes|0_E\rangle\big)\tag{A-45}
$$

環境の正規直交基底 $\{|m\alpha\rangle_E\}$ を、結果 $m$ と経路 $\alpha$ の組ごとに1つずつ選びます（組の個数が $r$）。環境を基底 $\{|m\alpha\rangle_E\}$ で測り、$m$ だけを読み取って、$\alpha$ は区別しません。系に環境の $|0_E\rangle$ を付けて $U$ を掛け、環境の成分 $|m\alpha\rangle_E$ を取り出す操作を表す、系の $d\times d$ 行列を、次のように書きます。

$$
K_{m\alpha}:=\big(I\otimes\langle m\alpha|_E\big)\,U\,\big(I\otimes|0_E\rangle\big)\tag{A-46}
$$

$K_{m\alpha}$ の両端の2つの写像は、任意の $|v\rangle\in\mathcal H$、$|e\rangle\in\mathcal H_E$ について、次のとおりです。

$$
I\otimes|0_E\rangle:\ |v\rangle\mapsto|v\rangle\otimes|0_E\rangle,\qquad I\otimes\langle m\alpha|_E:\ |v\rangle\otimes|e\rangle\mapsto\langle m\alpha|e\rangle\,|v\rangle\tag{A-47}
$$

したがって $K_{m\alpha}|v\rangle$ は、相互作用後のベクトルを環境の基底で展開したときの、$|m\alpha\rangle_E$ の係数ベクトルです。異なる経路は環境の直交する方向に残ります。結果 $m$ の確率を求めるときは、各経路の係数ベクトルのノルムの2乗を足します。

**関連資料**　[環境の基底に沿った展開（Part VI）](partial_trace_reduced_density_matrix.md#p6)

$I\otimes|0_E\rangle$ は $d\times d$ の $I$ と $r\times1$ の $|0_E\rangle$ のテンソル積で $dr\times d$ 行列、$I\otimes\langle m\alpha|_E$ は $d\times dr$ 行列です。テンソル積の成分の定義 $(A\otimes B)_{(k,l),(k',l')}=A_{kk'}B_{ll'}$（Part III §2-d）は、行と列の数が違う行列にも、変えずに使います。系の添字 $k,k'$ は $0,\dots,d-1$、環境の添字 $l,l'$ は $0,\dots,r-1$ を走ります（$|0_E\rangle$ のように列が1つの行列では列の添字が、$\langle m\alpha|_E$ のように行が1つの行列では行の添字が、$0$ だけです）。

補題1（(A-1)：$(A\otimes B)(A'\otimes B')=AA'\otimes BB'$）の成分による証明と、補題3（$(A\otimes B)^\dagger=A^\dagger\otimes B^\dagger$）の証明は、成分の計算だけを使うので、積が定義される大きさなら、長方形の行列でも成り立ちます。

**環境と経路の意味**：設定の「環境」と「経路」が何を表すかと、設定が使う仮定を書きます。設定が使う仮定は、次の3つです。

1. 2つの系を合わせた系の状態空間は、2つの空間のテンソル積です（Part III §1）。
2. 外と相互作用しない系の純粋状態（状態ベクトル）は、ユニタリ演算子を掛けて変わります（量子力学の仮定の1つです）。
3. 射影測定では、ボルン則と射影仮説が成り立ちます（Part IV §2、付録A-3）。

**環境**は、系と相互作用する、系以外のものをまとめて呼ぶ名前です。たとえば、測定器の針や読み出しの回路、系のまわりの量子ビットです。系と環境を合わせた全体が外と相互作用しないとみなすと、仮定 2 から、全体の変化はユニタリ演算子 $U$ で書けます。測定器が結果を示すことは、$U$ を掛けたあとの環境の状態が、結果ごとに直交する状態に分かれることで表します。仮定 3 から、環境を射影測定して、結果を読み取ります。

**経路**は、同じ結果 $m$ に至る、途中で起きたことが違う道筋です。$\alpha$ は、同じ結果 $m$ に至る経路を区別する添字で、添字が $\alpha$ の経路を、経路 $\alpha$ と書きます。設定は、経路の違いが環境に残る場合で、環境の基底ベクトル $|m\alpha\rangle_E$ を結果 $m$ と経路 $\alpha$ の組ごとに1つずつ選ぶので、同じ結果 $m$ でも、経路が違えば、環境の基底ベクトルは直交します。たとえば、「環境から導く一般の測定」の初めに挙げた、射影測定の結果を取り違える可能性がある測定では、結果 $m$ に至る経路は、取り違えが起きない経路（$\alpha=1$）と、取り違えが起きる経路（$\alpha=2$）です。読み出しの回路に、取り違えが起きたかどうかの違いが残るので、2つの経路に、環境の直交する基底ベクトル $|m1\rangle_E$、$|m2\rangle_E$ を対応させます。

経路の記録が環境に残ると、環境を見ずに系だけの状態を求めたとき、異なる経路の項どうしが干渉しなくなります。二重スリットの実験で、粒子がどちらのスリットを通ったかの記録が残ると、干渉縞が消えるのと同じ仕組みです。(E3) で、経路ごとの環境の基底ベクトルが直交することから、異なる経路の項（交差項）が消えることを計算します。

**前提**：

- ボルン則と射影仮説（Part IV §2・§7、付録A-2・A-3 の (A-5)）：規格化された状態を、互いに直交し（異なる $\Pi,\Pi'$ で $\Pi\Pi'=0$）、和が単位行列になる射影演算子の組で測ると、射影演算子 $\Pi$ に対応する結果の確率は、$\Pi$ を作用させた状態のノルムの2乗です。測定後の状態は、$\Pi$ を作用させた状態を、確率の平方根で割ったものです（確率が正のとき）。付録A-2・A-3 は入力レジスタの射影演算子 $M_x$ の場合で、環境の基底から作る射影演算子にも、同じ規則を仮定します。
- 系だけを見たときの密度行列（付録A-5-1）：2つの系の純粋状態 $|\Phi\rangle=\sum_{x,y}c_{x,y}|x\rangle\otimes|y\rangle$ で、系1だけを見たときの状態は、系1のすべての観測量 $A$（$A^\dagger=A$）について、全体の期待値 $\langle\Phi|(A\otimes I)|\Phi\rangle$ を $\operatorname{tr}(\rho A)$ として再現する行列 $\rho$ です。付録A-5-1 では、2量子ビットで、再現する行列は、成分が (A-37) $(\rho_1)_{x,x'}=\sum_yc_{x,y}c_{x',y}^\ast$ の行列 $\rho_1$ だけであることを、(A-36)〜(A-38) と (A-20) で示しました。
- アンサンブルと条件付き確率：確率 $p_j$（$p_j\ge0$、$\sum_jp_j=1$）で、規格化された状態 $|\psi_j\rangle$ にある系の密度行列は $\sum_jp_j|\psi_j\rangle\langle\psi_j|$ です（(A-29)）。結果 $m$ の確率は、各 $|\psi_j\rangle$ で結果 $m$ が出る確率の、重み $p_j$ による平均です（全確率の法則）。結果 $m$ が出たという条件のもとで状態が $|\psi_j\rangle$ だった確率は、$p_j$ と「$|\psi_j\rangle$ で結果 $m$ が出る確率」の積を、結果 $m$ の確率で割ったものです（条件付き確率）。結果 $m$ のあとの系の状態は、各 $|\psi_j\rangle$ の測定後の状態を、条件付き確率で重みづけて足した密度行列です。

**方針**：

1. 環境の完全性関係で $|\Omega\rangle$ を環境の基底で展開し、各項の系の部分が $K_{m\alpha}|\Phi\rangle$ になることを示す（(E1)）。
2. 環境を測って結果 $m$ を読み取る確率を、ボルン則で求める（(E2)）。
3. 結果 $m$ のあとの全体の状態を射影仮説で求め、環境を見ないときに系のすべての観測量の期待値を再現する行列（環境をトレースアウトした行列）として、系の状態を求める（(E3)）。
4. 確率を、$E_m$ を $\alpha$ で足す形に広げて書く（(E4)）。
5. $U^\dagger U=I$ から完全性の条件を導き、逆に、完全性の条件を満たす組が、ある環境と $U$ から作れることを示す（(E5)）。
6. 状態がアンサンブルの場合に広げる（(E6)）。

**主張**：

1. 全体の状態 $|\Omega\rangle$ は、結果と経路の組ごとの、系の $K_{m\alpha}|\Phi\rangle$ と環境の $|m\alpha\rangle_E$ のテンソル積の和です。

$$
|\Omega\rangle=\sum_{m,\alpha}\big(K_{m\alpha}|\Phi\rangle\big)\otimes|m\alpha\rangle_E\tag{A-48}
$$

2. 環境を測って結果 $m$ を読み取る確率 $P(m)$ は、次のとおりです。

$$
P(m)=\sum_\alpha\big\|K_{m\alpha}\Phi\big\|^2\tag{A-49}
$$

3. 結果 $m$ のあとの系の状態 $\rho_m$（$P(m)>0$ のとき）は、次の密度行列です。

$$
\rho_m=\frac{\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger}{P(m)}\tag{A-50}
$$

4. A-5-2 の $E_m:=K_m^\dagger K_m$ を、$\alpha$ で足す形に広げます（各 $m$ に $\alpha$ が1つなら、A-5-2 の定義と同じです）。広げた $E_m$ で、確率は次のとおりです。

$$
E_m:=\sum_\alpha K_{m\alpha}^\dagger K_{m\alpha},\qquad P(m)=\langle\Phi|E_m|\Phi\rangle\tag{A-51}
$$

5. 組 $\{K_{m\alpha}\}$ は、次の完全性の条件を満たします。

$$
\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}=I\tag{A-52}
$$

逆に、完全性の条件を満たす任意の組 $\{K_{m\alpha}\}$（$K_{m\alpha}\in\mathbb C^{d\times d}$）は、ある環境と、あるユニタリ演算子 $U$ から、次の (A-46) の形で作れます。

$$
K_{m\alpha}:=\big(I\otimes\langle m\alpha|_E\big)\,U\,\big(I\otimes|0_E\rangle\big)\qquad(\text{A-46：再掲})
$$

6. 状態がアンサンブルの密度行列 $\rho=\sum_jp_j|\psi_j\rangle\langle\psi_j|$ のときも、結果 $m$ の確率 $P(m)$ と、測定後の状態 $\rho_m$（$P(m)>0$ のとき）は、次のとおりです（$\rho=|\Phi\rangle\langle\Phi|$ は、$j$ が1つで $p_1=1$ の場合です）。$E_m$ は (A-51) で広げたものです。

$$
P(m)=\operatorname{tr}\Big(\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger\Big),\qquad\rho_m=\frac{\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger}{P(m)},\qquad E_m=\sum_\alpha K_{m\alpha}^\dagger K_{m\alpha}\tag{A-53}
$$

**導出**：

<a id="A-5-3-2"></a>

#### A-5-3-2. E1・E2　環境の展開と結果の確率

*(E1) 作用後の全体の状態*：環境の基底は正規直交なので、基底ベクトルどうしの内積は、次のとおりです。

$$
\langle m\alpha|m'\alpha'\rangle_E=\delta_{mm'}\delta_{\alpha\alpha'}\tag{A-54}
$$

環境の基底の完全性関係を導きます。計算基底の完全性関係 (A-14) を、再掲します。

$$
\sum_j|j\rangle\langle j|=I\qquad(\text{A-14：再掲})
$$

(A-14) は計算基底の場合なので、一般の正規直交基底で示します。$\mathbb C^n$ の正規直交基底を $\{|e_i\rangle\}$（$i=1,\dots,n$、$\langle e_i|e_j\rangle=\delta_{ij}$）とします。任意の $|v\rangle\in\mathbb C^n$ は、基底の線形結合 $|v\rangle=\sum_jc_j|e_j\rangle$ で書けます。左から $\langle e_i|$ を掛けると、正規直交性から $j=i$ の項だけが残り、係数は内積で求まります。

$$
\langle e_i|v\rangle=\sum_jc_j\langle e_i|e_j\rangle=c_i
$$

$|v\rangle$ の展開の係数 $c_i$ を $\langle e_i|v\rangle$ に置き換えます。数 $\langle e_i|v\rangle$ をケット $|e_i\rangle$ の右に書くと、$|v\rangle$ の左に行列 $\sum_i|e_i\rangle\langle e_i|$ が掛かった形になります。

$$
|v\rangle=\sum_i|e_i\rangle\langle e_i|v\rangle=\Big(\sum_i|e_i\rangle\langle e_i|\Big)|v\rangle
$$

すべての $|v\rangle$ で成り立つので、$|v\rangle$ に計算基底の各ベクトルを入れると、$\sum_i|e_i\rangle\langle e_i|$ の各列は、$I_n$ の同じ列と等しくなります。

$$
\sum_i|e_i\rangle\langle e_i|=I_n\tag{A-55}
$$

(A-55) の $\{|e_i\rangle\}$ を、環境の基底 $\{|m\alpha\rangle_E\}$（$n=r$）に置き換えます。

$$
\sum_{m,\alpha}|m\alpha\rangle_E\langle m\alpha|_E=I_E\tag{A-56}
$$

テンソル積の和と単位行列についての補題2 を、再掲します。

$$
A\otimes(B+B')=A\otimes B+A\otimes B',\qquad I_m\otimes I_n=I_{mn}\qquad(\text{補題2：再掲})
$$

補題2 の $I_m\otimes I_n=I_{mn}$ から、$I\otimes I_E$ は $\mathcal H\otimes\mathcal H_E$ の単位行列です。$I\otimes I_E$ の $I_E$ に、(A-56) を入れます。

$$
I\otimes I_E=I\otimes\sum_{m,\alpha}|m\alpha\rangle_E\langle m\alpha|_E
$$

補題2（$A\otimes(B+B')=A\otimes B+A\otimes B'$）を、和の項ごとにくり返し使って、和をテンソル積の外に出します。

$$
I\otimes I_E=\sum_{m,\alpha}I\otimes|m\alpha\rangle_E\langle m\alpha|_E
$$

$|\Omega\rangle$ に、両辺を作用させます。

$$
|\Omega\rangle=\sum_{m,\alpha}\big(I\otimes|m\alpha\rangle_E\langle m\alpha|_E\big)|\Omega\rangle
$$

テンソル積の作用の式 (III-1) と、$K_{m\alpha}$ の両端の写像 (A-47) を、再掲します。

$$
(A\otimes B)\big(|u\rangle\otimes|v\rangle\big)=A|u\rangle\otimes B|v\rangle\qquad(\text{III-1：再掲})
$$

$$
I\otimes|0_E\rangle:\ |v\rangle\mapsto|v\rangle\otimes|0_E\rangle,\qquad I\otimes\langle m\alpha|_E:\ |v\rangle\otimes|e\rangle\mapsto\langle m\alpha|e\rangle\,|v\rangle\qquad(\text{A-47：再掲})
$$

各項を、系の部分と環境の部分に分けます。任意の $|u\rangle\in\mathcal H$、$|f\rangle\in\mathcal H_E$ について、次の式が成り立ちます。第1の等号は、(III-1) を $A=I$、$B=|m\alpha\rangle_E\langle m\alpha|_E$ として使ったものです。第2の等号は、数 $\langle m\alpha|f\rangle$ を前に出したものです。第3の等号は、(A-47) の $I\otimes\langle m\alpha|_E$ の写像です。

$$
\big(I\otimes|m\alpha\rangle_E\langle m\alpha|_E\big)\big(|u\rangle\otimes|f\rangle\big)=|u\rangle\otimes|m\alpha\rangle_E\langle m\alpha|f\rangle=\langle m\alpha|f\rangle\,|u\rangle\otimes|m\alpha\rangle_E=\Big[\big(I\otimes\langle m\alpha|_E\big)\big(|u\rangle\otimes|f\rangle\big)\Big]\otimes|m\alpha\rangle_E
$$

上の式は、$|u\rangle\otimes|f\rangle$ の形のベクトルについての式です。$|\Omega\rangle$ をこの形のベクトルの和で書いて、各項に使います。系の計算基底を $|k\rangle$（$k=0,\dots,d-1$）、環境の計算基底を $|l\rangle_E$（$l=0,\dots,r-1$）とします。

付録A-1 節の記法の宣言で、$\mathcal H_A\otimes\mathcal H_B$ の基底は $|k\rangle\otimes|l\rangle$ でした。$\mathcal H_A$、$\mathcal H_B$ を $\mathcal H$、$\mathcal H_E$ に置き換えると、$\mathcal H\otimes\mathcal H_E$ の基底は $|k\rangle\otimes|l\rangle_E$ です。$|\Omega\rangle$ を、係数 $\gamma_{k,l}\in\mathbb C$ で展開します。

$$
|\Omega\rangle=\sum_{k,l}\gamma_{k,l}\,|k\rangle\otimes|l\rangle_E
$$

行列の線形性 (III-3)を、再掲します。

$$
M\Big(\sum_ic_i|v_i\rangle\Big)=\sum_ic_i\,M|v_i\rangle\qquad(\text{(III-3) の線形性：再掲})
$$

$I\otimes|m\alpha\rangle_E\langle m\alpha|_E$ を、線形性で、展開の各項に作用させます（第1の等号）。各項は、上の式の $|u\rangle=|k\rangle$、$|f\rangle=|l\rangle_E$ の場合です（第2の等号）。

$$
\big(I\otimes|m\alpha\rangle_E\langle m\alpha|_E\big)|\Omega\rangle=\sum_{k,l}\gamma_{k,l}\big(I\otimes|m\alpha\rangle_E\langle m\alpha|_E\big)\big(|k\rangle\otimes|l\rangle_E\big)=\sum_{k,l}\gamma_{k,l}\Big[\big(I\otimes\langle m\alpha|_E\big)\big(|k\rangle\otimes|l\rangle_E\big)\Big]\otimes|m\alpha\rangle_E
$$

テンソル積の左の因子についての線形性（付録A-1 節の事実1）を、再掲します。

$$
(c|u\rangle)\otimes|v\rangle=c\,\big(|u\rangle\otimes|v\rangle\big)=|u\rangle\otimes(c|v\rangle),\qquad(|u_1\rangle+|u_2\rangle)\otimes|v\rangle=|u_1\rangle\otimes|v\rangle+|u_2\rangle\otimes|v\rangle\qquad(\text{事実1：再掲})
$$

右辺の和と係数を、元に戻します。事実1 で、和と係数 $\gamma_{k,l}$ を、角括弧の中に入れます（第1の等号）。角括弧の中では、線形性で、和と係数を $I\otimes\langle m\alpha|_E$ の右に入れます（第2の等号）。右に入った和は、$|\Omega\rangle$ の展開そのものです（第3の等号）。

$$
\sum_{k,l}\gamma_{k,l}\Big[\big(I\otimes\langle m\alpha|_E\big)\big(|k\rangle\otimes|l\rangle_E\big)\Big]\otimes|m\alpha\rangle_E=\Big[\sum_{k,l}\gamma_{k,l}\big(I\otimes\langle m\alpha|_E\big)\big(|k\rangle\otimes|l\rangle_E\big)\Big]\otimes|m\alpha\rangle_E=\Big[\big(I\otimes\langle m\alpha|_E\big)\sum_{k,l}\gamma_{k,l}\,|k\rangle\otimes|l\rangle_E\Big]\otimes|m\alpha\rangle_E=\Big[\big(I\otimes\langle m\alpha|_E\big)|\Omega\rangle\Big]\otimes|m\alpha\rangle_E
$$

したがって、$|\Omega\rangle$ でも、上の式と同じ形が成り立ちます。

$$
\big(I\otimes|m\alpha\rangle_E\langle m\alpha|_E\big)|\Omega\rangle=\Big[\big(I\otimes\langle m\alpha|_E\big)|\Omega\rangle\Big]\otimes|m\alpha\rangle_E
$$

$|\Omega\rangle$ に完全性関係を作用させた式（第1の等号）の、和の各項を、この式で置き換えます（第2の等号）。

$$
|\Omega\rangle=\sum_{m,\alpha}\big(I\otimes|m\alpha\rangle_E\langle m\alpha|_E\big)|\Omega\rangle=\sum_{m,\alpha}\Big[\big(I\otimes\langle m\alpha|_E\big)|\Omega\rangle\Big]\otimes|m\alpha\rangle_E
$$

全体の状態の定義 (A-45) を、再掲します。

$$
|\Omega\rangle:=U\big(|\Phi\rangle\otimes|0_E\rangle\big)\qquad(\text{A-45：再掲})
$$

角括弧の中に、(A-45) を入れます。

$$
\big(I\otimes\langle m\alpha|_E\big)|\Omega\rangle=\big(I\otimes\langle m\alpha|_E\big)\,U\big(|\Phi\rangle\otimes|0_E\rangle\big)
$$

$K_{m\alpha}$ の定義 (A-46) と、両端の写像 (A-47) を、再掲します。

$$
K_{m\alpha}:=\big(I\otimes\langle m\alpha|_E\big)\,U\,\big(I\otimes|0_E\rangle\big)\qquad(\text{A-46：再掲})
$$

$$
I\otimes|0_E\rangle:\ |v\rangle\mapsto|v\rangle\otimes|0_E\rangle,\qquad I\otimes\langle m\alpha|_E:\ |v\rangle\otimes|e\rangle\mapsto\langle m\alpha|e\rangle\,|v\rangle\qquad(\text{A-47：再掲})
$$

(A-47) の $I\otimes|0_E\rangle$ の写像から $|\Phi\rangle\otimes|0_E\rangle=\big(I\otimes|0_E\rangle\big)|\Phi\rangle$ と書くと、(A-46) の形になります。

$$
\big(I\otimes\langle m\alpha|_E\big)|\Omega\rangle=\big(I\otimes\langle m\alpha|_E\big)\,U\,\big(I\otimes|0_E\rangle\big)|\Phi\rangle=K_{m\alpha}|\Phi\rangle
$$

角括弧の中を、$K_{m\alpha}|\Phi\rangle$ に置き換えます。

$$
|\Omega\rangle=\sum_{m,\alpha}\big(K_{m\alpha}|\Phi\rangle\big)\otimes|m\alpha\rangle_E
$$

これで、主張 1 の (A-48)（全体の状態が、系の $K_{m\alpha}|\Phi\rangle$ と環境の $|m\alpha\rangle_E$ のテンソル積の和になること）が示せました。

*(E2) 結果 $m$ の確率*：結果 $m$ だけを読み取り、経路 $\alpha$ は区別しないので、結果 $m$ に対応する演算子として、すべての $\alpha$ の $|m\alpha\rangle_E$ への射影を足した、次の $\Pi_m$ を使います。

$$
\Pi_m:=I\otimes\sum_\alpha|m\alpha\rangle_E\langle m\alpha|_E\tag{A-57}
$$

積の共役転置の式 (P1)（A-5-2）、テンソル積の共役転置の補題3、補題2、環境の基底の完全性関係 (A-56) を、再掲します。

$$
(ST)^\dagger=T^\dagger S^\dagger\qquad(\text{P1：再掲})
$$

$$
(A\otimes B)^\dagger=A^\dagger\otimes B^\dagger\qquad(\text{補題3：再掲})
$$

$$
A\otimes(B+B')=A\otimes B+A\otimes B',\qquad I_m\otimes I_n=I_{mn}\qquad(\text{補題2：再掲})
$$

$$
\sum_{m,\alpha}|m\alpha\rangle_E\langle m\alpha|_E=I_E\qquad(\text{A-56：再掲})
$$

$\{\Pi_m\}$ が、ボルン則の射影演算子の組であることを確かめます。(P1) から $\big(|m\alpha\rangle_E\langle m\alpha|_E\big)^\dagger=|m\alpha\rangle_E\langle m\alpha|_E$ で、和の共役転置は共役転置の和です（成分ごとに、和の複素共役は複素共役の和だからです。A-5-2 の (P1) の導出）。補題3 と $I^\dagger=I$ から、$\Pi_m$ はエルミートです。$m$ で足すと、補題2 と (A-56) から、単位行列です。

$$
\Pi_m^\dagger=\Pi_m,\qquad\sum_m\Pi_m=I\otimes\sum_{m,\alpha}|m\alpha\rangle_E\langle m\alpha|_E=I\otimes I_E
$$

テンソル積どうしの積の式 (A-1) と、環境の基底の内積 (A-54) を、再掲します。

$$
(A\otimes B)(A'\otimes B')=AA'\otimes BB'\qquad(\text{A-1：再掲})
$$

$$
\langle m\alpha|m'\alpha'\rangle_E=\delta_{mm'}\delta_{\alpha\alpha'}\qquad(\text{A-54：再掲})
$$

(A-1) で $\Pi_m\Pi_{m'}$ を作ると、環境の部分は、$\langle m\alpha|m'\alpha'\rangle_E=\delta_{mm'}\delta_{\alpha\alpha'}$ から、$\alpha'=\alpha$ の項だけが残り、係数 $\delta_{mm'}$ が付きます。$\delta_{mm'}$ が零でないのは $m'=m$ のときだけなので、$\langle m'\alpha|_E$ を $\langle m\alpha|_E$ と書けます。

$$
\Pi_m\Pi_{m'}=I\otimes\sum_\alpha\sum_{\alpha'}|m\alpha\rangle_E\langle m\alpha|m'\alpha'\rangle_E\langle m'\alpha'|_E=\delta_{mm'}\,I\otimes\sum_\alpha|m\alpha\rangle_E\langle m\alpha|_E=\delta_{mm'}\,\Pi_m
$$

$m'=m$ では $\Pi_m^2=\Pi_m$、$m'\neq m$ では $\Pi_m\Pi_{m'}=0$ で、入力レジスタの射影演算子の式 (A-2) と同じ形です。

$$
M_xM_{x'}=\delta_{xx'}\,M_x\qquad(\text{A-2：再掲})
$$

(III-1) を、再掲します。

$$
(A\otimes B)\big(|u\rangle\otimes|v\rangle\big)=A|u\rangle\otimes B|v\rangle\qquad(\text{III-1：再掲})
$$

$\Pi_m$ を $|u\rangle\otimes|m'\alpha'\rangle_E$（$|u\rangle\in\mathcal H$）に作用させると、(III-1) と $\langle m\alpha|m'\alpha'\rangle_E=\delta_{mm'}\delta_{\alpha\alpha'}$ から、$\alpha=\alpha'$ の項だけが残ります。$\delta_{mm'}$ が零でないのは $m=m'$ のときだけなので、$|m\alpha'\rangle_E$ を $|m'\alpha'\rangle_E$ と書けます。

$$
\Pi_m\big(|u\rangle\otimes|m'\alpha'\rangle_E\big)=|u\rangle\otimes\sum_\alpha|m\alpha\rangle_E\,\delta_{mm'}\delta_{\alpha\alpha'}=\delta_{mm'}\,|u\rangle\otimes|m'\alpha'\rangle_E
$$

(E1) で示した (A-48) を、再掲します。

$$
|\Omega\rangle=\sum_{m,\alpha}\big(K_{m\alpha}|\Phi\rangle\big)\otimes|m\alpha\rangle_E\qquad(\text{A-48：再掲})
$$

$m'=m$ の項は変わらずに残り、$m'\neq m$ の項は零になります。(A-48) の $|\Omega\rangle$ の和に作用させると、結果 $m$ の項だけが残ります。

$$
\Pi_m|\Omega\rangle=\sum_\alpha\big(K_{m\alpha}|\Phi\rangle\big)\otimes|m\alpha\rangle_E\tag{A-58}
$$

テンソル積どうしの内積の式 (IV-2) と、(P1) を、再掲します。

$$
\big(\langle a|\langle b|\big)\big(|c\rangle|d\rangle\big)=\langle a|c\rangle\,\langle b|d\rangle\qquad(\text{IV-2：再掲})
$$

$$
(ST)^\dagger=T^\dagger S^\dagger\qquad(\text{P1：再掲})
$$

ボルン則を使うために、$|\Omega\rangle$ が規格化されていることを確かめます。テンソル積どうしの内積は、(IV-2) から、内積の積です。(P1) から、$|\Omega\rangle$ のブラは $\big\langle\Phi\otimes0_E\big|U^\dagger$ です。$U^\dagger U=I$ と、内積の積と、$\langle\Phi|\Phi\rangle=\langle0_E|0_E\rangle=1$ を使います。

$$
\langle\Omega|\Omega\rangle=\big\langle\Phi\otimes0_E\big|U^\dagger U\big|\Phi\otimes0_E\big\rangle=\langle\Phi|\Phi\rangle\langle0_E|0_E\rangle=1
$$

$|\Omega\rangle$ を $\{\Pi_m\}$ で測ると、ボルン則から、結果 $m$ の確率は $\|\Pi_m\Omega\|^2$ です。ノルムの2乗を、$\Pi_m|\Omega\rangle$ どうしの内積として、和の項ごとに内積の積で展開します。

$$
P(m)=\big\|\Pi_m\Omega\big\|^2=\sum_{\alpha,\alpha'}\big\langle K_{m\alpha'}\Phi\big|K_{m\alpha}\Phi\big\rangle\,\langle m\alpha'|m\alpha\rangle_E
$$

$\langle m\alpha'|m\alpha\rangle_E=\delta_{\alpha\alpha'}$ なので、$\alpha'=\alpha$ の項だけが残ります。同じケットどうしの内積は、ノルムの2乗です。

$$
P(m)=\sum_\alpha\big\|K_{m\alpha}\Phi\big\|^2
$$

これで、主張 2 の (A-49)（環境を測って結果 $m$ を読み取る確率が、$\sum_\alpha\|K_{m\alpha}\Phi\|^2$ であること）が示せました。

<a id="A-5-3-3"></a>

#### A-5-3-3. E3　条件付き状態と部分トレース

*(E3) 測定後の系の状態*：$P(m)>0$ とします。射影仮説から、結果 $m$ が出たあとの全体の状態は、次の規格化された状態です。

$$
|\Omega_m\rangle:=\frac{\Pi_m|\Omega\rangle}{\sqrt{P(m)}}\tag{A-59}
$$

読み取るのは結果 $m$ だけで、経路 $\alpha$ は読み取らず、環境はもう見ません。結果 $m$ のあとの系の状態を、測定前の系の状態 $\rho$ と区別して、$\rho_m$ と書きます。全体の状態 $|\Omega_m\rangle$ は、系のベクトルと環境のベクトルのテンソル積の和で、系だけの状態ベクトルが取り出せるとは限りません。その例が、付録A-5-1 で調べた2量子ビットの状態 $|\Phi^+\rangle$ です。

$$
|\Phi^+\rangle=\frac1{\sqrt2}\big(|0\rangle|0\rangle+|1\rangle|1\rangle\big)\qquad(\text{付録A-5-1：再掲})
$$

$|\Phi^+\rangle$ の各項 $|0\rangle|0\rangle$、$|1\rangle|1\rangle$ では、左の因子が系1の基底ベクトル、右の因子が系2の基底ベクトルです。$|\Phi^+\rangle$ という記号は、2量子ビット全体の状態ベクトルに付けた名前で、系1と系2のそれぞれの状態を表すものではありません。Part III §2-f-5 では、どんな1量子ビットの状態 $|u\rangle,|v\rangle$ を選んでも、$|\Phi^+\rangle$ が $|u\rangle\otimes|v\rangle$ と等しくならないことを示しました。

$$
|\Phi^+\rangle\neq|u\rangle\otimes|v\rangle\qquad(\text{Part III §2-f-5：再掲})
$$

したがって、系1と系2に、状態ベクトルを1つずつ割り当てることはできません。全体の $|\Phi^+\rangle$ は状態ベクトルなので、全体としては純粋状態です。一方、付録A-5-1 では、系1だけを見たときの密度行列が $\rho_1=\frac12I$ になることを示しました。$\frac12I$ は、次の (A-33) から、どの状態ベクトル $|\psi\rangle$ の $|\psi\rangle\langle\psi|$ とも等しくないので、系1だけの状態は混合状態です（混合状態の定義は付録A-5-1）。

$$
\frac12I\neq|\psi\rangle\langle\psi|\qquad(\text{A-33：再掲})
$$

<!-- 出典（ベル状態）：Nielsen & Chuang, Quantum Computation and Quantum Information, 10th Anniversary Ed. (2010), §1.3.6 "Example: Bell states"（4つの状態をベル状態、または EPR 対と呼ぶ）。Wikipedia "Bell state"（|Φ±⟩=(|00⟩±|11⟩)/√2、|Ψ±⟩=(|01⟩±|10⟩)/√2）。 -->
$|\Phi^+\rangle$ には、名前があります。2量子ビットの次の4つの状態を、**ベル状態**と呼びます（それぞれの式で、左辺と右辺の複号は同順です）。

$$
|\Phi^\pm\rangle=\frac1{\sqrt2}\big(|0\rangle|0\rangle\pm|1\rangle|1\rangle\big),\qquad|\Psi^\pm\rangle=\frac1{\sqrt2}\big(|0\rangle|1\rangle\pm|1\rangle|0\rangle\big)
$$

記号の右上の $+$、$-$ は、式の中の符号を表します。$|\Phi^+\rangle$ は、$|\Phi^\pm\rangle$ の式で符号を $+$ に選んだもので、ベル状態の1つです。$|\Phi^-\rangle$、$|\Psi^\pm\rangle$ は、本書では、このあと使いません。

ベル状態 $|\Phi^+\rangle$ の例のように、全体の状態が状態ベクトルでも、系だけの状態は、状態ベクトルで書けるとは限りません。結果 $m$ のあとの系の状態 $\rho_m$ も、状態ベクトルで書けるとは限りません。そこで、前提の「系だけを見たときの密度行列」のとおり、系の状態を、系の観測量の期待値で定めます。$\rho_m$ は、系のすべての観測量 $A$ について、全体の期待値 $\langle\Omega_m|(A\otimes I_E)|\Omega_m\rangle$ を $\operatorname{tr}(\rho_mA)$ として再現する $d\times d$ の行列です。

**期待値から $\rho_m$ を求める**：付録A-5-1 の③では、結果を記録しない場合の状態を、期待値を (A-17) でトレースに書き直して (A-18)・(A-19) と求め、(A-20) で1つに決めました。$\rho_m$ も、同じ流れで求めます。(E2) の (A-58) を、再掲します。

$$
\Pi_m|\Omega\rangle=\sum_\alpha\big(K_{m\alpha}|\Phi\rangle\big)\otimes|m\alpha\rangle_E\qquad(\text{A-58：再掲})
$$

(A-59) に (A-58) を入れると、$|\Omega_m\rangle$ は次の和です。

$$
|\Omega_m\rangle=\frac{1}{\sqrt{P(m)}}\sum_\alpha\big(K_{m\alpha}|\Phi\rangle\big)\otimes|m\alpha\rangle_E
$$

(III-1) を、再掲します。

$$
(A\otimes B)\big(|u\rangle\otimes|v\rangle\big)=A|u\rangle\otimes B|v\rangle\qquad(\text{III-1：再掲})
$$

(III-1) を和の各項に、$A$ と $I_E$ のテンソル積として使います。$I_E|m\alpha\rangle_E=|m\alpha\rangle_E$ なので、$A\otimes I_E$ は、系の部分だけに $A$ を掛けます。

$$
(A\otimes I_E)|\Omega_m\rangle=\frac{1}{\sqrt{P(m)}}\sum_\alpha\big(AK_{m\alpha}|\Phi\rangle\big)\otimes|m\alpha\rangle_E
$$

(IV-2) と (P1) を、再掲します。

$$
\big(\langle a|\langle b|\big)\big(|c\rangle|d\rangle\big)=\langle a|c\rangle\,\langle b|d\rangle\qquad(\text{IV-2：再掲})
$$

$$
(ST)^\dagger=T^\dagger S^\dagger\qquad(\text{P1：再掲})
$$

$|\Omega_m\rangle$ と $(A\otimes I_E)|\Omega_m\rangle$ の内積を、(E2) と同じく、和の項ごとに (IV-2) の内積の積で展開します。$\sqrt{P(m)}$ は正の実数なので、2つの係数の積は $1/P(m)$ です。(P1) から、$K_{m\alpha'}|\Phi\rangle$ のブラは $\langle\Phi|K_{m\alpha'}^\dagger$ です。

$$
\langle\Omega_m|(A\otimes I_E)|\Omega_m\rangle=\frac{1}{P(m)}\sum_{\alpha,\alpha'}\langle\Phi|K_{m\alpha'}^\dagger AK_{m\alpha}|\Phi\rangle\,\langle m\alpha'|m\alpha\rangle_E
$$

環境の基底の内積 (A-54) を、再掲します。

$$
\langle m\alpha|m'\alpha'\rangle_E=\delta_{mm'}\delta_{\alpha\alpha'}\qquad(\text{A-54：再掲})
$$

(A-54) から $\langle m\alpha'|m\alpha\rangle_E=\delta_{\alpha\alpha'}$ なので、$\alpha'\neq\alpha$ の項（交差項）が消え、$\alpha'=\alpha$ の項だけが残ります。交差項が消えるのは、経路ごとの環境の基底ベクトルが直交するからです。

$$
\langle\Omega_m|(A\otimes I_E)|\Omega_m\rangle=\frac{1}{P(m)}\sum_\alpha\langle\Phi|K_{m\alpha}^\dagger AK_{m\alpha}|\Phi\rangle
$$

付録A-5-1 の③の (A-15)・(A-16) と、そこから導いた (A-17) を、再掲します。

$$
\langle\varphi|B|\varphi\rangle=\operatorname{tr}\big(|\varphi\rangle\langle\varphi|\,B\big),\qquad\operatorname{tr}(XY)=\operatorname{tr}(YX)\qquad(\text{A-15・A-16：再掲})
$$

$$
\langle\Phi|K_m^\dagger AK_m|\Phi\rangle=\operatorname{tr}\big(K_m\rho K_m^\dagger\,A\big)\qquad(\text{A-17：再掲})
$$

(A-17) の導出（(A-15) と (A-16)）は、$K_m$ が (A-6) を満たすことを使わないので、$K_m$ を $K_{m\alpha}$ に置き換えても成り立ちます。和の各項を、トレースに書き直します。

$$
\langle\Phi|K_{m\alpha}^\dagger AK_{m\alpha}|\Phi\rangle=\operatorname{tr}\big(K_{m\alpha}\rho K_{m\alpha}^\dagger\,A\big)
$$

(A-18) を、再掲します。

$$
\langle A\rangle=\operatorname{tr}\Big(\Big[\sum_mK_m\rho K_m^\dagger\Big]A\Big)\qquad(\text{A-18：再掲})
$$

(A-18) を導いたときと同じく、トレースの線形性（付録A-5-1）で、和と $1/P(m)$ をトレースの中に入れ、行列の積の分配法則で、共通の因子 $A$ を和の外に括り出します。

$$
\langle\Omega_m|(A\otimes I_E)|\Omega_m\rangle=\operatorname{tr}\Big(\Big[\frac{\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger}{P(m)}\Big]A\Big)
$$

角括弧の中の行列は $A$ によらず、系のすべての観測量 $A$ について、全体の期待値を再現します。$\rho_m$ も同じ期待値を再現するので、すべての $A$ で $\operatorname{tr}(\rho_mA)$ と右辺が等しくなります。トレースの等式から行列が等しいことを導く式は、(A-20) です。

$$
\Big[\ \operatorname{tr}(XA)=\operatorname{tr}(YA)\ \ (\forall A=A^\dagger\in\mathbb C^{d\times d})\ \Big]\ \Longrightarrow\ X=Y\qquad(\text{A-20：再掲})
$$

$X=\rho_m$、$Y$ を角括弧の中の行列とすると、$\rho_m$ は角括弧の中の行列に等しくなります。

$$
\rho_m=\frac{\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger}{P(m)}
$$

これで、主張 3 の (A-50)（結果 $m$ のあとの系の状態が、$\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger/P(m)$ であること）が示せました。

結果を記録しない場合の状態を表す行列 (A-19) を、再掲します。

$$
\sum_mK_m\rho K_m^\dagger\qquad(\text{A-19：再掲})
$$

(A-50) の分子 $\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger$ を、結果 $m$ でも足すと、$\sum_{m,\alpha}K_{m\alpha}\rho K_{m\alpha}^\dagger$ です。(A-19) の結果の添字 $m$ を組 $(m,\alpha)$ に置き換えた行列で、結果 $m$ も経路 $\alpha$ も記録しない場合の状態です。

**環境をトレースアウトする**：$\rho_m$ を、全体の密度行列 $|\Omega_m\rangle\langle\Omega_m|$ の成分から作る方法を書きます。(E1) と同じく、系の計算基底を $|k\rangle$（$k=0,\dots,d-1$）、環境の計算基底を $|l\rangle_E$（$l=0,\dots,r-1$）とし、$|\Omega_m\rangle$ を展開します。

$$
|\Omega_m\rangle=\sum_{k,l}w_{k,l}\,|k\rangle\otimes|l\rangle_E
$$

付録A-5-1 では、2量子ビットの純粋状態 $|\Phi\rangle=\sum_{x,y}c_{x,y}|x\rangle\otimes|y\rangle$ で、系1だけを見たときの状態 $\rho_1$ を求めました。

$$
(\rho_1)_{x,x'}=\sum_yc_{x,y}c_{x',y}^\ast,\qquad\langle\Phi|(A\otimes I)|\Phi\rangle=\operatorname{tr}(\rho_1A)\qquad(\text{A-37・A-38：再掲})
$$

(A-36)〜(A-38) の導出で使ったのは、(III-1)、(IV-2)、基底の正規直交性、トレースの定義、行列の積の成分の式で、どれも添字の範囲によりません。系1を系、系2を環境とし、$x$ を $k$（$0,\dots,d-1$）、$y$ を $l$（$0,\dots,r-1$）、$c_{x,y}$ を $w_{k,l}$、$|\Phi\rangle$ を $|\Omega_m\rangle$、$\rho_1$ を $\rho_m$ に置き換えます。

$$
(\rho_m)_{k,k'}=\sum_lw_{k,l}\,w_{k',l}^\ast,\qquad\langle\Omega_m|(A\otimes I_E)|\Omega_m\rangle=\operatorname{tr}(\rho_mA)\tag{A-60}
$$

(A-20) と、主張 3 の (A-50) を、再掲します。

$$
\Big[\ \operatorname{tr}(XA)=\operatorname{tr}(YA)\ \ (\forall A=A^\dagger\in\mathbb C^{d\times d})\ \Big]\ \Longrightarrow\ X=Y\qquad(\text{A-20：再掲})
$$

$$
\rho_m=\frac{\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger}{P(m)}\qquad(\text{A-50：再掲})
$$

(A-60) の成分の行列も、すべての $A$ で期待値を再現するので、(A-20) から、(A-50) の $\rho_m$ と同じ行列です。

全体の密度行列 $|\Omega_m\rangle\langle\Omega_m|$ は $dr\times dr$ 行列で、行の番号は系と環境の添字の組 $(k,l)$、列の番号は組 $(k',l')$ です。ケット $|\Omega_m\rangle$ の $(k,l)$ 成分は $w_{k,l}$ で、ブラ $\langle\Omega_m|$ は共役転置なので、$(k',l')$ 成分は $w_{k',l'}^\ast$ です。ケットとブラの積の成分は、2つの成分の積です。

$$
\big(|\Omega_m\rangle\langle\Omega_m|\big)_{(k,l),(k',l')}=w_{k,l}\,w_{k',l'}^\ast
$$

系の添字の組 $(k,k')$ を1つ決め、$|\Omega_m\rangle\langle\Omega_m|$ から、行が $(k,l)$、列が $(k',l')$（$l,l'=0,\dots,r-1$）の成分を取り出した $r\times r$ 行列（ブロック）を、$R^{(k,k')}$ と書きます。

$$
\big(R^{(k,k')}\big)_{l,l'}:=\big(|\Omega_m\rangle\langle\Omega_m|\big)_{(k,l),(k',l')}=w_{k,l}\,w_{k',l'}^\ast
$$

$R^{(k,k')}$ の対角成分は $l'=l$ の成分です。付録A-5-1 の③のトレースの定義を、再掲します。

$$
\operatorname{tr}M=\sum_jM_{jj}\qquad(\text{トレースの定義：再掲})
$$

ブロック $R^{(k,k')}$ のトレースを $(k,k')$ 成分とする $d\times d$ 行列を作る操作を、**環境をトレースアウトする**（部分トレースを取る）と呼び、$\operatorname{Tr}_E$ と書きます。$|\Omega_m\rangle\langle\Omega_m|$ の環境をトレースアウトした行列の成分は、次の式で定めます。

$$
\Big(\operatorname{Tr}_E\big(|\Omega_m\rangle\langle\Omega_m|\big)\Big)_{k,k'}:=\operatorname{tr}R^{(k,k')}\qquad(k,k'=0,\dots,d-1)\tag{A-61}
$$

(A-60) を、再掲します。

$$
(\rho_m)_{k,k'}=\sum_lw_{k,l}\,w_{k',l}^\ast,\qquad\langle\Omega_m|(A\otimes I_E)|\Omega_m\rangle=\operatorname{tr}(\rho_mA)\qquad(\text{A-60：再掲})
$$

(A-61) の成分を、(A-60) の成分まで書き直します。第1の等号は、(A-61) です。第2の等号は、トレースの定義です。第3の等号は、$R^{(k,k')}$ の成分の式で $l'=l$ としたものです。第4の等号は、(A-60) の左の式です。

$$
\Big(\operatorname{Tr}_E\big(|\Omega_m\rangle\langle\Omega_m|\big)\Big)_{k,k'}=\operatorname{tr}R^{(k,k')}=\sum_l\big(R^{(k,k')}\big)_{l,l}=\sum_lw_{k,l}\,w_{k',l}^\ast=(\rho_m)_{k,k'}
$$

![環境のトレースアウト：全体の密度行列をブロックに分け、各ブロックの対角成分を足す](figures/mp18_partial_trace_blocks.png)

*$d=2$、$r=3$ の場合の、(A-61) の計算の形です。左は $|\Omega_m\rangle\langle\Omega_m|$（$6\times6$）で、成分は $w_{k,l}\,w_{k',l'}^\ast$ です。系の添字の組 $(k,k')$ ごとの $3\times3$ のブロック $R^{(k,k')}$ を、色で分けています。濃い色の成分は、ブロックの対角成分（$l=l'$）です。右の $2\times2$ 行列の $(k,k')$ 成分は、同じ色のブロックの濃い成分の和（ブロックのトレース）で、上の式のとおり $\sum_lw_{k,l}\,w_{k',l}^\ast$ です。図を描くときに、ランダムな複素数の $w_{k,l}$ で、ブロックのトレースが (A-60) の成分と一致することを、計算して確かめています。*

すべての $(k,k')$ で成分が一致するので、$\operatorname{Tr}_E\big(|\Omega_m\rangle\langle\Omega_m|\big)$ は、(A-60) の成分の行列 $\rho_m$ と、行列として等しくなります。この $\rho_m$ は、(A-20) から、(A-50) の $\rho_m$ と同じ行列でした。(A-50) の右辺まで並べると、次の式になります。

$$
\operatorname{Tr}_E\big(|\Omega_m\rangle\langle\Omega_m|\big)=\rho_m=\frac{\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger}{P(m)}\tag{A-62}
$$

(A-62) の左の等号は、全体の密度行列 $|\Omega_m\rangle\langle\Omega_m|$ から系の状態を作る式で、右の等号は、系の演算子 $K_{m\alpha}$ から系の状態を作る式です。

**成分の規格化**：$|\Omega_m\rangle$ の成分 $w_{k,l}$ の絶対値の2乗を、すべての $(k,l)$ で足すと $1$ になることを示します。$w_{k,l}$ は $|\Omega_m\rangle$ の成分なので、結果 $m$ ごとに値が違い、この式は結果 $m$ ごとに成り立ちます。全体の密度行列の成分の式、外積のトレースの式 (A-41)、$|\Omega_m\rangle$ の定義 (A-59)、(E2) の確率の式を、再掲します。

$$
\big(|\Omega_m\rangle\langle\Omega_m|\big)_{(k,l),(k',l')}=w_{k,l}\,w_{k',l'}^\ast\qquad(\text{全体の密度行列の成分：再掲})
$$

$$
\operatorname{tr}\big(|a\rangle\langle b|\big)=\langle b|a\rangle\qquad(\text{A-41：再掲})
$$

$$
|\Omega_m\rangle:=\frac{\Pi_m|\Omega\rangle}{\sqrt{P(m)}}\qquad(\text{A-59：再掲})
$$

$$
P(m)=\big\|\Pi_m\Omega\big\|^2\qquad(\text{(E2) の確率の式：再掲})
$$

$|\Omega_m\rangle\langle\Omega_m|$ の対角成分は、$(k',l')=(k,l)$ の成分 $w_{k,l}\,w_{k,l}^\ast=|w_{k,l}|^2$ です。トレースは対角成分の和なので、$|w_{k,l}|^2$ の和は、$|\Omega_m\rangle\langle\Omega_m|$ のトレースです（第1の等号）。(A-41) を $|a\rangle=|b\rangle=|\Omega_m\rangle$ として使います（第2の等号）。(A-41) の導出は $\mathbb C^d$ の任意の $d$ で成り立つので、$dr$ 次元の $|\Omega_m\rangle$ にも使えます。

(A-59) を入れると、$\sqrt{P(m)}$ は正の実数なので、ブラとケットから $\frac1{\sqrt{P(m)}}$ が1つずつ出ます（第3の等号）。(E2) の確率の式で、分母の $P(m)$ を $\|\Pi_m\Omega\|^2$ に置き換えます（第4の等号）。(E3) の初めで $P(m)>0$ としたので、分子と分母の同じ正の数を約分できます（第5の等号）。

$$
\sum_{k,l}|w_{k,l}|^2=\operatorname{tr}\big(|\Omega_m\rangle\langle\Omega_m|\big)=\langle\Omega_m|\Omega_m\rangle=\frac{\langle\Pi_m\Omega|\Pi_m\Omega\rangle}{P(m)}=\frac{\big\|\Pi_m\Omega\big\|^2}{\big\|\Pi_m\Omega\big\|^2}=1
$$

**数値例（$d=r=2$）**：$|\Omega_m\rangle\langle\Omega_m|$ が $4\times4$ 行列になる場合で、(A-61) の計算を具体的に書きます。$|\Omega_m\rangle$ の成分を、次の値にします。

$$
w_{0,0}=w_{0,1}=w_{1,0}=\frac1{\sqrt3},\qquad w_{1,1}=0
$$

絶対値の2乗の和は $1$ で、上の成分の規格化を満たします。

$$
|w_{0,0}|^2+|w_{0,1}|^2+|w_{1,0}|^2+|w_{1,1}|^2=\frac13+\frac13+\frac13+0=1
$$

行と列の番号を、$(k,l)=(0,0),(0,1),(1,0),(1,1)$ の順に並べます。$|\Omega_m\rangle\langle\Omega_m|$ の成分 $w_{k,l}\,w_{k',l'}^\ast$ は、$w_{1,1}$ を含めば $0$、含まなければ $\frac13$ です。縦線と横線で、系の添字の組 $(k,k')$ ごとのブロック $R^{(k,k')}$ に分けます。左上が $R^{(0,0)}$、右上が $R^{(0,1)}$、左下が $R^{(1,0)}$、右下が $R^{(1,1)}$ です。

$$
|\Omega_m\rangle\langle\Omega_m|=\frac13\left(\begin{array}{cc|cc}1&1&1&0\\1&1&1&0\\\hline1&1&1&0\\0&0&0&0\end{array}\right)
$$

各ブロックのトレース（ブロックの2つの対角成分の和）を取ります。

$$
\operatorname{tr}R^{(0,0)}=\frac13(1+1)=\frac23,\qquad\operatorname{tr}R^{(0,1)}=\frac13(1+0)=\frac13,\qquad\operatorname{tr}R^{(1,0)}=\frac13(1+0)=\frac13,\qquad\operatorname{tr}R^{(1,1)}=\frac13(1+0)=\frac13
$$

(A-61) から、ブロックのトレースを $(k,k')$ 成分に並べた $2\times2$ 行列が、環境をトレースアウトした行列です。

$$
\operatorname{Tr}_E\big(|\Omega_m\rangle\langle\Omega_m|\big)=\begin{pmatrix}\frac23&\frac13\\\frac13&\frac13\end{pmatrix}
$$

![数値例：4×4 の全体の密度行列から、2×2 の行列を作る](figures/mp19_partial_trace_example.png)

*数値例の (A-61) の計算です。左の $4\times4$ 行列を、系の添字の組 $(k,k')$ ごとの $2\times2$ のブロックに色で分け、各ブロックの対角成分（濃い色）を足して、右の $2\times2$ 行列の同じ色の成分にします。図を描くときに、行列の値、ブロックのトレース、このあとの期待値 $\frac13$ を、計算して確かめています。*

(A-60) の左の式で、成分を直接計算しても、同じ値になります。たとえば、$(0,1)$ 成分は次のとおりです。

$$
(\rho_m)_{0,1}=w_{0,0}\,w_{1,0}^\ast+w_{0,1}\,w_{1,1}^\ast=\frac13+0=\frac13
$$

(A-60) の右の式（期待値の再現）も確かめます。系の観測量を $A=\mathrm{diag}(1,-1)$ とします。テンソル積の成分の定義（Part III §2-d）から、$A\otimes I_E=\mathrm{diag}(1,1,-1,-1)$ です。全体の期待値は、$|\Omega_m\rangle$ の成分の絶対値の2乗に、対角成分を掛けて足したものです。

$$
\langle\Omega_m|(A\otimes I_E)|\Omega_m\rangle=|w_{0,0}|^2+|w_{0,1}|^2-|w_{1,0}|^2-|w_{1,1}|^2=\frac13+\frac13-\frac13-0=\frac13
$$

環境をトレースアウトした $2\times2$ 行列で計算しても、同じ値です。

$$
\operatorname{tr}\left[\begin{pmatrix}\frac23&\frac13\\\frac13&\frac13\end{pmatrix}\begin{pmatrix}1&0\\0&-1\end{pmatrix}\right]=\frac23-\frac13=\frac13
$$

系の観測量の期待値を求めるには、$4\times4$ の全体の行列の代わりに、環境をトレースアウトした $2\times2$ の行列を使えば足ります。

**補足（経路が環境に記録されない場合）**：(E3) の「期待値から $\rho_m$ を求める」では、全体の期待値を、和の項ごとに展開しました（第1の等号）。そのあと、(A-54) から交差項が消えて、$\alpha'=\alpha$ の項だけが残りました（第2の等号）。この2つの式を、1つにつないで再掲します。

$$
\langle\Omega_m|(A\otimes I_E)|\Omega_m\rangle=\frac{1}{P(m)}\sum_{\alpha,\alpha'}\langle\Phi|K_{m\alpha'}^\dagger AK_{m\alpha}|\Phi\rangle\,\langle m\alpha'|m\alpha\rangle_E=\frac{1}{P(m)}\sum_\alpha\langle\Phi|K_{m\alpha}^\dagger AK_{m\alpha}|\Phi\rangle\qquad(\text{(E3) の期待値の展開：再掲})
$$

環境の基底の内積 (A-54) を、再掲します。

$$
\langle m\alpha|m'\alpha'\rangle_E=\delta_{mm'}\delta_{\alpha\alpha'}\qquad(\text{A-54：再掲})
$$

第1の等号の右辺の和のうち、$\alpha'\neq\alpha$ の項を、(E3) で交差項と呼びました。交差項は、経路 $\alpha$ のケット $K_{m\alpha}|\Phi\rangle$ と、別の経路 $\alpha'$ のブラ $\langle\Phi|K_{m\alpha'}^\dagger$ を組み合わせた項です。(A-54) で $m'=m$ とすると $\langle m\alpha'|m\alpha\rangle_E=\delta_{\alpha\alpha'}$ なので、$\alpha'=\alpha$ の項だけが残り、交差項は消えます。

$$
\sum_{\alpha,\alpha'}\langle\Phi|K_{m\alpha'}^\dagger AK_{m\alpha}|\Phi\rangle\,\delta_{\alpha\alpha'}=\sum_\alpha\langle\Phi|K_{m\alpha}^\dagger AK_{m\alpha}|\Phi\rangle
$$

交差項が消えたのは、経路ごとの環境の基底ベクトル $|m\alpha\rangle_E$ が互いに直交し、経路が環境に記録されているからです。

経路が環境に記録されない場合を考えます。系の部分は同じ $K_{m\alpha}|\Phi\rangle$ で、環境の状態が $\alpha$ によらず、同じ規格化されたベクトル $|m\rangle_E\in\mathcal H_E$ になる場合です。結果 $m$ の項は、$\alpha$ ごとの項が1つのケットに足し合わさった、次のケットになります（規格化する前のケットです）。

$$
\Big(\sum_\alpha K_{m\alpha}|\Phi\rangle\Big)\otimes|m\rangle_E=\sum_\alpha\big(K_{m\alpha}|\Phi\rangle\big)\otimes|m\rangle_E
$$

テンソル積どうしの内積の式 (IV-2) を、再掲します。

$$
\big(\langle a|\langle b|\big)\big(|c\rangle|d\rangle\big)=\langle a|c\rangle\,\langle b|d\rangle\qquad(\text{IV-2：再掲})
$$

(E3) と同じく、このケットと、それに $A\otimes I_E$ を掛けたケットの内積を、和の項ごとに (IV-2) で展開します。$A\otimes I_E$ は、(E3) と同じく、系の部分だけに $A$ を掛けます。(P1) から、経路 $\alpha'$ の項のブラは $\langle\Phi|K_{m\alpha'}^\dagger\,\langle m|_E$ です。環境の内積は、$\alpha,\alpha'$ によらず $\langle m|m\rangle_E=1$ です。

$$
\sum_{\alpha,\alpha'}\big(\langle\Phi|K_{m\alpha'}^\dagger\,\langle m|_E\big)\big(AK_{m\alpha}|\Phi\rangle\,|m\rangle_E\big)=\sum_{\alpha,\alpha'}\langle\Phi|K_{m\alpha'}^\dagger AK_{m\alpha}|\Phi\rangle\,\langle m|m\rangle_E=\sum_{\alpha,\alpha'}\langle\Phi|K_{m\alpha'}^\dagger AK_{m\alpha}|\Phi\rangle
$$

記録される場合の $\delta_{\alpha\alpha'}$ と違い、環境の内積が $\alpha,\alpha'$ によらず $1$ なので、交差項（$\alpha'\neq\alpha$ の項）が消えずに残りえます（経路どうしが干渉しえます）。

![直交する環境の記録と、同じ記録の場合に交差項に掛かる係数](figures/mp35_record_overlap.png)

*表示 $m$ を固定し、経路を二つだけ取ります。経路 $\alpha$ に伴う規格化された環境のベクトルを $|r_\alpha\rangle$ と書くと、行 $\alpha$、列 $\alpha'$ は $\langle r_{\alpha'}|r_\alpha\rangle$ です。左は (XIII-3) の場合です。右でも、系の振幅や次に測る方向によっては干渉は見えません。*

測定演算子による測定の規則 (A-7) を、再掲します。

$$
P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle,\qquad|\Phi_m\rangle=\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}\qquad(\text{A-7：再掲})
$$

経路が記録されない場合の、結果 $m$ の項のケットを、再掲します。

$$
\Big(\sum_\alpha K_{m\alpha}|\Phi\rangle\Big)\otimes|m\rangle_E\qquad(\text{記録されない場合のケット：再掲})
$$

このケットの系の部分を書き直します。行列の積の分配法則で、$\alpha$ の和を演算子の側にまとめます。

$$
\sum_\alpha K_{m\alpha}|\Phi\rangle=\Big(\sum_\alpha K_{m\alpha}\Big)|\Phi\rangle
$$

右辺は、(A-7) の $K_m|\Phi\rangle$ と同じく、1つの演算子（ここでは $\sum_\alpha K_{m\alpha}$）を $|\Phi\rangle$ に作用させた形です。経路が記録される場合は、経路ごとの $K_{m\alpha}|\Phi\rangle$ が、互いに直交する環境の基底ベクトル $|m\alpha\rangle_E$ と組になり、別々の項として残りました。記録されない場合は、環境の部分 $|m\rangle_E$ が経路によらず同じなので、系の部分が1つのベクトルにまとまります。

<a id="A-5-3-4"></a>

#### A-5-3-4. E4・E5　効果の和と等長写像

*(E4) 確率と $E_m$*：(A-7) の確率の式の2つ目の等号 $\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle$ は、(P1) で $K_m|\Phi\rangle$ のブラを $\langle\Phi|K_m^\dagger$ と書いた式で（A-5-2 の (P3)）、$K_m$ が (A-6) を満たすことは使いません。$K_m$ を $K_{m\alpha}$ に置き換えます。

$$
\|K_{m\alpha}\Phi\|^2=\langle\Phi|K_{m\alpha}^\dagger K_{m\alpha}|\Phi\rangle
$$

主張 2 の (A-49) と、主張 4 の (A-51) を、再掲します。

$$
P(m)=\sum_\alpha\big\|K_{m\alpha}\Phi\big\|^2\qquad(\text{A-49：再掲})
$$

$$
E_m:=\sum_\alpha K_{m\alpha}^\dagger K_{m\alpha},\qquad P(m)=\langle\Phi|E_m|\Phi\rangle\qquad(\text{A-51：再掲})
$$

(A-49) の各項を置き換え、$\alpha$ の和を $\langle\Phi|$ と $|\Phi\rangle$ の間に入れると、(A-51) の $E_m$ が現れます。

$$
P(m)=\sum_\alpha\langle\Phi|K_{m\alpha}^\dagger K_{m\alpha}|\Phi\rangle=\Big\langle\Phi\Big|\sum_\alpha K_{m\alpha}^\dagger K_{m\alpha}\Big|\Phi\Big\rangle=\langle\Phi|E_m|\Phi\rangle
$$

これで、主張 4 の (A-51)（確率が $P(m)=\langle\Phi|E_m|\Phi\rangle$ と書けること）が示せました。

*(E5) 完全性の条件*：まず、主張 5 の完全性の条件 (A-52) を、$U$ がユニタリであること（$U^\dagger U=I$）から導きます。逆の向き（完全性の条件を満たす組が、ある環境と $U$ から作れること）は、そのあとで示します。(A-52) を、再掲します。

$$
\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}=I\qquad(\text{A-52：再掲})
$$

左辺の各項 $K_{m\alpha}^\dagger K_{m\alpha}$ を、$K_{m\alpha}$ の定義 (A-46) から作り、$(m,\alpha)$ で足します。そのために、まず $K_{m\alpha}$ の共役転置を求めます。(A-46) と、(P1)、補題3 を、再掲します。

$$
K_{m\alpha}:=\big(I\otimes\langle m\alpha|_E\big)\,U\,\big(I\otimes|0_E\rangle\big)\qquad(\text{A-46：再掲})
$$

$$
(ST)^\dagger=T^\dagger S^\dagger\qquad(\text{P1：再掲})
$$

$$
(A\otimes B)^\dagger=A^\dagger\otimes B^\dagger\qquad(\text{補題3：再掲})
$$

(A-46) の共役転置を、(P1) を2回使って求めます（3つの積の共役転置は、順序を逆にした共役転置の積です）。補題3 と $I^\dagger=I$ から、$\big(I\otimes\langle m\alpha|_E\big)^\dagger=I\otimes|m\alpha\rangle_E$、$\big(I\otimes|0_E\rangle\big)^\dagger=I\otimes\langle0_E|$ です。

$$
K_{m\alpha}^\dagger=\big(I\otimes\langle0_E|\big)\,U^\dagger\,\big(I\otimes|m\alpha\rangle_E\big)
$$

(A-1) を、再掲します。

$$
(A\otimes B)(A'\otimes B')=AA'\otimes BB'\qquad(\text{A-1：再掲})
$$

$K_{m\alpha}^\dagger K_{m\alpha}$ を作ります。真ん中の積は、(A-1) から $\big(I\otimes|m\alpha\rangle_E\big)\big(I\otimes\langle m\alpha|_E\big)=I\otimes|m\alpha\rangle_E\langle m\alpha|_E$ です。

$$
K_{m\alpha}^\dagger K_{m\alpha}=\big(I\otimes\langle0_E|\big)\,U^\dagger\,\big(I\otimes|m\alpha\rangle_E\langle m\alpha|_E\big)\,U\,\big(I\otimes|0_E\rangle\big)
$$

$(m,\alpha)$ で足し、行列の積の分配法則で、和を真ん中に集めます。

$$
\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}=\big(I\otimes\langle0_E|\big)\,U^\dagger\Big(\sum_{m,\alpha}I\otimes|m\alpha\rangle_E\langle m\alpha|_E\Big)U\,\big(I\otimes|0_E\rangle\big)
$$

補題2 と、環境の基底の完全性関係 (A-56) を、再掲します。

$$
A\otimes(B+B')=A\otimes B+A\otimes B',\qquad I_m\otimes I_n=I_{mn}\qquad(\text{補題2：再掲})
$$

$$
\sum_{m,\alpha}|m\alpha\rangle_E\langle m\alpha|_E=I_E\qquad(\text{A-56：再掲})
$$

真ん中の和は、補題2 と (A-56) から、全体の空間の単位行列 $I\otimes I_E$ なので、積から消えます。

$$
\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}=\big(I\otimes\langle0_E|\big)\,U^\dagger U\,\big(I\otimes|0_E\rangle\big)
$$

(A-1) を、再掲します。

$$
(A\otimes B)(A'\otimes B')=AA'\otimes BB'\qquad(\text{A-1：再掲})
$$

$U^\dagger U=I$ を入れます。(A-1) と $\langle0_E|0_E\rangle=1$ から、$\big(I\otimes\langle0_E|\big)\big(I\otimes|0_E\rangle\big)=I\otimes\langle0_E|0_E\rangle=I$ です。

$$
\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}=I
$$

これで、主張 5 の完全性の条件 (A-52) が、$U^\dagger U=I$ から示せました。

次に、逆の向きを示します。ここまでに示したのは、「環境と $U$ から (A-46) の形で作った組 $\{K_{m\alpha}\}$ は、(A-52) を満たす」ことです。逆の向きは、「(A-52) を満たす任意の組 $\{K_{m\alpha}\}$ は、ある環境とユニタリ演算子 $U$ から、(A-46) の形で作れる」ことで、主張 5 の後半です。$K_{m\alpha}$ の定義 (A-46) と、主張 1 の全体の状態の展開 (A-48) を、再掲します。

$$
K_{m\alpha}:=\big(I\otimes\langle m\alpha|_E\big)\,U\,\big(I\otimes|0_E\rangle\big)\qquad(\text{A-46：再掲})
$$

$$
|\Omega\rangle=\sum_{m,\alpha}\big(K_{m\alpha}|\Phi\rangle\big)\otimes|m\alpha\rangle_E\qquad(\text{A-48：再掲})
$$

$K_{m\alpha}\in\mathbb C^{d\times d}$ の組が、完全性の条件 (A-52) を満たすとします。環境の次元 $r$ を組 $(m,\alpha)$ の個数とし、$\mathcal H_E=\mathbb C^r$ の正規直交基底 $\{|m\alpha\rangle_E\}$ と、規格化された $|0_E\rangle$ を選びます。(A-48) の右辺の形をまねて、線形写像 $V:\mathcal H\to\mathcal H\otimes\mathcal H_E$ を、任意の $|v\rangle\in\mathcal H$ について、次のように定めます。

$$
V|v\rangle:=\sum_{m,\alpha}\big(K_{m\alpha}|v\rangle\big)\otimes|m\alpha\rangle_E\tag{A-63}
$$

$V$ が内積を保つことを示します。任意の $|v\rangle,|w\rangle\in\mathcal H$ で、$V|v\rangle$ と $V|w\rangle$ の内積を、(E2) と同じく、和の項ごとに内積の積で展開します。

$$
\langle Vv|Vw\rangle=\sum_{m,\alpha}\sum_{m',\alpha'}\big\langle K_{m\alpha}v\big|K_{m'\alpha'}w\big\rangle\,\langle m\alpha|m'\alpha'\rangle_E
$$

(P1) を、再掲します。

$$
(ST)^\dagger=T^\dagger S^\dagger\qquad(\text{P1：再掲})
$$

$\langle m\alpha|m'\alpha'\rangle_E=\delta_{mm'}\delta_{\alpha\alpha'}$ なので、$(m',\alpha')=(m,\alpha)$ の項だけが残ります。(P1) から $\big\langle K_{m\alpha}v\big|K_{m\alpha}w\big\rangle=\langle v|K_{m\alpha}^\dagger K_{m\alpha}|w\rangle$ で、和を $\langle v|$ と $|w\rangle$ の間に入れ、完全性の条件 (A-52) を使います。

$$
\langle Vv|Vw\rangle=\sum_{m,\alpha}\big\langle K_{m\alpha}v\big|K_{m\alpha}w\big\rangle=\Big\langle v\Big|\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}\Big|w\Big\rangle=\langle v|w\rangle\tag{A-64}
$$

次に、$V$ を、全体の空間 $\mathcal H\otimes\mathcal H_E$（次元 $dr$）のユニタリ演算子 $U$ に広げます。目標は、すべての $|v\rangle\in\mathcal H$ で次の式が成り立つ $U$ です。

$$
U\big(|v\rangle\otimes|0_E\rangle\big)=V|v\rangle\tag{A-65}
$$

広げ方は、次の3段です。

第1に、$\mathcal H\otimes\mathcal H_E$ の $d$ 個の正規直交なベクトル $|k\rangle\otimes|0_E\rangle$（$k=0,\dots,d-1$）が、$|v\rangle\otimes|0_E\rangle\mapsto V|v\rangle$ で、正規直交な $d$ 個のベクトル $V|k\rangle$ に移ることを示します。

第2に、$|k\rangle\otimes|0_E\rangle$ の組と $V|k\rangle$ の組を、それぞれ、ベクトルを $dr-d$ 個ずつ加えて、$\mathcal H\otimes\mathcal H_E$ の正規直交基底に広げます。

第3に、広げた2つの正規直交基底のベクトルを1つずつ対応させて、$|k\rangle\otimes|0_E\rangle$ を $V|k\rangle$ に移す行列 $U$ を定めます。$U$ がユニタリであることは、そのあとで確かめます。

第2で正規直交基底に広げるために、線形代数の概念と性質を使います。使う概念は、部分集合、部分空間、ベクトルが張る空間、正規直交基底、次元、グラム・シュミットの直交化、像、直交補空間です。このうち「部分空間」「正規直交基底」は、これまでも説明の中で使いましたが、定義は書いていませんでした（正規直交基底による展開の係数だけは、(A-55) の導出で $\mathbb C^n$ 全体の基底について示しました）。使う性質は、次の2つです。

性質 (a)：正規直交なベクトルの組（1本以上）は、グラム・シュミットの直交化で、ベクトルを加えて、全体の空間（下で $\mathbb C^n$ とします）の正規直交基底に広げられます。加えるベクトルの本数は、全体の次元から組の本数を引いた数です。

性質 (b)：部分空間の正規直交基底を (a) で広げたとき、加えたベクトルは、その部分空間の直交補空間の正規直交基底です。

第1〜第3に入る前に、これらの概念の定義と、性質 (a)・(b) の導出を書きます。全体の空間を $\mathbb C^n$ とし、2つのベクトルの内積を $\langle u|v\rangle$ と書きます。第1〜第3では、$n=dr$ として使います。

<!-- 出典（部分集合）：Wikipedia「部分集合」の「定義」節（「集合 A の要素はすべて集合 B の要素でもあるとき」、∀x(x∈A→x∈B)、A⊆B）。 -->
<a id="A-5-3-5"></a>

#### A-5-3-5. 部分空間、基底、次元

**部分集合と部分空間**：$S$ を、$\mathbb C^n$ のベクトルを集めた集合とします。記号 $|v\rangle\in S$ は、「$|v\rangle$ が集合 $S$ の要素である（$|v\rangle$ が $S$ に属する）」ことを表します。記号 $\forall$ は「すべての」を、$\Longrightarrow$ は「ならば」を表します。$S$ の要素が、すべて $\mathbb C^n$ の要素でもあるとき、つまり次の式が成り立つとき、$S$ を $\mathbb C^n$ の**部分集合**と呼び、$S\subseteq\mathbb C^n$ と書きます。

$$
\forall|v\rangle\ \big(|v\rangle\in S\ \Longrightarrow\ |v\rangle\in\mathbb C^n\big)
$$

$\mathbb C^n$ の部分集合 $S$ が、次の2つの条件を満たすとき、$S$ を**部分空間**と呼びます。

条件 (1)：零ベクトルが $S$ に属します（$0\in S$）。

条件 (2)：$S$ から任意に選んだ2つのベクトル $|u\rangle,|v\rangle$ と、任意の2つの数 $a,b$ について、線形結合 $a|u\rangle+b|v\rangle$ が、また $S$ に属します。足し算とスカラー倍で閉じている、とも言います。式で書くと、次のとおりです。

$$
|u\rangle,|v\rangle\in S,\quad a,b\in\mathbb C\quad\Longrightarrow\quad a|u\rangle+b|v\rangle\in S
$$

選ぶ2つのベクトルは、$S$ のどの2つでもかまいません（同じベクトルを2回選んでもかまいません）。2つの線形結合で成り立てば、くり返し使うことで、3つ以上のベクトルの線形結合も $S$ に属します。

たとえば、$\mathbb C^3$ で、第3成分が $0$ のベクトルの全体は、部分空間です。零ベクトル $(0,0,0)^T$ は第3成分が $0$ なので、この集合に属し、条件 (1) を満たします。この集合から任意に選んだ2つのベクトル $(a,b,0)^T$、$(a',b',0)^T$ と、任意の数 $\alpha,\beta$ について、線形結合を計算します。

$$
\alpha\,(a,b,0)^T+\beta\,(a',b',0)^T=\big(\alpha a+\beta a',\ \alpha b+\beta b',\ 0\big)^T
$$

線形結合の第3成分も $0$ なので、線形結合もこの集合に属し、条件 (2) を満たします。一方、第3成分が $1$ のベクトルの全体は、零ベクトルが属さないので、部分空間ではありません。

この違いは、第3成分を取り出す線形写像 $T(x_1,x_2,x_3)=x_3$ でも説明できます。$Tu=Tv=0$ なら $T(au+bv)=aTu+bTv=0$ です。線形写像で零に移るベクトル全体を**核**と呼びます。ここで第3成分が $0$ の平面は $T$ の核です。

**関連資料**　[線形写像の核と像（Part II §5）](../01_基礎・ベクトル解析/functions_linear_maps_derivatives_integrals.md#p2-5)

**ベクトルが張る空間**：ベクトル $|u_1\rangle,\dots,|u_p\rangle\in\mathbb C^n$ に、それぞれ複素数 $c_1,\dots,c_p$ を掛けて足したベクトルを、これらのベクトルの**線形結合**と呼びます。

$$
\sum_{i=1}^pc_i|u_i\rangle=c_1|u_1\rangle+\cdots+c_p|u_p\rangle\qquad(c_1,\dots,c_p\in\mathbb C)
$$

$|u_1\rangle,\dots,|u_p\rangle$ の線形結合で表せるベクトルの集合を、これらのベクトルが**張る空間**と呼び、$\operatorname{span}\{|u_1\rangle,\dots,|u_p\rangle\}$ と書きます（span は、英語で「張る」を意味する語です）。条件を満たすものを集めた集合は、縦線で区切って $\{\,x\mid y\,\}$ の形で書きます。$x$ は集めるもの、$y$ は $x$ に付ける条件で、条件 $y$ を満たす $x$ を、すべて集めた集合を表します。次の式では、$x$ にあたるのが線形結合 $\sum_ic_i|u_i\rangle$、$y$ にあたるのが係数の条件 $c_1,\dots,c_p\in\mathbb C$ です。

$$
\operatorname{span}\{|u_1\rangle,\dots,|u_p\rangle\}:=\Big\{\sum_{i=1}^pc_i|u_i\rangle\ \Big|\ c_1,\dots,c_p\in\mathbb C\Big\}
$$

たとえば、$\mathbb C^3$ で、$|u_1\rangle=(1,0,0)^T$、$|u_2\rangle=(0,1,0)^T$ の線形結合は、次のベクトルです。

$$
c_1(1,0,0)^T+c_2(0,1,0)^T=(c_1,c_2,0)^T
$$

$c_1,c_2$ を、すべての複素数にわたって動かすと、第3成分が $0$ のすべてのベクトルができます。したがって、この2つが張る空間は、上の部分空間の例（第3成分が $0$ のベクトルの全体）と同じ集合です。

$$
\operatorname{span}\big\{(1,0,0)^T,(0,1,0)^T\big\}=\big\{(c_1,c_2,0)^T\ \big|\ c_1,c_2\in\mathbb C\big\}
$$

張る空間は、部分空間です。係数をすべて $0$ にすると零ベクトルになるので、条件 (1) を満たします。2つの線形結合の線形結合は、係数をまとめると、また線形結合なので、条件 (2) を満たします。

$$
a\sum_{i=1}^pc_i|u_i\rangle+b\sum_{i=1}^pc_i'|u_i\rangle=\sum_{i=1}^p\big(ac_i+bc_i'\big)|u_i\rangle
$$

量子計算で使ってきたベクトルで、例を挙げます。$\mathbb C^2$ の $\operatorname{span}\{|0\rangle\}$ は、$c|0\rangle$（$c\in\mathbb C$）の全体で、部分空間です。Part II で、射影演算子 $|x^\ast\rangle\langle x^\ast|$ を「正解 $x^\ast$ の方向への射影」と呼んだときの「方向」は、$\operatorname{span}\{|x^\ast\rangle\}$ のことです。$\mathbb C^4$ の $\operatorname{span}\{|00\rangle,|11\rangle\}$ も、部分空間です。

張る空間の例は、どれも部分空間でした。一方、$\mathbb C^n$ の部分集合であっても、部分空間でないものがあります。部分空間の定義のあとで挙げた、$\mathbb C^3$ の第3成分が $1$ のベクトルの全体は、その例です。第3成分が $1$ のベクトルの全体を式で書くと、次の集合です。

$$
\big\{(a,b,1)^T\ \big|\ a,b\in\mathbb C\big\}
$$

$\{\,x\mid y\,\}$ の $x$ にあたるのが $(a,b,1)^T$、$y$ にあたるのが $a,b\in\mathbb C$ です。零ベクトル $(0,0,0)^T$ は、第3成分が $0$ なので、第3成分が $1$ のベクトルの全体に属しません。したがって、第3成分が $1$ のベクトルの全体は、条件 (1) を満たさず、部分空間ではありません。

ほかに、$\mathbb C^2$（1量子ビットのベクトルの空間）の部分集合で、部分空間でない例を2つ挙げます。$\mathbb C^2$ の計算基底は $|0\rangle=(1,0)^T$、$|1\rangle=(0,1)^T$ です。零ベクトルは、基底の $|0\rangle$ と区別するため、この2つの例では成分で $(0,0)^T$ と書きます。記号 $\mathcal B$、$\mathcal Q$ は、この2つの例の中だけで使います。

1つめは、要素を並べて書いた集合 $\{|0\rangle,|1\rangle\}$ です。これは、$|0\rangle$ と $|1\rangle$ の2つだけを要素とする集合です。これを $\mathcal B$ と書きます。

$$
\mathcal B:=\{|0\rangle,|1\rangle\}
$$

$\mathcal B$ の要素は $(1,0)^T$ と $(0,1)^T$ の2つだけなので、零ベクトル $(0,0)^T$ は $\mathcal B$ に属しません。したがって、$\mathcal B$ は条件 (1) を満たさず、部分空間ではありません。

2つめは、1量子ビットの状態ベクトル（ノルムが $1$ のベクトル）の全体です。ノルムは、記号の表で $\|\psi\|^2:=\langle\psi|\psi\rangle$ と定め、内積は成分で $\langle\phi|\psi\rangle=\sum_k\phi_k^\ast\psi_k$ と定めました。$|v\rangle=(v_0,v_1)^T$ では、ノルムの2乗は、成分の絶対値の2乗の和です。

$$
\|v\|^2=\langle v|v\rangle=v_0^\ast v_0+v_1^\ast v_1=|v_0|^2+|v_1|^2
$$

ノルム $\|v\|$ は、$0$ 以上の数 $\|v\|^2$ の、$0$ 以上の平方根です。したがって、ノルムが $1$ であることと、ノルムの2乗が $1$ であることは同じです。そこで、これまでの確率や規格化の計算と同じく、ノルムの2乗で書きます。状態ベクトルの全体を $\mathcal Q$ と書きます。

$$
\mathcal Q:=\big\{|v\rangle\ \big|\ |v\rangle\in\mathbb C^2\land\|v\|^2=1\big\}
$$

要素は $|v\rangle$、条件は $|v\rangle\in\mathbb C^2\land\|v\|^2=1$ です。$\mathcal Q$ の要素は、すべて $\mathbb C^2$ の要素なので、$\mathcal Q$ は $\mathbb C^2$ の部分集合です。

$\mathcal Q$ は、条件 (1) を満たしません。零ベクトル $(0,0)^T$ のノルムの2乗は $|0|^2+|0|^2=0$ で、$1$ ではないので、零ベクトルは $\mathcal Q$ に属しません。

$\mathcal Q$ は、条件 (2) も満たしません。条件 (2) の $S$ を $\mathcal Q$ にすると、次の式です。

$$
|u\rangle,|v\rangle\in\mathcal Q,\quad a,b\in\mathbb C\quad\Longrightarrow\quad a|u\rangle+b|v\rangle\in\mathcal Q
$$

右辺の「$a|u\rangle+b|v\rangle\in\mathcal Q$」は、$\mathcal Q$ の決め方から、「線形結合のノルムの2乗が $1$ である」ことです。条件 (2) の式にノルムは出てきませんが、$\mathcal Q$ に属するかどうかを確かめるために、線形結合のノルムの2乗を計算します。$|0\rangle=(1,0)^T$ と $|1\rangle=(0,1)^T$ のノルムの2乗は、どちらも $1$ なので、$|0\rangle,|1\rangle\in\mathcal Q$ です。$|u\rangle=|0\rangle$、$|v\rangle=|1\rangle$、$a=b=1$ とすると、線形結合とそのノルムの2乗は、次のとおりです。

$$
|0\rangle+|1\rangle=(1,1)^T,\qquad\big\||0\rangle+|1\rangle\big\|^2=|1|^2+|1|^2=2
$$

ノルムの2乗が $1$ ではないので、$|0\rangle+|1\rangle$ は $\mathcal Q$ に属しません。$\mathcal Q$ に属する2つのベクトルの線形結合が $\mathcal Q$ に属さない例があるので、$\mathcal Q$ は条件 (2) を満たしません。

$\mathcal Q$ に属するベクトルの線形結合が $\mathcal Q$ から外れるのは、ベクトルに数を掛けたり、ベクトルどうしを足したりすると、ノルムが変わることがあるからです。たとえば、$|0\rangle$ を2倍した $2|0\rangle=(2,0)^T$ のノルムの2乗は、$|2|^2+|0|^2=4$ です。部分空間は、数を掛けても足しても、その外に出ない集合です。$\mathcal Q$ は「ノルムの2乗が $1$」という条件で決まる集合なので、数を掛けたり足したりすると、外に出ることがあります。

次の図は、成分が実数のベクトルだけを、平面に描いたものです。成分が実数のとき、ノルムの2乗は、第1成分の2乗と第2成分の2乗の和なので、原点からの距離の2乗です。したがって、$\mathcal Q$ に属するベクトルは、原点からの距離が $1$ の点、つまり半径 $1$ の円周の上の点です。$|0\rangle$ と $|1\rangle$ は円周の上にありますが、$|0\rangle+|1\rangle$ と $2|0\rangle$ は円周の外にあります。

![状態ベクトルの全体 Q（成分が実数の部分は半径 1 の円周）と、線形結合が Q から外れること](figures/mp20_state_vectors_not_subspace.png)

*成分が実数のベクトルだけを描いた図です。緑の円周が、$\mathcal Q$ のうち成分が実数の部分で、青の $|0\rangle$、$|1\rangle$ は円周の上にあります。赤の $|0\rangle+|1\rangle$、$2|0\rangle$ は線形結合で、円周の外にあります。緑の点線の矢印は、ノルムで割って円周の上に戻す操作（規格化）です。図を描くときに、各ベクトルのノルムの2乗を計算して確かめています。*

線形結合は $\mathbb C^2$ の中で作れますが、状態ベクトルとして使えるのは、そのうち $\mathcal Q$ に属するベクトルだけです。そこで、線形結合を状態ベクトルとして使うときは、零ベクトルでない線形結合を、そのノルムで割って、ノルムの2乗を $1$ に戻します。(A-5) で $M_x|\Phi\rangle$ を $\sqrt{P(x)}=\|M_x\Phi\|$ で割った規格化も、この操作です。$|0\rangle+|1\rangle$ のノルムの2乗は $2$ なので、ノルムは $\sqrt2$ です。$\sqrt2$ で割ると、ノルムの2乗が $1$ になり、$\mathcal Q$ に属します。

$$
\frac1{\sqrt2}\big(|0\rangle+|1\rangle\big)=\Big(\frac1{\sqrt2},\frac1{\sqrt2}\Big)^T,\qquad\Big|\frac1{\sqrt2}\Big|^2+\Big|\frac1{\sqrt2}\Big|^2=1
$$

$2|0\rangle$ も、ノルム $2$ で割ると $|0\rangle$ に戻ります。Part I の均等な重ね合わせ $\frac1{\sqrt N}\sum_i|x_i\rangle$ の係数 $\frac1{\sqrt N}$ も、同じ規格化の係数です。

ベクトルの組 $|u_1\rangle,\dots,|u_p\rangle$ が張る空間が、部分空間 $S$ に等しいとは、$S$ のすべてのベクトルが組の線形結合で書け、組の線形結合がすべて $S$ に属することです。

$$
\operatorname{span}\{|u_1\rangle,\dots,|u_p\rangle\}=S
$$

**正規直交基底と、展開の係数**：部分空間 $S$ の中の、正規直交なベクトルの組 $|u_1\rangle,\dots,|u_p\rangle$（$\langle u_i|u_j\rangle=\delta_{ij}$）が張る空間が $S$ に等しいとき、この組を $S$ の**正規直交基底**と呼びます。

$\mathbb C^n$ 自身も、$\mathbb C^n$ の部分空間です。$\mathbb C^n$ の要素は、すべて $\mathbb C^n$ の要素なので、$\mathbb C^n$ は $\mathbb C^n$ の部分集合です。零ベクトルは $\mathbb C^n$ に属するので、条件 (1) を満たします。$\mathbb C^n$ は、成分が $n$ 個の複素数の列ベクトルの全体です。$\mathbb C^n$ のベクトルに数を掛けたものや、$\mathbb C^n$ のベクトルどうしの和は、成分ごとに計算するので、やはり成分が $n$ 個の複素数の列ベクトルで、$\mathbb C^n$ に属します。したがって、$\mathbb C^n$ のベクトルの線形結合も $\mathbb C^n$ のベクトルで、条件 (2) を満たします。

$S=\mathbb C^n$ のときの正規直交基底が、(A-55) の導出で使った $\{|e_i\rangle\}$（$i=1,\dots,n$）です。$|e_i\rangle$ は、計算基底のベクトルとは限らず、ノルムが $1$ で互いに直交するベクトルです。

(A-55) の導出では、$|v\rangle=\sum_jc_j|e_j\rangle$ に左から $\langle e_i|$ を掛けて、展開の係数を内積で求めました。その式を、もう一度示します。

$$
\langle e_i|v\rangle=\sum_jc_j\langle e_i|e_j\rangle=c_i
$$

この式で使ったのは、$|v\rangle$ が $|e_j\rangle$ の線形結合で書けることと、正規直交性 $\langle e_i|e_j\rangle=\delta_{ij}$ の2つだけです。

$S$ の正規直交基底 $\{|u_i\rangle\}$ でも、この2つは成り立ちます。$S$ のベクトル $|v\rangle$ は、組が張る空間が $S$ に等しいので $|v\rangle=\sum_jc_j|u_j\rangle$ と書け、正規直交性は組の仮定です。そこで、$\mathbb C^n$ を $S$ に、$|e_i\rangle$（$i=1,\dots,n$）を $|u_i\rangle$（$i=1,\dots,p$）に置き換えて、同じ計算をします。$i$ を $1,\dots,p$ のどれか1つに決め、$\langle u_i|$ を $|v\rangle=\sum_jc_j|u_j\rangle$ の両辺に左から掛けて、内積の線形性で和の各項に分けます。

$$
\langle u_i|v\rangle=\sum_{j=1}^pc_j\langle u_i|u_j\rangle
$$

正規直交性 $\langle u_i|u_j\rangle=\delta_{ij}$ から、和は $j=i$ の項だけが残り、係数は内積で決まります。

$$
\langle u_i|v\rangle=c_i
$$

この式は、$i=1,\dots,p$ のどれでも成り立ちます。係数 $c_i$ を $\langle u_i|v\rangle$ に置き換えると、$S$ のベクトルの展開は、次のとおりです。

$$
c_i=\langle u_i|v\rangle,\qquad|v\rangle=\sum_{i=1}^p\langle u_i|v\rangle\,|u_i\rangle
$$

ノルムの2乗も、展開 $|v\rangle=\sum_ic_i|u_i\rangle$ で計算します。ブラは、係数を複素共役にした $\langle v|=\sum_ic_i^\ast\langle u_i|$ で、ケットの側の和の添字を $l$ とします。

$$
\langle v|v\rangle=\sum_{i=1}^p\sum_{l=1}^pc_i^\ast c_l\langle u_i|u_l\rangle
$$

正規直交性 $\langle u_i|u_l\rangle=\delta_{il}$ から、$l$ の和は $l=i$ の項だけが残ります。

$$
\langle v|v\rangle=\sum_{i=1}^p|c_i|^2
$$

右辺の $c_i$ に $c_i=\langle u_i|v\rangle$ を代入します。

$$
\langle v|v\rangle=\sum_{i=1}^p\big|\langle u_i|v\rangle\big|^2
$$

まとめると、$S$ のベクトルを正規直交基底で展開したとき、係数は内積 $\langle u_i|v\rangle$ で決まり、ノルムの2乗は係数の絶対値の2乗の和になります。次の「次元」と、あとの「直交補空間の正規直交基底と次元」では、同じ計算を、別の基底で行います。

**次元**：部分空間 $S$ の正規直交基底の本数を、$S$ の**次元**と呼びます。本数は、正規直交基底の選び方によりません。これを示します。$\{|u_i\rangle\}_{i=1}^p$ と $\{|w_j\rangle\}_{j=1}^q$ を、$S$ の2つの正規直交基底とします。$p$ と $q$ が等しいかどうかは、まだ分かりません。

まず、$|u_i\rangle$ と $|w_1\rangle,\dots,|w_q\rangle$ の関係を、正規直交基底の定義から確かめます。$\{|u_i\rangle\}$ は $S$ の正規直交基底なので、$|u_i\rangle$ は $S$ のベクトルです。$\{|w_j\rangle\}$ は $S$ の正規直交基底なので、$|w_1\rangle,\dots,|w_q\rangle$ が張る空間は $S$ に等しいです。張る空間は、$|w_1\rangle,\dots,|w_q\rangle$ の線形結合の全体です。この3つを並べると、次の式です。

$$
|u_i\rangle\in S=\operatorname{span}\{|w_1\rangle,\dots,|w_q\rangle\}=\Big\{\sum_{j=1}^qc_j|w_j\rangle\ \Big|\ c_1,\dots,c_q\in\mathbb C\Big\}
$$

右端の集合の要素は、どれも $|w_1\rangle,\dots,|w_q\rangle$ の線形結合なので、$|u_i\rangle$ も線形結合で書けます。$|u_i\rangle$ になるときの係数 $c_1,\dots,c_q$ の値を、$c_{i1},\dots,c_{iq}$ と書きます。添字の $i$ は展開する $|u_i\rangle$ を、$j$ は掛かる相手の $|w_j\rangle$ を表します。係数の値は、まだ分かりません。このあと、$\{|w_j\rangle\}$ の正規直交性を使って求めます。

$$
|u_i\rangle=\sum_{j=1}^qc_{ij}|w_j\rangle
$$

係数を1つずつ取り出します。$k$ を $1,\dots,q$ のどれか1つに決め、基底ベクトル $|w_k\rangle$ のブラ $\langle w_k|$ を、展開の式の両辺に左から掛けます。右辺は、内積の線形性で、和の各項に分けます。

$$
\langle w_k|u_i\rangle=\sum_{j=1}^qc_{ij}\langle w_k|w_j\rangle
$$

$\{|w_j\rangle\}$ の正規直交性 $\langle w_k|w_j\rangle=\delta_{kj}$ から、和は $j=k$ の項だけが残ります。

$$
\langle w_k|u_i\rangle=c_{ik}
$$

この式は、$k=1,\dots,q$ のどれでも成り立ちます。展開の係数 $c_{ij}$ と同じ添字で使うので、$k$ を $j$ に付け替えて、左右を入れ替えて書きます。

$$
c_{ij}=\langle w_j|u_i\rangle\qquad(j=1,\dots,q)
$$

次に、$|u_i\rangle$ のノルムの2乗を、展開 $|u_i\rangle=\sum_jc_{ij}|w_j\rangle$ で計算します。ブラは、係数を複素共役にした $\langle u_i|=\sum_jc_{ij}^\ast\langle w_j|$ です。ブラの和とケットの和は別々の添字で書き、ケットの側を $l$ とします。

$$
\langle u_i|u_i\rangle=\sum_{j=1}^q\sum_{l=1}^qc_{ij}^\ast c_{il}\langle w_j|w_l\rangle
$$

正規直交性 $\langle w_j|w_l\rangle=\delta_{jl}$ から、$l$ の和は $l=j$ の項だけが残ります。

$$
\langle u_i|u_i\rangle=\sum_{j=1}^q|c_{ij}|^2
$$

左辺は、$\{|u_i\rangle\}$ の正規直交性から $1$ なので、係数の絶対値の2乗を $j$ について足すと $1$ です。

$$
\sum_{j=1}^q|c_{ij}|^2=1
$$

係数は $c_{ij}=\langle w_j|u_i\rangle$ なので、代入すると、内積の絶対値の2乗を $j$ について足した和が $1$ です。

$$
\sum_{j=1}^q\big|\langle w_j|u_i\rangle\big|^2=1\qquad(i=1,\dots,p)
$$

次に、2つの基底の役割を入れ替えます。$|w_j\rangle$ は $S$ のベクトルで、$|u_1\rangle,\dots,|u_p\rangle$ が張る空間は $S$ に等しいので、同じように次の式です。

$$
|w_j\rangle\in S=\operatorname{span}\{|u_1\rangle,\dots,|u_p\rangle\}=\Big\{\sum_{i=1}^pc_i|u_i\rangle\ \Big|\ c_1,\dots,c_p\in\mathbb C\Big\}
$$

したがって、$|w_j\rangle$ は $|u_1\rangle,\dots,|u_p\rangle$ の線形結合で書けます。$|w_j\rangle$ になるときの係数の値を、$d_{j1},\dots,d_{jp}$ と書きます（添字の $j$ は展開する $|w_j\rangle$ を、$i$ は掛かる相手の $|u_i\rangle$ を表します）。

$$
|w_j\rangle=\sum_{i=1}^pd_{ji}|u_i\rangle
$$

係数も、同じ手順で取り出します。$k$ を $1,\dots,p$ のどれか1つに決め、$\langle u_k|$ を両辺に左から掛けて、内積の線形性で和の各項に分けます。

$$
\langle u_k|w_j\rangle=\sum_{i=1}^pd_{ji}\langle u_k|u_i\rangle
$$

$\{|u_i\rangle\}$ の正規直交性 $\langle u_k|u_i\rangle=\delta_{ki}$ から、和は $i=k$ の項だけが残ります。

$$
\langle u_k|w_j\rangle=d_{jk}
$$

この式は、$k=1,\dots,p$ のどれでも成り立ちます。$k$ を $i$ に付け替えて、左右を入れ替えて書きます。

$$
d_{ji}=\langle u_i|w_j\rangle\qquad(i=1,\dots,p)
$$

ノルムの2乗も、同じ手順で計算します。ブラは $\langle w_j|=\sum_id_{ji}^\ast\langle u_i|$ で、ケットの側の和の添字を $l$ とします。

$$
\langle w_j|w_j\rangle=\sum_{i=1}^p\sum_{l=1}^pd_{ji}^\ast d_{jl}\langle u_i|u_l\rangle
$$

正規直交性 $\langle u_i|u_l\rangle=\delta_{il}$ から、$l$ の和は $l=i$ の項だけが残ります。

$$
\langle w_j|w_j\rangle=\sum_{i=1}^p|d_{ji}|^2
$$

左辺は、$\{|w_j\rangle\}$ の正規直交性から $1$ なので、係数の絶対値の2乗を $i$ について足すと $1$ です。

$$
\sum_{i=1}^p|d_{ji}|^2=1
$$

係数は $d_{ji}=\langle u_i|w_j\rangle$ なので、代入すると、内積の絶対値の2乗を $i$ について足した和が $1$ です。

$$
\sum_{i=1}^p\big|\langle u_i|w_j\rangle\big|^2=1\qquad(j=1,\dots,q)
$$

この2つの式から、$p=q$ を示します。まず、$\sum_j|\langle w_j|u_i\rangle|^2=1$ の両辺を $i=1,\dots,p$ で足します。右辺は、$1$ を $p$ 個足した $p$ です。

$$
\sum_{i=1}^p\Big(\sum_{j=1}^q\big|\langle w_j|u_i\rangle\big|^2\Big)=\sum_{i=1}^p1=p
$$

したがって、かっこを外した二重和は $p$ です。

$$
\sum_{i=1}^p\sum_{j=1}^q\big|\langle w_j|u_i\rangle\big|^2=p
$$

ここで、$\langle w_j|u_i\rangle$ と $\langle u_i|w_j\rangle$ は互いの複素共役で、絶対値の2乗が等しいので、書き換えます。さらに、和の順序を入れ替えて、$j$ の和を外側にします。

$$
\sum_{j=1}^q\Big(\sum_{i=1}^p\big|\langle u_i|w_j\rangle\big|^2\Big)=p
$$

かっこの中は、$\sum_i|\langle u_i|w_j\rangle|^2=1$ から $1$ なので、代入します。

$$
\sum_{j=1}^q1=p
$$

左辺は、$1$ を $q$ 個足した $q$ です。

$$
q=p
$$

したがって、正規直交基底の本数は、選び方によりません。

ここまでは、部分空間 $S$ を一般のまま扱ってきました。ここからは、$S$ として $\mathbb C^n$ 自身をとり、その次元を求めます。「正規直交基底と、展開の係数」で確かめたとおり、$\mathbb C^n$ 自身も部分空間なので、次元の定義と、本数が選び方によらないことが、$S=\mathbb C^n$ にも当てはまります。求めた次元は、「正規直交基底に広げる」で、広げた組の本数を決めるのに使います。

計算基底 $|0\rangle,\dots,|n-1\rangle$ を、第 $j+1$ 成分だけが $1$ で、ほかの成分が $0$ のベクトル $|j\rangle$ とします。量子ビットが $L$ 個で $n=2^L$ のとき、これは「記法と約束」の計算基底 $|j\rangle$（$j$ を2進数で書いたビット列の基底）と同じものです。たとえば $n=4$ では、$|2\rangle=|10\rangle$ です。計算基底が $\mathbb C^n$ の正規直交基底であれば、その本数 $n$ が $\mathbb C^n$ の次元です。そこで、計算基底が $\mathbb C^n$ の正規直交基底であることを、正規直交性と、計算基底が張る空間が $\mathbb C^n$ に等しいことに分けて確かめます。

正規直交性：$j,k\in\{0,\dots,n-1\}$ について、$|j\rangle$ と $|k\rangle$ の内積は、$|j\rangle$ の成分の複素共役と $|k\rangle$ の成分の積の和です。成分は $0$ か $1$ なので、複素共役をとっても変わりません。$j\neq k$ なら、どの成分でも、少なくとも一方が $0$ なので、内積は $0$ です。$j=k$ なら、第 $j+1$ 成分の $1\cdot1$ だけが残り、内積は $1$ です。

$$
\langle j|k\rangle=\delta_{jk}
$$

張る空間が $\mathbb C^n$ に等しいこと：$\mathbb C^n$ の任意のベクトル $|v\rangle=(v_0,\dots,v_{n-1})^T$ は、成分ごとに分けると、計算基底の線形結合です。

$$
|v\rangle=\sum_{j=0}^{n-1}v_j|j\rangle
$$

逆に、計算基底の線形結合は、$\mathbb C^n$ のベクトルです。したがって、計算基底が張る空間は $\mathbb C^n$ に等しく、計算基底は $\mathbb C^n$ の正規直交基底で、本数は $n$ です。正規直交基底の本数は選び方によらないので、$\mathbb C^n$ の次元は $n$ です。

<a id="A-5-3-6"></a>

#### A-5-3-6. 直交化と基底の延長

**グラム・シュミットの直交化**：性質 (a) は、正規直交な組にベクトルを加えて、正規直交基底に広げる主張です。その道具として、まず、ベクトルを1つ加える操作を調べます。正規直交な組と1つのベクトル $|x\rangle$ から、組のすべてのベクトルと直交するベクトルを作り、それが零ベクトルでないときは規格化して組に加え、零ベクトルのときは何も加えない操作を、グラム・シュミットの直交化の1回の操作と呼びます。この操作をくり返すこと全体を、グラム・シュミットの直交化と呼びます。1回の操作について示すのは、操作のあとの組が正規直交であることと、$|x\rangle$ が操作のあとの組の線形結合になることの2つです。2つ目は、次の「正規直交基底に広げる」の項目で、組が張る空間を $\mathbb C^n$ にするのに使います。

$\mathbb C^n$ の正規直交な組 $|u_1\rangle,\dots,|u_p\rangle$（$p\ge1$。この節で広げる組は1本以上なので、その場合だけを扱います）と、任意のベクトル $|x\rangle\in\mathbb C^n$ から始めます。この組を、初めの組と呼びます。$|x\rangle$ が組の線形結合 $|x\rangle=\sum_ic_i|u_i\rangle$ なら、$j$ を $1,\dots,p$ のどれか1つに決めて $\langle u_j|$ を両辺に左から掛けると、内積の線形性で和の各項に分かれ、正規直交性から $i=j$ の項だけが残り、係数は内積 $c_j=\langle u_j|x\rangle$ です。一般の $|x\rangle$ について、この内積を係数にした線形結合を $|x\rangle$ から引いたベクトルを、$|y\rangle$ とします。

$$
|y\rangle:=|x\rangle-\sum_{i=1}^p\langle u_i|x\rangle\,|u_i\rangle
$$

$|y\rangle$ が組のすべてのベクトルと直交することを示します。$j$ を $1,\dots,p$ のどれか1つに決め、$\langle u_j|$ を $|y\rangle$ の定義の両辺に左から掛け、内積の線形性で、和の各項に分けます。

$$
\langle u_j|y\rangle=\langle u_j|x\rangle-\sum_{i=1}^p\langle u_i|x\rangle\,\langle u_j|u_i\rangle\tag{A-65a}
$$

正規直交性 $\langle u_j|u_i\rangle=\delta_{ji}$ から、和は $i=j$ の項だけが残ります。

$$
\langle u_j|y\rangle=\langle u_j|x\rangle-\langle u_j|x\rangle=0\qquad(j=1,\dots,p)
$$

組に何を加えるかは、$|y\rangle\neq0$ のときと $|y\rangle=0$ のときの、2つの場合に分けて決めます。

$|y\rangle\neq0$ のときは、$|y\rangle$ を規格化したベクトルを、組に加えます。規格化では $\sqrt{\langle y|y\rangle}$ で割るので、先に $\langle y|y\rangle$ が正であることを確かめます。内積は、記号の表で、成分を使って次のように定めました。

$$
\langle\phi|\psi\rangle=\sum_k\phi_k^\ast\psi_k\qquad(\text{記号の表の内積：再掲})
$$

$|y\rangle$ の成分を $y_0,\dots,y_{n-1}$ と書き、$|\phi\rangle=|\psi\rangle=|y\rangle$ とすると、ノルムの2乗は成分の絶対値の2乗の和です。

$$
\langle y|y\rangle=\sum_{k=0}^{n-1}y_k^\ast y_k=\sum_{k=0}^{n-1}|y_k|^2
$$

各項 $|y_k|^2$ は $0$ 以上です。$|y\rangle\neq0$ なので、$y_k\neq0$ となる $k$ が少なくとも1つあり、その項 $|y_k|^2$ は正です。したがって、和 $\langle y|y\rangle$ は正です。

規格化は、$|y\rangle$ を正の実数 $\kappa$ 倍して、ノルムの2乗を $1$ にすることです。$\kappa$ の値を求めます。$\kappa|y\rangle$ のブラは、係数を複素共役にした $\kappa^\ast\langle y|$ で、$\kappa$ は実数なので $\kappa^\ast=\kappa$ です。したがって、$\kappa|y\rangle$ のノルムの2乗は、次の式です。

$$
\big(\kappa\langle y|\big)\big(\kappa|y\rangle\big)=\kappa^2\langle y|y\rangle
$$

これが $1$ になる条件は、次の式です。

$$
\kappa^2\langle y|y\rangle=1
$$

$\langle y|y\rangle$ は正なので、両辺を $\langle y|y\rangle$ で割り、正の平方根をとります。

$$
\kappa=\frac{1}{\sqrt{\langle y|y\rangle}}
$$

この $\kappa$ を $|y\rangle$ に掛けたベクトルを、$|u_{p+1}\rangle$ とします。

$$
|u_{p+1}\rangle:=\frac{|y\rangle}{\sqrt{\langle y|y\rangle}}
$$

加えたあとの組 $|u_1\rangle,\dots,|u_{p+1}\rangle$ が正規直交であることを確かめます。初めの組どうしは、もとから正規直交です。$|u_{p+1}\rangle=\kappa|y\rangle$ のノルムの2乗は、上で計算した $\kappa^2\langle y|y\rangle$ で、$\kappa$ の決め方から $1$ です。

$$
\langle u_{p+1}|u_{p+1}\rangle=\kappa^2\langle y|y\rangle=1
$$

初めの組の各ベクトルとの内積は、内積の線形性で $\kappa$ を外に出すと、$\langle u_j|y\rangle=0$ から $0$ です。

$$
\langle u_j|u_{p+1}\rangle=\kappa\langle u_j|y\rangle=0\qquad(j=1,\dots,p)
$$

逆向きの内積 $\langle u_{p+1}|u_j\rangle$ は、$\langle u_j|u_{p+1}\rangle$ の複素共役なので、これも $0$ です。

$$
\langle u_{p+1}|u_j\rangle=\langle u_j|u_{p+1}\rangle^\ast=0\qquad(j=1,\dots,p)
$$

$|y\rangle=0$ のときは、何も加えません。$\langle y|y\rangle=0$ なので、$\kappa^2\langle y|y\rangle=1$ を満たす $\kappa$ がなく、規格化できないからです。組は、初めの $|u_1\rangle,\dots,|u_p\rangle$ のままで、正規直交です。

ここまでの操作のあとの組は、$|y\rangle\neq0$ なら $|u_1\rangle,\dots,|u_{p+1}\rangle$、$|y\rangle=0$ なら $|u_1\rangle,\dots,|u_p\rangle$ です。どちらの場合も、$|x\rangle$ は、操作のあとの組の線形結合です。これを示すために、$|y\rangle$ の定義の和の項を左辺に移項し、左右を入れ替えます。

$$
|x\rangle=|y\rangle+\sum_{i=1}^p\langle u_i|x\rangle\,|u_i\rangle
$$

$|y\rangle\neq0$ なら、$|u_{p+1}\rangle$ の定義の両辺に $\sqrt{\langle y|y\rangle}$ を掛けると、$|y\rangle=\sqrt{\langle y|y\rangle}\,|u_{p+1}\rangle$ です。これを代入すると、右辺は $|u_1\rangle,\dots,|u_{p+1}\rangle$ の線形結合です。

$$
|x\rangle=\sum_{i=1}^p\langle u_i|x\rangle\,|u_i\rangle+\sqrt{\langle y|y\rangle}\,|u_{p+1}\rangle
$$

$|y\rangle=0$ なら、代入すると、右辺は $|u_1\rangle,\dots,|u_p\rangle$ の線形結合です。

$$
|x\rangle=\sum_{i=1}^p\langle u_i|x\rangle\,|u_i\rangle
$$

どちらの場合も、初めの組 $|u_1\rangle,\dots,|u_p\rangle$ は取り除かず、添字も変えません。加えるのは、$|y\rangle\neq0$ のときの $|u_{p+1}\rangle$ だけで、$|y\rangle=0$ のときは何も加えません。

以上が、グラム・シュミットの直交化の1回の操作です。1回の操作で分かったのは、操作のあとの組が正規直交であることと、$|x\rangle$ が操作のあとの組の線形結合になることの2つです。次の項目では、計算基底を順に $|x\rangle$ にしてこの操作をくり返し、この2つと、初めの組を取り除かず添字も変えないこと、加えるベクトルが $|x\rangle$ と組のベクトルの線形結合 $|y\rangle$ の正の実数倍であることを使います。

**正規直交基底に広げる**：この項目では、グラム・シュミットの直交化で、性質 (a) を示します。性質 (a) は、「正規直交なベクトルの組（1本以上）は、グラム・シュミットの直交化で、ベクトルを加えて、全体の空間の正規直交基底に広げられます。加えるベクトルの本数は、全体の次元から組の本数を引いた数です」という主張でした。

$\mathbb C^n$ の正規直交な組 $|u_1\rangle,\dots,|u_p\rangle$ から始めて、1回の操作を、計算基底 $|0\rangle,\dots,|n-1\rangle$ を順に $|x\rangle$ にして $n$ 回くり返します。計算基底を使う理由は、次のとおりです。1回の操作のあと、$|x\rangle$ は操作のあとの組の線形結合になります。計算基底の $n$ 本をすべて $|x\rangle$ にすれば、どの計算基底のベクトルも組の線形結合になり、そこから、組が張る空間が $\mathbb C^n$ に等しいことを示せます。

2回目からの操作では、「グラム・シュミットの直交化」の項目の $p$ と「初めの組」を、その回の操作の前の組の本数と、その組に読み替えます。この項目の $p$ と「初めの組」は、くり返しを始める前の組 $|u_1\rangle,\dots,|u_p\rangle$（$p\ge1$）の本数と、その組のまま使います。各回の操作では、「グラム・シュミットの直交化」の項目の前提（$\mathbb C^n$ の正規直交な組で、1本以上）が満たされている必要があります。これは、下で確かめます。

各回の操作で加えるベクトルには、その回の操作の前の組の本数に $1$ を足した添字を付けます（「グラム・シュミットの直交化」の項目で $|u_{p+1}\rangle$ と書いたベクトルです。そこでの $p$ は、その回の操作の前の組の本数です）。したがって、組のベクトルの添字は、初めの組の $1,\dots,p$ に続けて、加えた順に $p+1,p+2,\dots$ と並びます。

$n$ 回の操作が終わったときの組を $|u_1\rangle,\dots,|u_F\rangle$ と書き、$F$ を終わったときの組の本数とします。

各回の操作の前の組が前提を満たすことを、回の順にたどって確かめます。正規直交であることと、1本以上であることは、1回の操作で組が正規直交のままで、本数が減らないことから分かります。残りは、組のベクトルがどれも $\mathbb C^n$ に属することです。

1回目の操作の前の組は、初めの組で、各ベクトルは $\mathbb C^n$ に属します。ある回の操作の前の組の各ベクトルが $\mathbb C^n$ に属するとします。

その回で $|y\rangle\neq0$ なら、加えるベクトルは、その回の $|y\rangle$ に正の実数 $\kappa$ を掛けたもので、$|y\rangle$ は、$\mathbb C^n$ のベクトル $|x\rangle$ と、その回の操作の前の組のベクトルの線形結合です。$\mathbb C^n$ のベクトルの線形結合は $\mathbb C^n$ に属するので（「正規直交基底と、展開の係数」の項目）、加えたベクトルも $\mathbb C^n$ に属します。$|y\rangle=0$ なら、何も加えないので、組は前の回のままです。どちらの場合も、次の回の操作の前の組の各ベクトルは $\mathbb C^n$ に属します。これを $n$ 回たどると、どの回の操作の前の組も前提を満たし、終わったときの組のベクトルは、どれも $\mathbb C^n$ に属します。

どの回でも1回の操作を行えるので、1回の操作で組は正規直交のままで、操作は初めの組を取り除かず添字も変えないことから、終わったときの組は正規直交で、初めの $|u_1\rangle,\dots,|u_p\rangle$ をそのまま含みます。

示すのは、終わったときの組が $\mathbb C^n$ の正規直交基底であることと、加えたベクトルの本数が $n-p$ であることです。正規直交基底の定義（正規直交な組で、張る空間が部分空間に等しいこと）のうち、正規直交であることは上で述べたので、残りは、張る空間が $\mathbb C^n$ に等しいことです。

終わったときの組が張る空間が $\mathbb C^n$ に等しいことを示します。$\mathbb C^n$ 自身が部分空間であることは「正規直交基底と、展開の係数」の項目で確かめたので、張る空間が部分空間に等しいことの定義を、$\mathbb C^n$ に当てはめて使えます。その定義から、$\mathbb C^n$ のすべてのベクトルが組の線形結合で書けることと、組の線形結合がすべて $\mathbb C^n$ に属することの2つを示します。

$\mathbb C^n$ のすべてのベクトルが組の線形結合で書けること：まず、計算基底の各ベクトルが、終わったときの組の線形結合で書けることを示し、次に、それを使って任意のベクトルに広げます。

$j$ を $0,\dots,n-1$ のどれか1つに決めます。$j+1$ 回目の操作では、計算基底の $|j\rangle$ を $|x\rangle$ にします。$j+1$ 回目の操作のあとの組の本数を $F_j$ と書くと、そのときの組は $|u_1\rangle,\dots,|u_{F_j}\rangle$ です（$n$ 回目の操作のあとの本数 $F_{n-1}$ が $F$ です）。

1回の操作では、$|x\rangle$ が操作のあとの組の線形結合になることを示しました。$|x\rangle=|j\rangle$ なので、$|j\rangle$ は $|u_1\rangle,\dots,|u_{F_j}\rangle$ の線形結合です。その係数を $a_{j1},\dots,a_{jF_j}$ と書きます。

$$
|j\rangle=\sum_{k=1}^{F_j}a_{jk}|u_k\rangle
$$

そのあとの操作は、組にベクトルを加えるだけで、取り除きません。したがって、終わったときの組 $|u_1\rangle,\dots,|u_F\rangle$ は、$|u_1\rangle,\dots,|u_{F_j}\rangle$ をそのまま含み、$F_j\le F$ です。あとで加えた $|u_{F_j+1}\rangle,\dots,|u_F\rangle$ の係数を $0$ とします。

$$
a_{jk}=0\qquad(k=F_j+1,\dots,F)
$$

終わったときの組での和、つまり $k=1$ から $F$ までの和を、$k=1,\dots,F_j$ の和と $k=F_j+1,\dots,F$ の和に分けます。$F_j=F$ のときは、後ろの和には項が1つもありません。項のない和は、零ベクトルとします。

$$
\sum_{k=1}^Fa_{jk}|u_k\rangle=\sum_{k=1}^{F_j}a_{jk}|u_k\rangle+\sum_{k=F_j+1}^Fa_{jk}|u_k\rangle
$$

後ろの和は、係数 $a_{jk}$ がすべて $0$ なので、零ベクトルです（$F_j=F$ のときも、項のない和なので零ベクトルです）。

$$
\sum_{k=F_j+1}^Fa_{jk}|u_k\rangle=0
$$

これを入れると、後ろの和は零ベクトルで、零ベクトルを足しても和は変わらないので、前の和だけが残ります。

$$
\sum_{k=1}^Fa_{jk}|u_k\rangle=\sum_{k=1}^{F_j}a_{jk}|u_k\rangle
$$

右辺は、$|j\rangle$ を $|u_1\rangle,\dots,|u_{F_j}\rangle$ で展開した上の式の右辺そのものなので、$|j\rangle$ に等しいです。したがって、$|j\rangle$ は、終わったときの組の線形結合として書けます。

$$
\sum_{k=1}^Fa_{jk}|u_k\rangle=|j\rangle\qquad(j=0,\dots,n-1)
$$

$\mathbb C^n$ の任意のベクトル $|v\rangle=(v_0,\dots,v_{n-1})^T$ を、計算基底で書きます。$|j\rangle$ は第 $j+1$ 成分だけが $1$ のベクトルなので、$v_j|j\rangle$ は、第 $j+1$ 成分だけが $v_j$ で、ほかの成分が $0$ のベクトルです。これを $j=0,\dots,n-1$ について足すと、第 $j+1$ 成分が $v_j$ のベクトル、つまり $|v\rangle$ になります。

$$
|v\rangle=\sum_{j=0}^{n-1}v_j|j\rangle
$$

各 $|j\rangle$ に、上で示した終わったときの組での展開の左辺 $\sum_ka_{jk}|u_k\rangle$ を代入します。

$$
|v\rangle=\sum_{j=0}^{n-1}v_j\sum_{k=1}^Fa_{jk}|u_k\rangle
$$

$v_j$ を内側の和の各項に掛けて、二重和にします。

$$
|v\rangle=\sum_{j=0}^{n-1}\sum_{k=1}^Fv_ja_{jk}|u_k\rangle
$$

有限個の項の和なので、足す順序を入れ替えて、$k$ の和を外側にします。

$$
|v\rangle=\sum_{k=1}^F\sum_{j=0}^{n-1}v_ja_{jk}|u_k\rangle
$$

$|u_k\rangle$ は $j$ によらないので、内側の $j$ の和の外に出します。

$$
|v\rangle=\sum_{k=1}^F\Big(\sum_{j=0}^{n-1}v_ja_{jk}\Big)|u_k\rangle
$$

括弧の中の $\sum_jv_ja_{jk}$ は、$|v\rangle$ の成分 $v_0,\dots,v_{n-1}$ と、計算基底を展開したときの係数 $a_{0k},\dots,a_{n-1,k}$ から決まる複素数で、$k$ ごとに1つ決まります。右辺は、$|u_k\rangle$ にこの複素数を掛けて $k=1,\dots,F$ について足したものなので、終わったときの組の線形結合です。$|v\rangle$ は $\mathbb C^n$ の任意のベクトルだったので、$\mathbb C^n$ のすべてのベクトルが、終わったときの組の線形結合で書けます。

組の線形結合がすべて $\mathbb C^n$ に属すること：終わったときの組のベクトルがどれも $\mathbb C^n$ に属することは、この項目の初めで、回の順にたどって確かめました。「正規直交基底と、展開の係数」の項目で確かめたとおり、$\mathbb C^n$ のベクトルの線形結合は $\mathbb C^n$ に属するので、組の線形結合も $\mathbb C^n$ に属します。

$\mathbb C^n$ のすべてのベクトルが終わったときの組の線形結合で書けることと、組の線形結合がすべて $\mathbb C^n$ に属することの2つが成り立つので、張る空間が等しいことの定義から、終わったときの組が張る空間は $\mathbb C^n$ に等しいです。組は正規直交なので、$\mathbb C^n$ の正規直交基底です。計算基底も $\mathbb C^n$ の正規直交基底で、本数は $n$ です。正規直交基底の本数は選び方によらないので、$F=n$ です。

終わったときの組 $|u_1\rangle,\dots,|u_F\rangle$ は、初めの組 $|u_1\rangle,\dots,|u_p\rangle$ と、くり返しの中で加えたベクトルからなります。初めの組がそのまま含まれることは、この項目の初めで、操作がベクトルを加えるだけで取り除かないことから述べました。したがって、加えたベクトルの本数は、終わったときの本数 $F$ から初めの本数 $p$ を引いた $F-p$ で、$F=n$ を入れると $n-p$ です。

以上で、グラム・シュミットの直交化の1回の操作を、計算基底を順に $|x\rangle$ にして $n$ 回くり返すと、正規直交な組が $\mathbb C^n$ の正規直交基底に広がることを示しました。示したのは、次の3つです。

- 終わったときの組 $|u_1\rangle,\dots,|u_F\rangle$ は、$\mathbb C^n$ の正規直交基底である。
- 終わったときの組は、初めの組 $|u_1\rangle,\dots,|u_p\rangle$ をそのまま含む。
- 終わったときの組の本数は $F=n$ で、そのうち初めの $p$ 本を除いた $n-p$ 本が、加えたベクトルである。

ここで、性質 (a) と、それを示すのに使ったことを振り返ります。性質 (a) は、「正規直交なベクトルの組（1本以上）は、グラム・シュミットの直交化で、ベクトルを加えて、全体の空間の正規直交基底に広げられます。加えるベクトルの本数は、全体の次元から組の本数を引いた数です」という主張でした。示した3つを導くのに、ここまでの項目から使ったのは、次の5つです。

- 1回の操作のあと、組は正規直交で、$|x\rangle$ は操作のあとの組の線形結合であること。操作はベクトルを加えるだけで、初めの組を取り除かず添字も変えず、加えるベクトルは、$|x\rangle$ と組のベクトルの線形結合 $|y\rangle$ の正の実数倍であること（「グラム・シュミットの直交化」の項目）。
- 張る空間が部分空間に等しいことの定義（「ベクトルが張る空間」の項目）と、正規直交基底の定義（「正規直交基底と、展開の係数」の項目）。
- $\mathbb C^n$ は部分空間で、$\mathbb C^n$ のベクトルの線形結合は $\mathbb C^n$ に属すること（「正規直交基底と、展開の係数」の項目）。
- 計算基底は $\mathbb C^n$ の正規直交基底で、本数は $n$ であること（「次元」の項目）。
- 正規直交基底の本数は、選び方によらないこと（「次元」の項目）。

示した3つのうち、1つ目と2つ目は、性質 (a) の前半（ベクトルを加えて、全体の空間の正規直交基底に広げられる）です。3つ目について、全体の空間 $\mathbb C^n$ の次元は $n$（「次元」の項目で示しました）、初めの組の本数は $p$ なので、加えた $n-p$ 本は、全体の次元から組の本数を引いた数で、性質 (a) の後半です。したがって、性質 (a) が成り立ちます。

**数値例（グラム・シュミットの直交化、$n=2$、$p=1$）**：1量子ビットの空間 $\mathbb C^2$ で、正規直交な組を、$|u_1\rangle=\frac1{\sqrt2}(1,1)^T$ の1つとします。計算基底は $|0\rangle=(1,0)^T$、$|1\rangle=(0,1)^T$ です。

$|u_1\rangle$ が正規直交な組であることを確かめます。成分は実数なので、ノルムの2乗は成分の2乗の和です。

$$
\langle u_1|u_1\rangle=\Big(\frac1{\sqrt2}\Big)^2+\Big(\frac1{\sqrt2}\Big)^2=1
$$

ノルムの2乗が $1$ なので、$|u_1\rangle$ の1本は正規直交な組で、本数は $p=1$ です。

1回目は、$|0\rangle$ を $|x\rangle$ にします。「正規直交基底に広げる」の項目で、$j+1$ 回目の操作では計算基底の $|j\rangle$ を $|x\rangle$ にしたので、1回目は $j=0$ です。$|x\rangle$ は計算基底のベクトルそのもので、成分は次のとおりです。

$$
|x\rangle=|0\rangle=(1,0)^T
$$

$|y\rangle$ の定義は、次の式でした。

$$
|y\rangle:=|x\rangle-\sum_{i=1}^p\langle u_i|x\rangle\,|u_i\rangle\qquad(\text{$|y\rangle$ の定義：再掲})
$$

1回目の操作の前の組は、初めの組 $|u_1\rangle$ の1本なので、$p=1$ で、和は $i=1$ の項だけです。$|x\rangle=|0\rangle$ を入れます。

$$
|y\rangle=|0\rangle-\langle u_1|0\rangle\,|u_1\rangle
$$

係数は、内積 $\langle u_1|0\rangle$ です。$|u_1\rangle$ の成分は実数なので、複素共役をとっても変わりません。内積は、記号の表で、成分を使って次のように定めました。

$$
\langle\phi|\psi\rangle=\sum_k\phi_k^\ast\psi_k\qquad(\text{記号の表の内積：再掲})
$$

$|\phi\rangle=|u_1\rangle$、$|\psi\rangle=|0\rangle$ とし、成分 $\frac1{\sqrt2},\frac1{\sqrt2}$ と $1,0$ を入れて、共通の $\frac1{\sqrt2}$ をくくり出します。

$$
\langle u_1|0\rangle=\frac1{\sqrt2}(1\cdot1+1\cdot0)=\frac1{\sqrt2}
$$

この係数を使うと、$|y\rangle$ は次のとおりです。上の $|y\rangle$ の式に、$|0\rangle=(1,0)^T$、$\langle u_1|0\rangle=\frac1{\sqrt2}$、$|u_1\rangle=\frac1{\sqrt2}(1,1)^T$ を入れます。

$$
|y\rangle=(1,0)^T-\frac1{\sqrt2}\cdot\frac1{\sqrt2}(1,1)^T=\frac12(1,-1)^T
$$

最後の等号は、次のとおりです。係数と、ベクトルの前の $\frac1{\sqrt2}$ の積は $\frac12$ です。$(1,0)^T$ から成分ごとに引き、$\frac12$ をくくり出します。

$$
(1,0)^T-\frac12(1,1)^T=\Big(1-\frac12,\ 0-\frac12\Big)^T=\Big(\frac12,-\frac12\Big)^T=\frac12(1,-1)^T
$$

$|y\rangle\neq0$ で、ノルムの2乗は、成分の絶対値の2乗の和です。

$$
\langle y|y\rangle=\Big(\frac12\Big)^2+\Big(-\frac12\Big)^2=\frac12
$$

規格化の $\kappa$ は、次の値です。

$$
\kappa=\frac1{\sqrt{\langle y|y\rangle}}=\frac1{\sqrt{1/2}}=\sqrt2
$$

$|y\rangle$ に $\kappa$ を掛けて、$|u_2\rangle$ を加えます。添字の $2$ は、1回目の操作の前の組の本数 $1$ に $1$ を足した数です。

$$
|u_2\rangle=\sqrt2\cdot\frac12(1,-1)^T=\frac1{\sqrt2}(1,-1)^T
$$

1回の操作の1つ目の結果のとおり、操作のあとの組 $|u_1\rangle,|u_2\rangle$ が正規直交であることを、内積の成分の式で確かめます。成分はどれも実数で、複素共役をとっても変わりません。

$$
\langle u_2|u_2\rangle=\frac12\big(1\cdot1+(-1)\cdot(-1)\big)=1,\qquad\langle u_1|u_2\rangle=\frac12\big(1\cdot1+1\cdot(-1)\big)=0
$$

成分が実数なので、$\langle u_2|u_1\rangle$ も $0$ です。

1回の操作の2つ目の結果のとおり、$|x\rangle=|0\rangle$ が、操作のあとの組 $|u_1\rangle,|u_2\rangle$ の線形結合であることを確かめます。上の $|y\rangle=|0\rangle-\langle u_1|0\rangle\,|u_1\rangle$ の第2項を移項し、左右を入れ替えます。

$$
|0\rangle=|y\rangle+\langle u_1|0\rangle\,|u_1\rangle
$$

$|u_2\rangle=\sqrt2\,|y\rangle$ の両辺を $\sqrt2$ で割ります。

$$
|y\rangle=\frac1{\sqrt2}|u_2\rangle
$$

これと $\langle u_1|0\rangle=\frac1{\sqrt2}$ を入れます。得られる式は、「正規直交基底に広げる」の項目の式 $|j\rangle=\sum_{k=1}^{F_j}a_{jk}|u_k\rangle$ の、$j=0$ の場合です。1回目の操作のあとの組は2本なので、$F_0=2$ です。

$$
|0\rangle=\frac1{\sqrt2}|u_1\rangle+\frac1{\sqrt2}|u_2\rangle
$$

係数は、$a_{01}=a_{02}=\frac1{\sqrt2}$ です。

2回目は、$|1\rangle$ を $|x\rangle$ にします。$j=1$ で、成分は $|x\rangle=|1\rangle=(0,1)^T$ です。2回目の操作の前の組は $|u_1\rangle,|u_2\rangle$ の2本です。「正規直交基底に広げる」の項目の取り決めで、$|y\rangle$ の定義の $p$ を、この本数 $2$ に読み替えます（見出しの $p=1$ は、初めの組の本数のままです）。和は $i=1,2$ の2項です。$|x\rangle=|1\rangle$ を入れます。

$$
|y\rangle=|1\rangle-\langle u_1|1\rangle\,|u_1\rangle-\langle u_2|1\rangle\,|u_2\rangle
$$

係数は、内積 $\langle u_1|1\rangle$ と $\langle u_2|1\rangle$ です。$|u_2\rangle$ の成分も実数です。

$$
\langle u_1|1\rangle=\frac1{\sqrt2}(1\cdot0+1\cdot1)=\frac1{\sqrt2},\qquad\langle u_2|1\rangle=\frac1{\sqrt2}\big(1\cdot0+(-1)\cdot1\big)=-\frac1{\sqrt2}
$$

この係数を使うと、$|y\rangle$ は次のとおりです。係数と、ベクトルの前の $\frac1{\sqrt2}$ の積は、第2項で $\frac12$、第3項で $-\frac12$ です。第3項は、定義の引き算の $-$ と合わせて $+\frac12$ になります。

$$
|y\rangle=(0,1)^T-\frac1{\sqrt2}\cdot\frac1{\sqrt2}(1,1)^T-\Big(-\frac1{\sqrt2}\Big)\cdot\frac1{\sqrt2}(1,-1)^T=(0,1)^T-\frac12(1,1)^T+\frac12(1,-1)^T
$$

成分ごとに計算します。

$$
|y\rangle=\Big(0-\frac12+\frac12,\ 1-\frac12-\frac12\Big)^T=(0,0)^T
$$

$|y\rangle=0$ なので、何も加えません。1回目と同じく、$|x\rangle=|1\rangle$ が、組 $|u_1\rangle,|u_2\rangle$ の線形結合であることを確かめます。2回目の初めに書いた、内積を係数にした $|y\rangle$ の式の第2項と第3項を移項し、左右を入れ替えます。

$$
|1\rangle=|y\rangle+\langle u_1|1\rangle\,|u_1\rangle+\langle u_2|1\rangle\,|u_2\rangle
$$

$|y\rangle=0$ と、上の2つの内積を入れます。得られる式は、$|j\rangle=\sum_{k=1}^{F_j}a_{jk}|u_k\rangle$ の、$j=1$ の場合です。2回目は何も加えないので、組は2本のままで、$F_1=2$ です。

$$
|1\rangle=\frac1{\sqrt2}|u_1\rangle-\frac1{\sqrt2}|u_2\rangle
$$

係数は、$a_{11}=\frac1{\sqrt2}$、$a_{12}=-\frac1{\sqrt2}$ です。

終わったときの組は $|u_1\rangle,|u_2\rangle$ の2本で、終わったときの組の本数 $F$ は $2$ です。これは $n=2$ と一致します。$\mathbb C^2$ のベクトルは、計算基底 $|0\rangle,|1\rangle$ の線形結合で、上の2つの式を代入すると、$|u_1\rangle,|u_2\rangle$ の線形結合になります。逆に、$|u_1\rangle,|u_2\rangle$ の線形結合は $\mathbb C^2$ のベクトルです。組が正規直交であることは、1回目のあとに確かめました。したがって、$|u_1\rangle,|u_2\rangle$ は $\mathbb C^2$ の正規直交基底です。初めの組の本数は $p=1$ なので、初めの $|u_1\rangle$ に $n-p=2-1=1$ 本を加えたことになり、性質 (a) の本数と一致します。

無限次元での直交化と完全性は [Part XV](#p15)、積分による完備性の証明は [Part XVI](#p16) に分けました。ここでは有限次元の基底の延長に戻ります。

<a id="A-5-3-7"></a>

#### A-5-3-7. 計算機での誤差と直交化法の比較

**計算機での誤差（グラム・シュミットの直交化）**：この項目は、性質 (a)・(b) の導出には使いません。実験やシミュレーションで、グラム・シュミットの直交化を計算機で行うときに起きることを示します。

ここまでの導出では、数を正確に計算しました。計算機では、実数を、有限の桁の2進数（浮動小数点数）に丸めて計算します。丸めがあると、2つのことが起きます。1つは、$|y\rangle=0$ になるはずの回で、計算した $|y\rangle$ が $0$ にならないことです。もう1つは、計算した組のベクトルどうしが、直交からずれることです。

この項目では、まず丸めの大きさを示し、2つのことを順に数値例で示します。そのあと、直交からのずれを抑える方法として、修正グラム・シュミット法とハウスホルダー法の概要を示します。修正グラム・シュミット法と区別するとき、ここまでの方法（係数を、元の $|x\rangle$ との内積で計算する方法）を、古典グラム・シュミット法と呼びます（量子に対する古典の意味ではありません）。

Python の float（倍精度の浮動小数点数）では、計算の結果を、最も近い浮動小数点数に丸めます。数 $a$ を丸めた値を、$\mathrm{fl}(a)$ と書きます。丸めの誤差 $|\mathrm{fl}(a)-a|$ を $|a|$ で割った値は、次の $\eta$ 以下です（極端に大きい数・小さい数を除きます）。$\eta$ を、単位丸め誤差と呼びます。

$$
\eta=2^{-53}\approx1.1\times10^{-16}
$$

$1$ のすぐ上の浮動小数点数は $1+2\eta$ です。$1$ と $1+2\eta$ の間の数は、近い方に丸められるので、真ん中の $1+\eta$ より小さい数は $1$ に丸められます。

<!-- 出典（浮動小数点の丸め）：IEEE 754（倍精度は仮数 53 ビット、基本演算と平方根の結果は正確な値を丸めたもの）。Higham, Accuracy and Stability of Numerical Algorithms, 2nd ed. (SIAM, 2002), 第2章の浮動小数点演算の標準モデル（fl(x op y)=(x op y)(1+δ), |δ|≤u、倍精度で u=2^-53。正規化数の範囲（およそ 2.2e-308〜1.8e308）でのみ成り立つ）。節番号は未確認。NumPy 2.5.3 の numpy.finfo(float).eps は 2^-52=2η（1 と、その次の浮動小数点数の差）で、Claude が 2026-11-23 に確かめた。 -->

**$|y\rangle=0$ の判定**：数値例の2回目を、倍精度で計算します。$|u_1\rangle=\frac1{\sqrt2}(1,1)^T$ と、1回目に計算した $|u_2\rangle$ を使い、$|x\rangle=|1\rangle$ として、$|y\rangle$ の定義のとおり、係数を $|x\rangle$ との内積で求めます。NumPy で求めた $|y\rangle$ は、次のとおりです。

$$
|y\rangle\approx\big(1.1\times10^{-16},\ 3.3\times10^{-16}\big)^T
$$

正確な計算では、$|y\rangle=0$ でした。計算した $|y\rangle$ の成分は $0$ でないので、$|y\rangle\neq0$ の場合として規格化すると、丸め誤差だけで向きが決まったベクトルを、組に加えてしまいます。

そこで、正の数 $\tau$ を決めておき、$|y\rangle$ のノルムが $|x\rangle$ のノルムの $\tau$ 倍以下なら、$|y\rangle=0$ とみなします。

$$
\sqrt{\langle y|y\rangle}\le\tau\sqrt{\langle x|x\rangle}
$$

右辺に $|x\rangle$ のノルムを掛けるのは、判定が $|x\rangle$ の大きさによらないようにするためです。$|x\rangle$ を正の数 $\lambda$ 倍すると、内積 $\langle u_i|x\rangle$ も $\lambda$ 倍になるので、$|y\rangle$ の定義の各項が $\lambda$ 倍になり、$|y\rangle$ も $\lambda$ 倍になります。したがって、両辺がどちらも $\lambda$ 倍になり、判定は変わりません。

数値例の2回目では、比 $\sqrt{\langle y|y\rangle}/\sqrt{\langle x|x\rangle}$ は約 $3.5\times10^{-16}$ で、$\eta$ の約3倍です。引き算や掛け算のたびに、相対的に $\eta$ 程度の丸め誤差が入り、それが積み重なるからです。

そのため、$\tau$ は $\eta$ より十分大きくとります。たとえば $\tau=10^{-10}$ なら、この $|y\rangle$ は $0$ とみなされます。

ただし、この判定は、$\tau$ を許容誤差とした数値的な判定で、正確な一次独立の判定ではありません。たとえば $|u_1\rangle=(1,0)^T$、$|x\rangle=(1,\varepsilon)^T$（$\varepsilon>0$）では、正確な $|y\rangle$ は $(0,\varepsilon)^T\neq0$ で、$|x\rangle$ は $|u_1\rangle$ の線形結合ではありません。このときの比は、次のとおりです。

$$
\frac{\sqrt{\langle y|y\rangle}}{\sqrt{\langle x|x\rangle}}=\frac{\varepsilon}{\sqrt{1+\varepsilon^2}}
$$

この比が $\tau$ 以下なら、$|y\rangle=0$ と判定されます。$|x\rangle$ を $|u_1\rangle$ と独立なベクトルとして扱いたいなら、$\tau$ をこの比より小さくとる必要があります。

**直交からのずれ**：$\mathbb C^4$（$n=4$）の次の3本のベクトルを、古典グラム・シュミット法で直交化します。$\varepsilon=10^{-8}$ とします。3本とも、最初の成分が $1$ で、ほかの成分は $0$ か $\varepsilon$ なので、互いに近い向きを向いています。

$$
|\xi_1\rangle=(1,\varepsilon,0,0)^T,\qquad|\xi_2\rangle=(1,0,\varepsilon,0)^T,\qquad|\xi_3\rangle=(1,0,0,\varepsilon)^T
$$

<!-- 出典（3本のベクトル）：この形の行列（列が (1,ε,0,0), (1,0,ε,0), (1,0,0,ε)）は、ロイヒリ（Läuchli, 1961）の行列として知られ、Björck, Numerical Methods for Least Squares Problems (SIAM, 1996) などで古典と修正グラム・シュミットの比較に使われる（二次資料による。原論文と Björck の該当箇所は未確認）。下の計算は、Claude が NumPy で同じ値になることを確かめた（2026-11-23）。 -->

$|\xi_1\rangle$ を規格化した1本を初めの組とし、計算基底ではなく、$|\xi_2\rangle$、$|\xi_3\rangle$ を順に $|x\rangle$ にします。

規格化では、$\langle\xi_1|\xi_1\rangle=1+\varepsilon^2$ を計算します（$\varepsilon^2$ を求めるときの丸めは、下で述べるとおり無視します）。$\varepsilon^2=10^{-16}$ は $\eta\approx1.1\times10^{-16}$ より小さく、$1+\varepsilon^2$ は真ん中の $1+\eta$ より小さいので、$1$ に丸められます。

$$
\mathrm{fl}(1+\varepsilon^2)=1
$$

規格化では $\sqrt1=1$ で割るので、計算した $|u_1\rangle$ は、$|\xi_1\rangle$ のままです。

$$
|u_1\rangle=(1,\varepsilon,0,0)^T
$$

ここから先は、この丸めだけを考え、ほかの計算の丸め（相対的に $\eta$ 程度）は無視します。そのうえで、計算機に記憶されたベクトルについて、内積を正確に計算します。この丸めだけを残しても、下で見る直交からのずれは説明できます。NumPy で、すべての丸めを入れて求めた値も、下の値と一致します（$0$ でない値は相対的に $\eta$ 程度の差で、$0$ の値は $\eta$ 程度の大きさの差で）。

記憶された $|u_1\rangle$ のノルムの2乗は、正確には $1$ ではありません（倍精度で求めたこの値は、$1$ に丸められます）。

$$
\langle u_1|u_1\rangle=1+\varepsilon^2
$$

規格化からのずれ $\varepsilon^2$ は $10^{-16}$ で、丸め誤差の大きさです。

1回目は、$|\xi_2\rangle$ を $|x\rangle$ にします。係数は $\langle u_1|\xi_2\rangle=1\cdot1+\varepsilon\cdot0=1$ です。

$$
|y\rangle=|\xi_2\rangle-1\cdot|u_1\rangle=(0,-\varepsilon,\varepsilon,0)^T
$$

$\langle y|y\rangle$ は成分の2乗の和で、$\kappa$ はその正の平方根の逆数です。

$$
\langle y|y\rangle=\varepsilon^2+\varepsilon^2=2\varepsilon^2,\qquad\kappa=\frac1{\sqrt{2\varepsilon^2}}=\frac1{\sqrt2\,\varepsilon}
$$

$|y\rangle$ に $\kappa$ を掛けて、$|u_2\rangle$ とします。

$$
|u_2\rangle=\kappa|y\rangle=\frac1{\sqrt2}(0,-1,1,0)^T
$$

$|u_1\rangle$ と $|u_2\rangle$ が直交しているかを、$|y\rangle$ が組のベクトルと直交することを示した式で調べます。

$$
\langle u_j|y\rangle=\langle u_j|x\rangle-\sum_{i=1}^p\langle u_i|x\rangle\,\langle u_j|u_i\rangle\qquad\text{(A-65a) の再掲}
$$

そこでは、$\langle u_j|u_i\rangle=\delta_{ji}$ を使い、和を $i=j$ の項だけにして、$0$ を導きました。記憶された $|u_1\rangle$ では $\langle u_1|u_1\rangle=1+\varepsilon^2$ なので、$j=1$、$p=1$、$|x\rangle=|\xi_2\rangle$ とすると、$0$ になりません。

$$
\langle u_1|y\rangle=1-1\cdot(1+\varepsilon^2)=-\varepsilon^2
$$

$|u_2\rangle=\kappa|y\rangle$ なので、内積の線形性で $\kappa$ を外に出します。

$$
\langle u_1|u_2\rangle=\kappa\langle u_1|y\rangle=\frac1{\sqrt2\,\varepsilon}\cdot\big(-\varepsilon^2\big)=-\frac{\varepsilon}{\sqrt2}
$$

成分から直接計算しても、同じ値です。

$$
\langle u_1|u_2\rangle=\frac1{\sqrt2}\big(1\cdot0+\varepsilon\cdot(-1)+0\cdot1+0\cdot0\big)=-\frac{\varepsilon}{\sqrt2}
$$

成分は実数なので、$\langle u_2|u_1\rangle$ も同じ値です。$10^{-16}$ のずれ $\varepsilon^2$ が、規格化で $\kappa$ 倍され、約 $7\times10^{-9}$ のずれになりました。

2回目は、$|\xi_3\rangle$ を $|x\rangle$ にします。係数は、$|\xi_3\rangle$ との内積です。

$$
\langle u_1|\xi_3\rangle=1\cdot1+\varepsilon\cdot0+0\cdot0+0\cdot\varepsilon=1,\qquad\langle u_2|\xi_3\rangle=\frac1{\sqrt2}\big(0\cdot1+(-1)\cdot0+1\cdot0+0\cdot\varepsilon\big)=0
$$

この係数で、$|y\rangle$ を作ります。

$$
|y\rangle=|\xi_3\rangle-1\cdot|u_1\rangle-0\cdot|u_2\rangle=(0,-\varepsilon,0,\varepsilon)^T
$$

1回目と同じく、$\langle y|y\rangle=2\varepsilon^2$ で、$\kappa=\frac1{\sqrt2\,\varepsilon}$ です。

$$
|u_3\rangle=\kappa|y\rangle=\frac1{\sqrt2}(0,-1,0,1)^T
$$

再掲した式で、$j=2$、$p=2$、$|x\rangle=|\xi_3\rangle$ とします。$\langle u_2|u_2\rangle=\frac12(1+1)=1$ ですが、$\langle u_2|u_1\rangle=-\frac{\varepsilon}{\sqrt2}$ なので、$i=1$ の項が残ります。

$$
\langle u_2|y\rangle=0-1\cdot\Big(-\frac{\varepsilon}{\sqrt2}\Big)-0\cdot1=\frac{\varepsilon}{\sqrt2}
$$

$\kappa$ を外に出して、値を入れます。

$$
\langle u_2|u_3\rangle=\kappa\langle u_2|y\rangle=\frac1{\sqrt2\,\varepsilon}\cdot\frac{\varepsilon}{\sqrt2}=\frac12
$$

成分から直接計算しても、同じ値です。

$$
\langle u_2|u_3\rangle=\frac12\big(0\cdot0+(-1)\cdot(-1)+1\cdot0+0\cdot1\big)=\frac12
$$

$|u_2\rangle$ と $|u_3\rangle$ は、直交していません。約 $7\times10^{-9}$ のずれが、2回目の規格化で $\frac12$ に拡大されました。

拡大が起きるのは、$\kappa$ が $|y\rangle$ のノルムの逆数だからです。ある回の $|x\rangle$ が、その回の操作の前の組の線形結合に近いと、$|y\rangle$ のノルムが $|x\rangle$ のノルムに比べて小さくなり、$\kappa$ が大きくなります。その回で、組の直交からの小さなずれが、大きく拡大されます。

この項目では、直交化するベクトルのどれかについて、そのベクトルを $|x\rangle$ にした回の比 $\sqrt{\langle y|y\rangle}/\sqrt{\langle x|x\rangle}$ が、正確に直交化したときに小さいことを、ベクトルの組が一次従属に近いと言います。

上の例で、正確に直交化したときの比は、1回目が約 $1.4\times10^{-8}$、2回目が約 $1.2\times10^{-8}$ です（SymPy で計算）。1回目の比は $\sqrt2\,\varepsilon$ に近く、上で求めた $\langle y|y\rangle=2\varepsilon^2$ の平方根と、ほぼ同じです。2回目の比は、下の修正グラム・シュミット法で確かめます。

**修正グラム・シュミット法**：係数を、元の $|x\rangle$ との内積ではなく、それまでの項を引いたあとのベクトルとの内積で計算する方法です。$|x^{(0)}\rangle:=|x\rangle$ とし、$i=1,\dots,p$ の順に、次のように定めます。

$$
|x^{(i)}\rangle:=|x^{(i-1)}\rangle-\langle u_i|x^{(i-1)}\rangle\,|u_i\rangle\qquad(i=1,\dots,p)
$$

最後の $|x^{(p)}\rangle$ を $|y\rangle$ にします。組が正確に正規直交なら、この $|y\rangle$ は、古典グラム・シュミット法の $|y\rangle$ と同じです。これを示します。

たとえば $|x^{(2)}\rangle$ は、定義で $i=2$ とし、右辺の $|x^{(1)}\rangle$ に $i=1$ の定義を入れると、次のとおりです。

$$
|x^{(2)}\rangle=|x\rangle-\langle u_1|x^{(0)}\rangle\,|u_1\rangle-\langle u_2|x^{(1)}\rangle\,|u_2\rangle
$$

同じように、定義を $i=1$ から $i=l$ まで順に代入すると、$|x^{(l)}\rangle$ は、$|x\rangle$ から、$k=1,\dots,l$ の項を引いたベクトルです（$l=0$ のときは、和は空で $|x\rangle$ です）。

$$
|x^{(l)}\rangle=|x\rangle-\sum_{k=1}^{l}\langle u_k|x^{(k-1)}\rangle\,|u_k\rangle\qquad(l=0,\dots,p)
$$

$i$ を $1,\dots,p$ のどれか1つに決め、$l=i-1$ とした式に、$\langle u_i|$ を両辺に左から掛けます。和の $k$ は $i$ より小さいので、正規直交性から $\langle u_i|u_k\rangle=0$ で、和の項はすべて消えます。

$$
\langle u_i|x^{(i-1)}\rangle=\langle u_i|x\rangle\qquad(i=1,\dots,p)
$$

$l=p$ とした式の係数に、これを入れます。

$$
|x^{(p)}\rangle=|x\rangle-\sum_{k=1}^{p}\langle u_k|x\rangle\,|u_k\rangle
$$

右辺は、グラム・シュミットの直交化の項目の $|y\rangle$ の定義の右辺と同じです。組が丸めで正規直交からずれているときは、和の項が消えず、係数が古典グラム・シュミット法と変わります。

上の例で、これを確かめます。1回目は、組が $|u_1\rangle$ の1本（$p=1$）なので、修正の定義でも $|y\rangle=|x^{(1)}\rangle=|\xi_2\rangle-\langle u_1|\xi_2\rangle|u_1\rangle$ で、古典と同じ $|u_2\rangle$ になります。違いが出るのは2回目です。

$$
|x^{(1)}\rangle=|\xi_3\rangle-\langle u_1|\xi_3\rangle\,|u_1\rangle=(1,0,0,\varepsilon)^T-(1,\varepsilon,0,0)^T=(0,-\varepsilon,0,\varepsilon)^T
$$

次の係数は、$|x^{(1)}\rangle$ との内積です。$|x^{(1)}\rangle$ の定義の両辺に $\langle u_2|$ を左から掛け、内積の線形性で項に分けます。

$$
\langle u_2|x^{(1)}\rangle=\langle u_2|\xi_3\rangle-\langle u_1|\xi_3\rangle\,\langle u_2|u_1\rangle=0-1\cdot\Big(-\frac{\varepsilon}{\sqrt2}\Big)=\frac{\varepsilon}{\sqrt2}
$$

古典グラム・シュミット法の係数 $\langle u_2|\xi_3\rangle=0$ と違い、上で $\langle u_2|y\rangle$ に残った項と同じ $\frac{\varepsilon}{\sqrt2}$ です。$|y\rangle=|x^{(2)}\rangle$ の定義の両辺に $\langle u_2|$ を左から掛け、$\langle u_2|u_2\rangle=1$ を使うと、この項が打ち消されます。

$$
\langle u_2|y\rangle=\langle u_2|x^{(1)}\rangle-\langle u_2|x^{(1)}\rangle\,\langle u_2|u_2\rangle=0
$$

成分で確かめます。係数 $\frac{\varepsilon}{\sqrt2}$ と $|u_2\rangle=\frac1{\sqrt2}(0,-1,1,0)^T$ の積は、$\frac{\varepsilon}{2}(0,-1,1,0)^T$ です。$|x^{(1)}\rangle$ から成分ごとに引きます。

$$
|y\rangle=|x^{(2)}\rangle=(0,-\varepsilon,0,\varepsilon)^T-\frac{\varepsilon}{2}(0,-1,1,0)^T=\frac{\varepsilon}{2}(0,-1,-1,2)^T
$$

ノルムの2乗と $\kappa$ は、次のとおりです。

$$
\langle y|y\rangle=\frac{\varepsilon^2}{4}(1+1+4)=\frac{3\varepsilon^2}{2},\qquad\kappa=\frac1{\sqrt{3\varepsilon^2/2}}=\sqrt{\frac23}\,\frac1{\varepsilon}
$$

$\sqrt{\langle y|y\rangle}=\sqrt{3/2}\,\varepsilon\approx1.2\times10^{-8}$ で、上で述べた2回目の比と、ほぼ同じです。$\kappa\cdot\frac{\varepsilon}{2}=\frac1{\sqrt6}$ なので、$|u_3\rangle$ は次のとおりです。

$$
|u_3\rangle=\kappa|y\rangle=\frac1{\sqrt6}(0,-1,-1,2)^T
$$

$|u_2\rangle$ との内積は、$0$ です。

$$
\langle u_2|u_3\rangle=\frac1{\sqrt{12}}\big(0\cdot0+(-1)\cdot(-1)+1\cdot(-1)+0\cdot2\big)=0
$$

倍精度で求めたこの内積は、$0$ ではなく、$\eta$ の程度（約 $10^{-16}$）です。この例では、修正グラム・シュミット法で、$\langle u_2|u_1\rangle$ のずれが $\langle u_2|u_3\rangle$ に入りませんでした。

$|u_1\rangle$ との内積は、$0$ になりません。$\langle u_1|$ を $|x^{(1)}\rangle$ と $|x^{(2)}\rangle$ の定義の両辺に左から掛け、$\langle u_1|\xi_3\rangle=1$、$\langle u_1|u_1\rangle=1+\varepsilon^2$、$\langle u_1|u_2\rangle=-\frac{\varepsilon}{\sqrt2}$、$\langle u_2|x^{(1)}\rangle=\frac{\varepsilon}{\sqrt2}$ を入れます。

$$
\langle u_1|x^{(1)}\rangle=1-1\cdot(1+\varepsilon^2)=-\varepsilon^2,\qquad\langle u_1|x^{(2)}\rangle=-\varepsilon^2-\frac{\varepsilon}{\sqrt2}\cdot\Big(-\frac{\varepsilon}{\sqrt2}\Big)=-\frac{\varepsilon^2}{2}
$$

$|u_3\rangle=\kappa|x^{(2)}\rangle$ なので、$\kappa=\sqrt{\frac23}\,\frac1{\varepsilon}$ を掛けます。

$$
\langle u_1|u_3\rangle=\sqrt{\frac23}\,\frac1{\varepsilon}\cdot\Big(-\frac{\varepsilon^2}{2}\Big)=-\frac{\varepsilon}{\sqrt6}
$$

$\langle u_1|u_1\rangle$ の $\varepsilon^2$ のずれが、この回の $\kappa$ で拡大され、$\langle u_1|u_2\rangle$ と同じ程度のずれになっています。

この例では修正グラム・シュミット法がよく効きましたが、いつもそうなるわけではありません。修正グラム・シュミット法でも直交からのずれは残り、一次従属に近い組ほど大きくなることが知られています（下の表）。

**ハウスホルダー法**：内積を係数にした線形結合を引いて直交するベクトルを作る代わりに、ユニタリ行列を掛けることをくり返して、正規直交基底を作る方法です。ここでは、使う行列と、組み立て方の概要を示します。

$\langle h|h\rangle=1$ の $|h\rangle\in\mathbb C^n$ について、次の行列 $W$ を考えます。$I$ は $n\times n$ の単位行列です。

$$
W:=I-2|h\rangle\langle h|
$$

$(|h\rangle\langle h|)^\dagger=|h\rangle\langle h|$ なので、$W^\dagger=W$ です。$W^\dagger W$ を展開し、$\langle h|h\rangle=1$ を使います。

$$
W^\dagger W=\big(I-2|h\rangle\langle h|\big)\big(I-2|h\rangle\langle h|\big)=I-4|h\rangle\langle h|+4|h\rangle\langle h|h\rangle\langle h|=I
$$

したがって、$W$ はユニタリです。$W^\dagger=W$ なので、$W^2=W^\dagger W=I$ です。$W$ を、ハウスホルダー変換と呼びます。

$W$ が $|x\rangle\neq0$ を $|0\rangle$ の複素数倍に写すような $|h\rangle$ を作ります。$|x\rangle$ の最初の成分を $x_0=|x_0|e^{i\varphi}$ と書きます（$x_0=0$ なら $\varphi=0$ とします）。$\alpha$ を、次の数とします。

$$
\alpha:=-e^{i\varphi}\sqrt{\langle x|x\rangle}
$$

$|\tilde h\rangle:=|x\rangle-\alpha|0\rangle$ とします。$\langle0|x\rangle=x_0$、$\langle0|0\rangle=1$ です。$\alpha$ の複素共役と $x_0$ の積は、$e^{-i\varphi}e^{i\varphi}=1$ から、$0$ 以下の実数です。

$$
\alpha^\ast x_0=-\sqrt{\langle x|x\rangle}\,|x_0|
$$

$\langle\tilde h|=\langle x|-\alpha^\ast\langle0|$ を使い、内積の線形性で $\langle\tilde h|x\rangle$ と $\langle\tilde h|\tilde h\rangle$ を項に分けます。$\alpha x_0^\ast$ は $\alpha^\ast x_0$ の複素共役で、同じ実数です。$|\alpha|^2=\langle x|x\rangle$ も使います。

$$
\langle\tilde h|x\rangle=\langle x|x\rangle-\alpha^\ast x_0=\langle x|x\rangle+\sqrt{\langle x|x\rangle}\,|x_0|
$$

$$
\langle\tilde h|\tilde h\rangle=\langle x|x\rangle-\alpha x_0^\ast-\alpha^\ast x_0+|\alpha|^2=2\Big(\langle x|x\rangle+\sqrt{\langle x|x\rangle}\,|x_0|\Big)
$$

$\langle x|x\rangle>0$ なので $\langle\tilde h|\tilde h\rangle>0$ で、$|\tilde h\rangle\neq0$ です。$|h\rangle:=|\tilde h\rangle/\sqrt{\langle\tilde h|\tilde h\rangle}$ とします。上の2つの式から $2\langle\tilde h|x\rangle/\langle\tilde h|\tilde h\rangle=1$ なので、$W|x\rangle$ は次のとおりです。

$$
W|x\rangle=|x\rangle-2|h\rangle\langle h|x\rangle=|x\rangle-\frac{2\langle\tilde h|x\rangle}{\langle\tilde h|\tilde h\rangle}|\tilde h\rangle=|x\rangle-|\tilde h\rangle=\alpha|0\rangle
$$

$\sqrt{\langle x|x\rangle}$ に $-e^{i\varphi}$ を掛けて $\alpha$ としたのは、$\langle\tilde h|\tilde h\rangle$ を、$0$ 以上の2つの数の和にするためです。$+e^{i\varphi}$ を掛けると、$\langle\tilde h|\tilde h\rangle=2\big(\langle x|x\rangle-\sqrt{\langle x|x\rangle}\,|x_0|\big)$ になり、$|x\rangle$ が $|0\rangle$ の複素数倍に近いとき、近い数どうしの引き算になります。「直交からのずれ」の例で、小さい $\sqrt{\langle y|y\rangle}$ で割って誤差が拡大されたのと同じように、$|h\rangle$ を求める割り算で、丸め誤差が拡大されます。

正規直交基底は、次のように組み立てます。直交化するベクトルの本数を $s$（$1\le s\le n$）とし、$|\xi_1\rangle,\dots,|\xi_s\rangle$ を列に並べた $n\times s$ 行列を $A$ とします。まず、$A$ の第1列を $|0\rangle$ の複素数倍に写す $W_1$ を、$A$ に掛けます。

$k$ 回目（$k=2,\dots,s$）は、$W_{k-1}\cdots W_1A$ の第 $k$ 列の、$k$ 番目から下の $n-k+1$ 個の成分（$|k-1\rangle,\dots,|n-1\rangle$ の成分）を、$n-k+1$ 成分のベクトルとして上の作り方に入れます。上の作り方の $|0\rangle$ は、ここでは $\mathbb C^{n-k+1}$ の計算基底の最初のベクトルです。得た $|h\rangle$ の先頭に $0$ を $k-1$ 個付けたもので、$W_k$ を作ります。

この $|h\rangle$ の最初の $k-1$ 個の成分は $0$ なので、$W_k=I-2|h\rangle\langle h|$ は、どのベクトルの最初の $k-1$ 個の成分も変えません。第 $k$ 列は、$|0\rangle,\dots,|k-1\rangle$ の成分だけになります。第1〜第 $k-1$ 列は、それまでの回で $|0\rangle,\dots,|k-2\rangle$ の成分だけになっていて、$|h\rangle$ と直交するので、$W_k$ で変わりません。

1回目も含めて、写す成分がすべて $0$ の回は、上の作り方が使えない（$|x\rangle\neq0$ が要る）ので、$W_k=I$ とします。

$s$ 回くり返すと、$W_s\cdots W_1A$ は、上三角行列（対角より下の成分が $0$）になります。この上三角行列を $R$ と書きます。

$$
W_s\cdots W_1A=R
$$

両辺に左から $W_1W_2\cdots W_s$ を掛けます。左辺では、中央の $W_sW_s$ から順に $W_k^2=I$ を使うと、$W_1\cdots W_sW_s\cdots W_1=I$ なので、$A$ になります。

$$
A=QR,\qquad Q:=W_1W_2\cdots W_s
$$

$Q$ がユニタリであることを確かめます。$W_k^\dagger=W_k$ なので $Q^\dagger=W_s\cdots W_1$ で、同じように中央から順に $W_k^2=I$ を使います。

$$
Q^\dagger Q=W_s\cdots W_2W_1W_1W_2\cdots W_s=I
$$

$Q^\dagger Q$ の $(i,j)$ 成分は、$Q$ の第 $i$ 列と第 $j$ 列の内積なので、$Q$ の $n$ 本の列は正規直交です。性質 (a) で、この組に加える本数は $n-n=0$ なので、$Q$ の列は、すでに $\mathbb C^n$ の正規直交基底です。

$Q$ の第 $i$ 列を $|e_i\rangle$（$i=1,\dots,n$）と書きます。$A=QR$ の第 $k$ 列（$k=1,\dots,s$）を比べ、$R$ が上三角で $i>k$ の $R_{ik}$ が $0$ であることを使います。

$$
|\xi_k\rangle=\sum_{i=1}^{k}R_{ik}\,|e_i\rangle\qquad(k=1,\dots,s)
$$

$|\xi_k\rangle$ は、$|e_1\rangle,\dots,|e_k\rangle$ の線形結合です。$|\xi_1\rangle,\dots,|\xi_s\rangle$ が一次独立なら、$|e_1\rangle,\dots,|e_s\rangle$ は、それらが張る空間の正規直交基底で、$Q$ の残りの $n-s$ 列は、それを $\mathbb C^n$ に広げるベクトル（性質 (a) で加えるベクトル）に当たります。

計算機で求めた $Q$ の直交からのずれは、ベクトルの組が一次従属に近くても、$\eta$ の定数倍（定数は $n$ と $s$ による）にとどまることが、誤差解析で示されています。

<!-- 出典（ハウスホルダー法）：Householder, "Unitary triangularization of a nonsymmetric matrix", J. ACM 5 (1958) 339–342。直交性のずれが単位丸め誤差の定数倍にとどまること：Higham, Accuracy and Stability of Numerical Algorithms, 2nd ed. (2002) の QR 分解の章（章・定理番号は未確認）。α の位相を x_0 と逆にとる理由は、Golub & Van Loan, Matrix Computations などの標準的な説明（該当箇所は未確認）。NumPy の numpy.linalg.qr は LAPACK の dgeqrf/zgeqrf（ハウスホルダー法）と dorgqr/zungqr を使う（NumPy 2.x の説明文）。複素数の場合の W|x>=α|0> は、Claude が NumPy で確かめた（2026-11-23）。 -->

**3つの方法の比較**：$s\times s$ のヒルベルト行列 $A_{jk}=\frac1{j+k-1}$（$j,k=1,\dots,s$）の列 $|\xi_1\rangle,\dots,|\xi_s\rangle$ を、3つの方法で直交化します（$n=s$ です）。どの方法でも、求めた $s$ 本のベクトル（ハウスホルダー法では $Q$ の列 $|e_1\rangle,\dots,|e_s\rangle$）を、この表では $|u_1\rangle,\dots,|u_s\rangle$ と書きます。

表の「ずれ」の列は、求めたベクトルどうしの内積 $\langle u_i|u_j\rangle$ と $\delta_{ij}$ の差の絶対値の最大 $\max_{i,j=1,\dots,s}\big|\langle u_i|u_j\rangle-\delta_{ij}\big|$ で、$0$ に近いほど正規直交です。

「比の最小値」の列は、正確に直交化したときの比 $\sqrt{\langle y|y\rangle}/\sqrt{\langle x|x\rangle}$ を、$|\xi_1\rangle$ を規格化した1本を初めの組とし、$|\xi_2\rangle,\dots,|\xi_s\rangle$ を $|x\rangle$ にした回について比べた最小値で、小さいほど一次従属に近い組です。ハウスホルダーは、NumPy の `numpy.linalg.qr` で計算しました。

| $s$ | 比の最小値 | ずれ（古典） | ずれ（修正） | ずれ（ハウスホルダー） |
|---|---|---|---|---|
| 6 | $1.3\times10^{-6}$ | $2.0\times10^{-4}$ | $1.8\times10^{-10}$ | $3.3\times10^{-16}$ |
| 8 | $3.1\times10^{-9}$ | $1.0$ | $4.4\times10^{-7}$ | $4.4\times10^{-16}$ |
| 10 | $6.8\times10^{-12}$ | $1.0$ | $1.8\times10^{-4}$ | $4.4\times10^{-16}$ |
| 12 | $1.5\times10^{-14}$ | $1.0$ | $2.2\times10^{-1}$ | $4.4\times10^{-16}$ |

**数値の読み方**　表の「ずれ」は浮動小数点で計算した例です。もとのベクトルとほぼ等しい射影を引き、残った短いベクトルを規格化すると、丸め誤差も拡大します。内積の加算順序が違うだけでも影響が出ます。たとえば $s=12$ の修正法では、同じ NumPy 2.5.3 でも、OpenBLAS の同じ版でスレッド数を1に固定し、内積などを計算する関数の実装を切り替えると $2.2\times10^{-1}$ と $5.6\times10^{-2}$ が得られました。再現する際には、ずれの大きさが $s$ とともにどう変わるかを三つの方法で比べてください。

ずれを計算したコードは、次のとおりです（NumPy 2.5.3。コードの添字は $0$ から数えるので、`A[j, k]` が $A_{j+1,k+1}$ です）。

コードの `gram_schmidt` は、組が空のときも同じループで回しますが、そのときは $|y\rangle=|x\rangle$ を規格化するだけで、$|\xi_1\rangle$ を規格化して初めの組にすることと同じです。比の最小値は、SymPy で、比の2乗を有理数のまま正確に計算し、平方根をとりました。

```python
import numpy as np

def gram_schmidt(X, modified=False):
    """X の列を順に直交化する。modified=True で修正グラム・シュミット法"""
    U = []
    for x in X.T:
        y = x.copy()
        for u in U:
            c = np.vdot(u, y if modified else x)  # 内積 <u|y> または <u|x>
            y = y - c * u
        U.append(y / np.linalg.norm(y))
    return np.array(U).T

for s in [6, 8, 10, 12]:
    A = np.array([[1 / (j + k + 1) for k in range(s)] for j in range(s)])
    for name, Q in [("古典", gram_schmidt(A)),
                    ("修正", gram_schmidt(A, modified=True)),
                    ("ハウスホルダー", np.linalg.qr(A)[0])]:
        print(s, name, f"{np.abs(Q.conj().T @ Q - np.eye(s)).max():.1e}")
```

比の最小値は、$s$ が大きいほど小さく、組は一次従属に近くなります。古典では、比の最小値が $3.1\times10^{-9}$ の $s=8$ で、すでに直交性が失われています。修正では、ずれは古典より小さいものの、比の最小値が小さくなるにつれて大きくなります。ハウスホルダーでは、どの $s$ でも $\eta$ の数倍にとどまります。

<!-- 出典（比較）：古典のずれは条件数（一次従属への近さの尺度）の2乗に、修正は1乗に比例する程度であることが知られている：Björck, BIT 7 (1967) 1–21；Giraud, Langou, Rozložník, van den Eshof, Numer. Math. 101 (2005) 87–100（古典を2回くり返すと、ずれが単位丸め誤差の程度になることも示している）。ヒルベルト行列の条件数は NumPy で s=6,8,10,12 のとき 1.5e7, 1.5e10, 1.6e13, 1.8e16（Claude が 2026-11-23 に計算）。ヒルベルト行列での同様の比較：Moler, "Apologies to Gram-Schmidt", MathWorks Blogs (2016-10-27)。表の値は Claude が上のコードと SymPy（グラム行列式の比から |R_kk| を求め、列のノルムで割った）で計算（2026-11-23）。 -->

一次独立な列がまとめて与えられ、張る空間の正規直交基底を数値的に求めたい場合には、たとえば NumPy の `numpy.linalg.qr` で得られる $Q$ の列を使えます。

正規直交な組 $|u_1\rangle,\dots,|u_p\rangle$ を列に並べた行列を $A$ とし、`mode="complete"` を付けて使うと、$n\times n$ の $Q$ が返り、その列は（丸め誤差の程度を除いて）$\mathbb C^n$ の正規直交基底です。ただし、$Q$ の第1〜第 $p$ 列は、元の $|u_i\rangle$ そのものとは限りません（NumPy 2.5.3 で、入力 $(0,1)^T$ に対して、第1列は $(0,-1)^T$ でした）。

正確な計算では、$Q$ の第1〜第 $p$ 列は、元の $|u_i\rangle$ に絶対値 $1$ の数を掛けたものです。これを、$k$ についての帰納法で示します。使うのは、$Q$ がユニタリで、$R$ が上三角であることの2つだけです（`numpy.linalg.qr` の $Q$ と $R$ も、この2つを満たします）。

$A=QR$ の第 $k$ 列は、上の式で $s=p$、$|\xi_k\rangle=|u_k\rangle$ としたものです。また、$A=QR$ の両辺に $Q^\dagger$ を左から掛け、$Q^\dagger Q=I$ を使うと $Q^\dagger A=R$ なので、$R_{ik}=\langle e_i|u_k\rangle$ です。

$k=1$ では、$|u_1\rangle=R_{11}|e_1\rangle$ です。右辺のノルムの2乗は $\big(R_{11}^\ast\langle e_1|\big)\big(R_{11}|e_1\rangle\big)=|R_{11}|^2$ で、左辺のノルムは $1$ なので、$|R_{11}|=1$ です。

$k-1$ 本目まで、$|u_i\rangle=R_{ii}|e_i\rangle$、$|R_{ii}|=1$ が成り立つとします。$i<k$ では、$|e_i\rangle=|u_i\rangle/R_{ii}$ を $R_{ik}=\langle e_i|u_k\rangle$ に入れると、$\langle u_i|u_k\rangle=0$ から $R_{ik}=0$ です。したがって、和は $i=k$ の項だけで $|u_k\rangle=R_{kk}|e_k\rangle$ になり、ノルムを比べて $|R_{kk}|=1$ です。$k=1,\dots,p$ について、次の式が成り立ちます。

$$
|e_k\rangle=\frac{1}{R_{kk}}\,|u_k\rangle,\qquad|R_{kk}|=1\qquad(k=1,\dots,p)
$$

正確な計算では、$Q$ の第1〜第 $p$ 列を $|u_1\rangle,\dots,|u_p\rangle$ に置き換えても、残りの列との内積は、絶対値 $1$ の数が掛かるだけで $0$ のままです。

計算機では、返る $Q$ と $R$ は、$Q^\dagger Q=I$ と $|e_k\rangle=|u_k\rangle/R_{kk}$ を、丸め誤差の程度でしか満たしません。また、元の組自体が丸めで正規直交からずれていれば（「直交からのずれ」の例の $|u_1\rangle,|u_2\rangle$ のように）、置き換えると、そのずれも基底に入ります。

そこで、元の組をそのまま含む基底が要るときは、$Q$ の第1〜第 $p$ 列を $|u_1\rangle,\dots,|u_p\rangle$ に置き換えたあとの行列の第 $i$ 列を $|\tilde e_i\rangle$（$i=1,\dots,n$。$i\le p$ では $|u_i\rangle$、$i>p$ では $|e_i\rangle$）と書き、$n$ 本のすべてで、正規直交性を確かめます。

$$
\max_{i,j=1,\dots,n}\big|\langle\tilde e_i|\tilde e_j\rangle-\delta_{ij}\big|
$$

この値が、計算の目的で許せる大きさ以下であることを確かめてから使います。

また、入力のベクトルが一次従属かもしれず、`numpy.linalg.qr` を使わずに、自分で1回の操作をくり返すとき（たとえば、ベクトルを1本ずつ受け取って組に加えるとき）は、$|y\rangle=0$ の判定に、上のノルムの比としきい値 $\tau$ を使います。

<a id="A-5-3-8"></a>

#### A-5-3-8. 像と直交補空間、ユニタリの構成

**像**：$n'$ を正の整数とし、$\mathbb C^{n'}$ のベクトルを $\mathbb C^n$ のベクトルに写す写像 $L$ を考えます。$L$ が、任意の $|v\rangle,|w\rangle\in\mathbb C^{n'}$ と $a,b\in\mathbb C$ について次の式を満たすとき、$L$ を**線形写像**と呼びます。

$$
L\big(a|v\rangle+b|w\rangle\big)=aL|v\rangle+bL|w\rangle
$$

線形写像 $L$ で、$\mathbb C^{n'}$ のすべてのベクトルを写したベクトルの全体を、$L$ の**像**と呼び、$\operatorname{im}L$ と書きます（im は、英語で像を意味する image の略です）。

$$
\operatorname{im}L:=\big\{L|v\rangle\ \big|\ |v\rangle\in\mathbb C^{n'}\big\}
$$

要素は $L|v\rangle$、条件は $|v\rangle\in\mathbb C^{n'}$ です。要素は $\mathbb C^n$ のベクトルなので、像は $\mathbb C^n$ の部分集合です。

像は、部分空間です。条件 (1) と条件 (2) を確かめます。

条件 (1)：線形性の式で $a=b=0$ とします。左辺の $0|v\rangle+0|w\rangle$ は $\mathbb C^{n'}$ の零ベクトルで、右辺は $\mathbb C^n$ の零ベクトルです。

$$
L\,0=L\big(0|v\rangle+0|w\rangle\big)=0\,L|v\rangle+0\,L|w\rangle=0
$$

$\mathbb C^n$ の零ベクトルは、$\mathbb C^{n'}$ の零ベクトルを写したベクトルなので、像に属します。

条件 (2)：像の任意の2つのベクトルは、ある $|v\rangle,|w\rangle\in\mathbb C^{n'}$ を写した $L|v\rangle$、$L|w\rangle$ です。その線形結合は、線形性の式を右辺から左辺に読むと、$\mathbb C^{n'}$ のベクトル $a|v\rangle+b|w\rangle$ を写したベクトルなので、像に属します。

$$
aL|v\rangle+bL|w\rangle=L\big(a|v\rangle+b|w\rangle\big)\in\operatorname{im}L
$$

したがって、像は部分空間です。像が部分空間であることは、第2で、$V$ の像を部分空間として扱うときに使います。

**直交補空間**：部分空間 $S\subseteq\mathbb C^n$ のすべてのベクトルと直交するベクトルの全体を、$S$ の**直交補空間**と呼び、$S^\perp$ と書きます。

$$
S^\perp:=\big\{|w\rangle\ \big|\ |w\rangle\in\mathbb C^n\land\forall|s\rangle\ \big(|s\rangle\in S\Longrightarrow\langle s|w\rangle=0\big)\big\}
$$

要素は $|w\rangle$、条件は「$|w\rangle\in\mathbb C^n$」と「$S$ のすべての $|s\rangle$ について $\langle s|w\rangle=0$」の両方が成り立つことです。条件の前半から、$S^\perp$ は $\mathbb C^n$ の部分集合です。

$S^\perp$ は、部分空間です。条件 (1) と条件 (2) を確かめます。

条件 (1)：零ベクトルは、$S$ のどの $|s\rangle$ とも内積が $\langle s|0\rangle=0$ なので、$S^\perp$ に属します。

条件 (2)：$|w\rangle,|w'\rangle\in S^\perp$ と $a,b\in\mathbb C$ を取ります。$S$ の任意の $|s\rangle$ との内積を、内積のケットについての線形性で分けると、$\langle s|w\rangle=\langle s|w'\rangle=0$ から $0$ です。

$$
\langle s|\big(a|w\rangle+b|w'\rangle\big)=a\langle s|w\rangle+b\langle s|w'\rangle=0
$$

したがって、$a|w\rangle+b|w'\rangle$ も $S^\perp$ に属し、$S^\perp$ は部分空間です。次の項目で、性質 (b) の「加えたベクトル」が、この $S^\perp$ の正規直交基底であることを示します。

**直交補空間の正規直交基底と次元**：$S$ の正規直交基底 $|u_1\rangle,\dots,|u_p\rangle$ を、性質 (a) で、$\mathbb C^n$ の正規直交基底 $|u_1\rangle,\dots,|u_n\rangle$ に広げます。このとき、加えた $|u_{p+1}\rangle,\dots,|u_n\rangle$ が $S^\perp$ の正規直交基底であること（性質 (b)）を示します。加えるベクトルがある $p<n$ の場合を先に示し、加えるベクトルがない $p=n$ の場合は、そのあとで扱います。加えたベクトルどうしが正規直交であることは、広げた組が正規直交なので、成り立っています。残るのは、加えたベクトルが張る空間が $S^\perp$ に等しいことです。張る空間が等しいことの定義から、次の2つを示します。

(i) 加えたベクトルと、その線形結合は、すべて $S^\perp$ に属します。まず、加えた $|u_i\rangle$（$i=p+1,\dots,n$）を1つ取ります。$|u_i\rangle$ は $\mathbb C^n$ のベクトルです。$|u_1\rangle,\dots,|u_p\rangle$ が張る空間は $S$ に等しいので、$S$ の任意のベクトルは、係数 $c_1,\dots,c_p$ を使って $|s\rangle=\sum_{j=1}^pc_j|u_j\rangle$ と書けます。ブラ $\langle s|=\sum_jc_j^\ast\langle u_j|$ を使い、広げた組の正規直交性から $\langle u_j|u_i\rangle=0$（$j\le p<i$）なので、次のとおりです。

$$
\langle s|u_i\rangle=\sum_{j=1}^pc_j^\ast\,\langle u_j|u_i\rangle=0\qquad(i=p+1,\dots,n)
$$

したがって、$|u_i\rangle\in S^\perp$ です。$S^\perp$ は部分空間なので、条件 (2) をくり返し使うと、加えたベクトルの線形結合も $S^\perp$ に属します。

(ii) $S^\perp$ のすべてのベクトルは、加えたベクトルの線形結合で書けます。$|w\rangle\in S^\perp$ を取ります。広げた組 $|u_1\rangle,\dots,|u_n\rangle$ が張る空間は $\mathbb C^n$ に等しいので、$|w\rangle=\sum_{i=1}^nc_i|u_i\rangle$ と書けます。$k$ を $1,\dots,n$ のどれか1つに決めて $\langle u_k|$ を両辺に左から掛けると、内積の線形性で和の各項に分かれ、正規直交性から $i=k$ の項だけが残り、$c_k=\langle u_k|w\rangle$ です。この式は $k=1,\dots,n$ のどれでも成り立つので、$k$ を $i$ に付け替えた $c_i=\langle u_i|w\rangle$ を、展開に代入します。

$$
|w\rangle=\sum_{i=1}^n\langle u_i|w\rangle\,|u_i\rangle
$$

$i\le p$ の $|u_i\rangle$ は $S$ に属するので、$S^\perp$ の定義から $\langle u_i|w\rangle=0$ で、その項は消えます。

$$
|w\rangle=\sum_{i=p+1}^n\langle u_i|w\rangle\,|u_i\rangle
$$

右辺は、加えたベクトルの線形結合です。

(i) と (ii) から、$|u_{p+1}\rangle,\dots,|u_n\rangle$ が張る空間は $S^\perp$ に等しく、組は正規直交なので、$S^\perp$ の正規直交基底です。本数は $n-p$ なので、$S^\perp$ の次元は $n-p$ です。グラム・シュミットの数値例では、$S=\operatorname{span}\{|u_1\rangle\}$（次元 $1$）の直交補空間の正規直交基底は、加えた $|u_2\rangle=\frac1{\sqrt2}(1,-1)^T$ の1本で、次元は $2-1=1$ です。

$p=n$ のときは、加えるベクトルはなく、広げた組は初めの組 $|u_1\rangle,\dots,|u_n\rangle$ のままです。$|w\rangle\in S^\perp$ を取ります。(ii) と同じく、$|w\rangle=\sum_{i=1}^n\langle u_i|w\rangle\,|u_i\rangle$ と展開すると、どの $i$ でも $|u_i\rangle$ は $S$ に属するので、$S^\perp$ の定義から $\langle u_i|w\rangle=0$ です。すべての項が消えるので、$|w\rangle=0$ です。零ベクトルは部分空間 $S^\perp$ に属するので、$S^\perp=\{0\}$ です。

そこで、$0$ 本の組も正規直交な組とみなし、それが張る空間を $\{0\}$、$\{0\}$ の次元を $0$ と約束します。この約束で、$p=n$ のときも、加えたベクトル（$0$ 本）が張る空間は $S^\perp=\{0\}$ に等しく、加えたベクトルは $S^\perp$ の正規直交基底で、$S^\perp$ の次元は $n-p=0$ です。これで、性質 (b) を示しました。第1〜第3で使う概念と、性質 (a)・(b) が、これでそろいました。

ここから、第1〜第3を順に示します。目標は、すべての $|v\rangle\in\mathcal H$ で次の式を満たすユニタリ演算子 $U$ を作ることです。

$$
U\big(|v\rangle\otimes|0_E\rangle\big)=V|v\rangle\qquad(\text{A-65：再掲})
$$

$V$ の定義 (A-63) と、$V$ が内積を保つこと (A-64) を、再掲します。

$$
V|v\rangle:=\sum_{m,\alpha}\big(K_{m\alpha}|v\rangle\big)\otimes|m\alpha\rangle_E\qquad(\text{A-63：再掲})
$$

$$
\langle Vv|Vw\rangle=\langle v|w\rangle\qquad(\text{A-64：再掲})
$$

- $\mathcal H=\mathbb C^d$：系の空間。$|k\rangle$（$k=0,\dots,d-1$）は、その計算基底です。
- $\mathcal H_E=\mathbb C^r$：環境の空間。$|0_E\rangle$ は規格化された環境の状態、$\{|m\alpha\rangle_E\}$ は正規直交基底です。

手順は、次の3段です。第1に、$|k\rangle\otimes|0_E\rangle$ の組と、その行き先 $V|k\rangle$ の組が、どちらも正規直交な $d$ 個のベクトルであることを示します。第2に、2つの組を、それぞれ $\mathbb C^{dr}$ の正規直交基底に広げます。第3に、広げた2つの基底のベクトルを1つずつ対応させて $U$ を作り、$U$ がユニタリで (A-65) を満たすことを確かめます。

使う式として、テンソル積どうしの内積の式 (IV-2) と、付録A-1 節の事実1（スカラーと和を、テンソル積の外に出せること）を、再掲します。

$$
\big(\langle a|\langle b|\big)\big(|c\rangle|d\rangle\big)=\langle a|c\rangle\,\langle b|d\rangle\qquad(\text{IV-2：再掲})
$$

$$
(c|u\rangle)\otimes|v\rangle=c\,\big(|u\rangle\otimes|v\rangle\big)=|u\rangle\otimes(c|v\rangle),\qquad(|u_1\rangle+|u_2\rangle)\otimes|v\rangle=|u_1\rangle\otimes|v\rangle+|u_2\rangle\otimes|v\rangle\qquad(\text{事実1：再掲})
$$

第1に、$|v\rangle\otimes|0_E\rangle$（$|v\rangle\in\mathcal H$）の全体を $\mathcal H\otimes|0_E\rangle$ と書き、これが $\mathcal H\otimes\mathcal H_E=\mathbb C^{dr}$ の部分空間であることを確かめます。要素はどれも $\mathbb C^{dr}$ のベクトルなので、$\mathcal H\otimes|0_E\rangle$ は $\mathbb C^{dr}$ の部分集合です。

条件 (1)：$\mathcal H$ の零ベクトルは、$\mathcal H$ の任意のベクトル $|v\rangle$ を $0$ 倍した $0|v\rangle$ です。事実1 の前半で $c=0$ とすると、$\big(0|v\rangle\big)\otimes|0_E\rangle=0\,\big(|v\rangle\otimes|0_E\rangle\big)$ は $\mathbb C^{dr}$ の零ベクトルです。したがって、$\mathbb C^{dr}$ の零ベクトルは、$\mathcal H$ の零ベクトルと $|0_E\rangle$ のテンソル積で、$\mathcal H\otimes|0_E\rangle$ に属します。

条件 (2)：2つの要素の線形結合で、事実1 の前半でスカラーをテンソル積の内側に入れ、後半で和をまとめます。

$$
a\big(|v\rangle\otimes|0_E\rangle\big)+b\big(|w\rangle\otimes|0_E\rangle\big)=\big(a|v\rangle\big)\otimes|0_E\rangle+\big(b|w\rangle\big)\otimes|0_E\rangle=\big(a|v\rangle+b|w\rangle\big)\otimes|0_E\rangle
$$

右辺は、$\mathcal H$ のベクトル $a|v\rangle+b|w\rangle$ と $|0_E\rangle$ のテンソル積なので、$\mathcal H\otimes|0_E\rangle$ に属します。したがって、$\mathcal H\otimes|0_E\rangle$ は部分空間です。

次に、$d$ 個のベクトル $|k\rangle\otimes|0_E\rangle$ が、$\mathcal H\otimes|0_E\rangle$ の正規直交基底であることを示します。正規直交性は、(IV-2) と、$|0_E\rangle$ が規格化されていること（$\langle0_E|0_E\rangle=1$）から出ます。

$$
\big(\langle k|\langle0_E|\big)\big(|k'\rangle|0_E\rangle\big)=\langle k|k'\rangle\,\langle0_E|0_E\rangle=\delta_{kk'}
$$

$|k\rangle\otimes|0_E\rangle$ の組が張る空間が $\mathcal H\otimes|0_E\rangle$ に等しいことを示します。要素 $|v\rangle\otimes|0_E\rangle$ に $|v\rangle=\sum_kv_k|k\rangle$ を入れ、事実1 の後半で和を、前半でスカラーを外に出すと、$|k\rangle\otimes|0_E\rangle$ の線形結合です。

$$
|v\rangle\otimes|0_E\rangle=\sum_{k=0}^{d-1}v_k\,|k\rangle\otimes|0_E\rangle
$$

逆に、$|k\rangle\otimes|0_E\rangle$ の線形結合は、この式を右辺から左辺に読むと、$\mathcal H$ のベクトル $\sum_kv_k|k\rangle$ と $|0_E\rangle$ のテンソル積なので、$\mathcal H\otimes|0_E\rangle$ に属します。したがって、$\{|k\rangle\otimes|0_E\rangle\}_{k=0}^{d-1}$ は $\mathcal H\otimes|0_E\rangle$ の正規直交基底で、次元は $d$ です。

最後に、行き先の $V|k\rangle$（$k=0,\dots,d-1$）も正規直交であることを示します。(A-64) で $|v\rangle=|k\rangle$、$|w\rangle=|k'\rangle$ とし、計算基底の正規直交性を使います。

$$
\langle Vk|Vk'\rangle=\langle k|k'\rangle=\delta_{kk'}
$$

これで、第1（$|k\rangle\otimes|0_E\rangle$ の組と $V|k\rangle$ の組が、どちらも正規直交な $d$ 個のベクトルであること）を示しました。

第2に、2つの組を、それぞれ $\mathbb C^{dr}$ の正規直交基底に広げます。$|k\rangle\otimes|0_E\rangle$ の組は、第1のとおり、部分空間 $\mathcal H\otimes|0_E\rangle$ の正規直交基底です。$V|k\rangle$ の組も、ある部分空間の正規直交基底であることを示します。その部分空間は、$V$ の像 $\operatorname{im}V$ です。

$V$ は線形写像です。(A-63) の右辺の各項で、$K_{m\alpha}|v\rangle$ は $|v\rangle$ について線形で、事実1 から、$|m\alpha\rangle_E$ とのテンソル積も、スカラー倍と和を保つからです。線形写像の像は部分空間なので（「像」の項目で、$L=V$、$n'=d$、$n=dr$）、$\operatorname{im}V$ は $\mathbb C^{dr}$ の部分空間です。

$V|k\rangle$ の組が張る空間が $\operatorname{im}V$ に等しいことを示します。$\operatorname{im}V$ のベクトル $V|v\rangle$ に $|v\rangle=\sum_kv_k|k\rangle$ を入れ、$V$ の線形性を使うと、$V|k\rangle$ の線形結合です。

$$
V|v\rangle=\sum_{k=0}^{d-1}v_k\,V|k\rangle
$$

逆に、$V|k\rangle$ の線形結合は、この式を右辺から左辺に読むと、$\mathcal H$ のベクトル $\sum_kv_k|k\rangle$ を $V$ で写したベクトルなので、$\operatorname{im}V$ に属します。$V|k\rangle$ は、第1のとおり正規直交なので、$\{V|k\rangle\}_{k=0}^{d-1}$ は $\operatorname{im}V$ の正規直交基底で、次元は $d$ です。

$\mathcal H\otimes|0_E\rangle$ と $\operatorname{im}V$ は、どちらも $\mathbb C^{dr}$ の次元 $d$ の部分空間です。性質 (a) で、それぞれの正規直交基底に、ベクトルを $dr-d$ 個ずつ加えて、$\mathbb C^{dr}$ の正規直交基底に広げます。$|k\rangle\otimes|0_E\rangle$ の組に加えたベクトルを $|a_1\rangle,\dots,|a_{dr-d}\rangle$、$V|k\rangle$ の組に加えたベクトルを $|b_1\rangle,\dots,|b_{dr-d}\rangle$ と書きます。性質 (b) から、$|a_j\rangle$ は $\mathcal H\otimes|0_E\rangle$ の直交補空間の、$|b_j\rangle$ は $\operatorname{im}V$ の直交補空間の、正規直交基底です。

$r=1$ のときは、$dr-d=0$ で、加えるベクトルはありません。性質 (b) の $p=n$ の場合で、2つの直交補空間は、どちらも $\{0\}$ です。このとき、以下の $j$ についての和は、足す項がないので $0$ とします。

これで、第2（2つの組を、それぞれ $\mathbb C^{dr}$ の正規直交基底に広げること）を示しました。広げた基底は、$|k\rangle\otimes|0_E\rangle$ と $|a_j\rangle$ を合わせた組と、$V|k\rangle$ と $|b_j\rangle$ を合わせた組です。

第3に、広げた2つの正規直交基底のベクトルを1つずつ対応させて、$U$ を作ります。$|k\rangle\otimes|0_E\rangle$ を $V|k\rangle$ に、$|a_j\rangle$ を $|b_j\rangle$ に移す行列を、ケットとブラの積の和で定めます。この作り方を、誤差のある $Z$ 測定に当てはめた数値例は、このあとの「例での確かめ」で計算します。

$$
U:=\sum_{k=0}^{d-1}\big(V|k\rangle\big)\big(\langle k|\otimes\langle0_E|\big)+\sum_{j=1}^{dr-d}|b_j\rangle\langle a_j|
$$

$U$ が、決めたとおりに移すことを確かめます。$k'$ を $0,\dots,d-1$ のどれか1つに決め、$|k'\rangle\otimes|0_E\rangle$ に $U$ を掛けます。$U$ の定義の和の添字 $k$ と区別するために、プライムを付けています。$U$ を掛けると、第1項の和では、第1で示した正規直交性から、内積は $\delta_{kk'}$ です。第2項の和では、$|a_j\rangle$ と $|k'\rangle\otimes|0_E\rangle$ は、広げた正規直交基底の別々のベクトルなので、内積は $0$ です。

$$
U\big(|k'\rangle\otimes|0_E\rangle\big)=\sum_{k=0}^{d-1}V|k\rangle\,\big(\langle k|\langle0_E|\big)\big(|k'\rangle|0_E\rangle\big)+\sum_{j=1}^{dr-d}|b_j\rangle\,\langle a_j|\big(|k'\rangle|0_E\rangle\big)=V|k'\rangle
$$

$r\ge2$ のときは、同じように、$j'$ を $1,\dots,dr-d$ のどれか1つに決め、$|a_{j'}\rangle$ に $U$ を掛けると、第1項の和の内積は、別々の基底ベクトルどうしなので $0$ で、第2項の和は、$\langle a_j|a_{j'}\rangle=\delta_{jj'}$ から $j=j'$ の項だけが残ります（$r=1$ のときは、$|a_{j'}\rangle$ がないので、この確かめは要りません）。

$$
U|a_{j'}\rangle=\sum_{k=0}^{d-1}V|k\rangle\,\big(\langle k|\langle0_E|\big)|a_{j'}\rangle+\sum_{j=1}^{dr-d}|b_j\rangle\,\langle a_j|a_{j'}\rangle=|b_{j'}\rangle
$$

$U$ がユニタリであることを示します。広げた2つの基底に、添字を $i=1,\dots,dr$ とそろえて付け、$|k\rangle\otimes|0_E\rangle$ と $|a_j\rangle$ の組を $\{|f_i\rangle\}$、$V|k\rangle$ と $|b_j\rangle$ の組を $\{|g_i\rangle\}$ と書きます。上の2つの式から、$U|f_i\rangle=|g_i\rangle$ です。ブラ $\langle Uf_i|$ は、(P1) から $\langle f_i|U^\dagger$ です。

$$
(ST)^\dagger=T^\dagger S^\dagger\qquad(\text{P1：再掲})
$$

$i,l\in\{1,\dots,dr\}$ について、$\{|g_i\rangle\}$ は正規直交なので、次の式です（$j$ は $|a_j\rangle$ の番号に使っているので、ここでは $l$ を使います）。

$$
\langle f_i|U^\dagger U|f_l\rangle=\langle Uf_i|Uf_l\rangle=\langle g_i|g_l\rangle=\delta_{il}
$$

$U^\dagger U|f_l\rangle$ を、正規直交基底 $\{|f_i\rangle\}$ の完全性関係で展開します。一般の正規直交基底の完全性関係 (A-55) を、再掲します。

$$
\sum_i|e_i\rangle\langle e_i|=I_n\qquad(\text{A-55：再掲})
$$

(A-55) の $\{|e_i\rangle\}$ を $\{|f_i\rangle\}$ に、$n$ を $dr$ に置き換えた $\sum_i|f_i\rangle\langle f_i|=I_{dr}$ を、$U^\dagger U|f_l\rangle$ の左に掛けます。

$$
U^\dagger U|f_l\rangle=\sum_{i=1}^{dr}|f_i\rangle\langle f_i|U^\dagger U|f_l\rangle=\sum_{i=1}^{dr}|f_i\rangle\,\delta_{il}=|f_l\rangle
$$

$\{|f_i\rangle\}$ が張る空間は $\mathbb C^{dr}$ に等しいので、任意の $|z\rangle\in\mathbb C^{dr}$ は $|z\rangle=\sum_lz_l|f_l\rangle$ と書け、線形性から $U^\dagger U|z\rangle=\sum_lz_l|f_l\rangle=|z\rangle$ です。$|z\rangle$ に計算基底の各ベクトルを入れると、$U^\dagger U$ の各列は $I_{dr}$ の同じ列と等しいので、$U^\dagger U=I_{dr}$ で、$U$ はユニタリです。

(A-65) を確かめます。$|v\rangle=\sum_kv_k|k\rangle$ を入れ、事実1 で和とスカラーをテンソル積の外に出し、$U$ の線形性を使います。そのあと、$U\big(|k\rangle\otimes|0_E\rangle\big)=V|k\rangle$ と $V$ の線形性を使います。

$$
U\big(|v\rangle\otimes|0_E\rangle\big)=\sum_{k=0}^{d-1}v_k\,U\big(|k\rangle\otimes|0_E\rangle\big)=\sum_{k=0}^{d-1}v_k\,V|k\rangle=V|v\rangle
$$

これで、第3（$U$ を作り、$U$ がユニタリで (A-65) を満たすこと）を示しました。

残りは、この $U$ から、$K_{m\alpha}$ が (A-46) の形で作れることです。写像 (A-47) を、再掲します。

$$
I\otimes|0_E\rangle:\ |v\rangle\mapsto|v\rangle\otimes|0_E\rangle,\qquad I\otimes\langle m\alpha|_E:\ |v\rangle\otimes|e\rangle\mapsto\langle m\alpha|e\rangle\,|v\rangle\qquad(\text{A-47：再掲})
$$

結果の組 $(m,\alpha)$ を1つ決め、(A-65) の右辺 $V|v\rangle$ に、$I\otimes\langle m\alpha|_E$ を作用させます。(A-63) の和の添字は、決めた $(m,\alpha)$ と区別して $(m',\alpha')$ と書き直し、和の各項に作用させて、(A-47) の $I\otimes\langle m\alpha|_E$ の写像を使います。

$$
\big(I\otimes\langle m\alpha|_E\big)V|v\rangle=\sum_{m',\alpha'}\big(I\otimes\langle m\alpha|_E\big)\Big(\big(K_{m'\alpha'}|v\rangle\big)\otimes|m'\alpha'\rangle_E\Big)=\sum_{m',\alpha'}\langle m\alpha|m'\alpha'\rangle_E\,K_{m'\alpha'}|v\rangle
$$

環境の基底は正規直交（$\langle m\alpha|m'\alpha'\rangle_E=\delta_{mm'}\delta_{\alpha\alpha'}$）なので、$(m',\alpha')=(m,\alpha)$ の項だけが残ります。

$$
\big(I\otimes\langle m\alpha|_E\big)V|v\rangle=K_{m\alpha}|v\rangle
$$

(A-65) の左辺 $U\big(|v\rangle\otimes|0_E\rangle\big)$ にも、$I\otimes\langle m\alpha|_E$ を作用させます。(A-47) の前半から $|v\rangle\otimes|0_E\rangle=\big(I\otimes|0_E\rangle\big)|v\rangle$ と書け、(A-65) から、右辺の結果と等しくなります。

$$
\big(I\otimes\langle m\alpha|_E\big)\,U\,\big(I\otimes|0_E\rangle\big)|v\rangle=K_{m\alpha}|v\rangle
$$

両辺は、$d\times d$ の行列を $|v\rangle$ に掛けた形で、すべての $|v\rangle\in\mathcal H$ で等しいです。$|v\rangle$ に計算基底 $|k\rangle$ を入れると、両辺の行列の第 $k+1$ 列が等しいので、行列として等しくなります。

$$
K_{m\alpha}=\big(I\otimes\langle m\alpha|_E\big)\,U\,\big(I\otimes|0_E\rangle\big)
$$

右辺は (A-46) の形なので、$K_{m\alpha}$ は、選んだ環境と $U$ から、(A-46) の形で作れます。これで、主張 5（組 $\{K_{m\alpha}\}$ が完全性の条件 (A-52) を満たすことと、逆に、完全性の条件を満たす任意の組が、ある環境と $U$ から作れること）が示せました。

<a id="A-5-3-9"></a>

#### A-5-3-9. E6　混合入力と量子チャネル

*(E6) アンサンブル*：状態が $\rho=\sum_jp_j|\psi_j\rangle\langle\psi_j|$ のときを考えます。主張 2・3 の (A-49)・(A-50) を、再掲します。

$$
P(m)=\sum_\alpha\big\|K_{m\alpha}\Phi\big\|^2\qquad(\text{A-49：再掲})
$$

$$
\rho_m=\frac{\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger}{P(m)}\qquad(\text{A-50：再掲})
$$

各 $|\psi_j\rangle$ について、(A-49) の $|\Phi\rangle$ を $|\psi_j\rangle$ に、(A-50) の $\rho=|\Phi\rangle\langle\Phi|$ を $|\psi_j\rangle\langle\psi_j|$ に置き換え、結果 $m$ の確率を $P_j(m)$、結果 $m$ のあとの状態の分子（規格化前の系の状態）を $N_j(m)$ と書きます。結果 $m$ のあとの状態は $N_j(m)/P_j(m)$ です（$P_j(m)>0$ のとき）。

$$
P_j(m)=\sum_\alpha\big\|K_{m\alpha}\psi_j\big\|^2,\qquad N_j(m)=\sum_\alpha K_{m\alpha}|\psi_j\rangle\langle\psi_j|K_{m\alpha}^\dagger
$$

前提の全確率の法則（結果 $m$ の確率は、各 $|\psi_j\rangle$ で結果 $m$ が出る確率の、重み $p_j$ による平均）から、結果 $m$ の確率は次の式です。

$$
P(m)=\sum_jp_jP_j(m)
$$

$P(m)$ をトレースで書きます。付録A-5-1 の (A-42) を、再掲します。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\sum_jp_j\,\|K_m\psi_j\|^2\qquad(\text{A-42：再掲})
$$

(A-42) の導出（付録A-5-1 の (T3)）は、$K_m$ が (A-6) を満たすことを使わないので、$K_m$ を $K_{m\alpha}$ に置き換えても成り立ちます。

$$
\operatorname{tr}\big(K_{m\alpha}\rho K_{m\alpha}^\dagger\big)=\sum_jp_j\,\|K_{m\alpha}\psi_j\|^2
$$

$\alpha$ で足します。左辺は、トレースの線形性（付録A-5-1）で、和をトレースの中に入れます。右辺は、$j$ と $\alpha$ の和の順序を入れ替えると、$\alpha$ の和が $P_j(m)$ になり、全確率の法則の式の右辺と同じです。

$$
\operatorname{tr}\Big(\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger\Big)=\sum_jp_j\sum_\alpha\|K_{m\alpha}\psi_j\|^2=\sum_jp_jP_j(m)=P(m)
$$

測定後の状態の分子を求めるために、$N_j(m)$ を重み $p_j$ で足した行列を作ります。$N_j(m)$ を代入し、行列の積の分配法則で、$\sum_j$ を $K_{m\alpha}$ と $K_{m\alpha}^\dagger$ の間に入れます。

$$
\sum_jp_jN_j(m)=\sum_\alpha K_{m\alpha}\Big(\sum_jp_j|\psi_j\rangle\langle\psi_j|\Big)K_{m\alpha}^\dagger=\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger
$$

測定後の状態を求めます。$P(m)>0$ とします。$P_j(m)=0$ の $j$ では、$|\psi_j\rangle$ の測定後の状態 $N_j(m)/P_j(m)$ が定まらないので、重みづけから除きます。前提の条件付き確率（$p_j$ と「$|\psi_j\rangle$ で結果 $m$ が出る確率」の積を、結果 $m$ の確率で割ったもの）から、結果 $m$ が出たという条件のもとで状態が $|\psi_j\rangle$ だった確率は $p_jP_j(m)/P(m)$ で、$|\psi_j\rangle$ の測定後の状態は $N_j(m)/P_j(m)$（(A-50)）です。条件付き確率で重みづけて足すと、$P_j(m)$ が約分されます。

$$
\sum_{j:\,P_j(m)>0}\frac{p_jP_j(m)}{P(m)}\cdot\frac{N_j(m)}{P_j(m)}=\frac{1}{P(m)}\sum_{j:\,P_j(m)>0}p_jN_j(m)
$$

$P_j(m)=0$ の $j$ では、$P_j(m)=\sum_\alpha\|K_{m\alpha}\psi_j\|^2=0$ です。$0$ 以上の数の和が $0$ なので、各 $\alpha$ で $\|K_{m\alpha}\psi_j\|^2=0$、つまり $K_{m\alpha}|\psi_j\rangle=0$ で、$N_j(m)=0$ です。$P_j(m)=0$ の項を和に加えても変わらないので、和はすべての $j$ の和 $\sum_jp_jN_j(m)=\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger$ に等しく、測定後の状態 $\rho_m$ は、$\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger$ を $P(m)$ で割ったものです。確率と合わせ、主張 4 の $E_m$ を並べます。主張 4 の (A-51) を、再掲します。

$$
E_m:=\sum_\alpha K_{m\alpha}^\dagger K_{m\alpha},\qquad P(m)=\langle\Phi|E_m|\Phi\rangle\qquad(\text{A-51：再掲})
$$

確率、測定後の状態、$E_m$ を並べると、次のとおりです。

$$
P(m)=\operatorname{tr}\Big(\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger\Big),\qquad\rho_m=\frac{\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger}{P(m)},\qquad E_m=\sum_\alpha K_{m\alpha}^\dagger K_{m\alpha}
$$

これで、主張 6（アンサンブルでの確率と測定後の状態が (A-53) になること）が示せました。

(A-53) が、これまでの測定の式を含むことを確かめます。測定演算子の完全性の条件 (A-6) を、再掲します。

$$
\sum_mK_m^\dagger K_m=I\qquad(\text{A-6：再掲})
$$

各 $m$ に $\alpha$ が1つの場合（$K_m:=K_{m\alpha}$）は、完全性の条件は (A-6) で、(A-53) は、1つの測定演算子 $K_m$ による測定を、密度行列で書いたものです。

$$
P(m)=\operatorname{tr}\big(K_m\rho K_m^\dagger\big),\qquad\rho_m=\frac{K_m\rho K_m^\dagger}{P(m)}
$$

付録A-5-1 の (A-40)・(A-27) と、(A-7) を、再掲します。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\langle\Phi|K_m^\dagger K_m|\Phi\rangle=P(m)\qquad(\text{A-40：再掲})
$$

$$
K_m\rho K_m^\dagger=\sqrt{P(m)}\,|\Phi_m\rangle\;\sqrt{P(m)}\,\langle\Phi_m|=P(m)\,|\Phi_m\rangle\langle\Phi_m|\qquad(\text{A-27：再掲})
$$

$$
P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle,\qquad|\Phi_m\rangle=\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}\qquad(\text{A-7：再掲})
$$

測定前の状態が純粋状態 $\rho=|\Phi\rangle\langle\Phi|$ のときは、(A-40) から $P(m)=\operatorname{tr}(K_m\rho K_m^\dagger)=\|K_m\Phi\|^2$ で、(A-7) の確率と一致します。測定後の状態は、(A-27) の $K_m\rho K_m^\dagger=P(m)\,|\Phi_m\rangle\langle\Phi_m|$ を入れると、(A-7) の $|\Phi_m\rangle$ の密度行列になり、(A-7) に戻ります。

$$
\rho_m=\frac{K_m\rho K_m^\dagger}{P(m)}=\frac{P(m)\,|\Phi_m\rangle\langle\Phi_m|}{P(m)}=|\Phi_m\rangle\langle\Phi_m|
$$

**補足（ナイマルクの拡張定理）**：系に環境を付けて $U$ を掛け、環境を射影測定する手順は、系の演算子だけで書くと、完全性の条件を満たす演算子の組 $\{K_{m\alpha}\}$ による測定です（主張 5 の前半）。逆向きも成り立ちます。エルミートで固有値が $0$ 以上であることと、和が単位行列であることの2つを満たす任意の組 $\{E_m\}$（POVM）から、A-5-2 の $G_m$（$E_m$ のスペクトル分解の固有値を、その平方根に替えた行列）が作れて、$G_m$ は $G_m^\dagger G_m=E_m$ と (A-6) を満たします。主張 5 の後半（各 $m$ に経路が1つ）から、$G_m$ は、ある環境と $U$ から作れます。作った測定の $E_m$ は、主張 4 から $G_m^\dagger G_m$ で、元の $E_m$ と同じです。

したがって、任意の POVM は、系に環境を付けて $U$ を掛け、環境を射影測定する手順で実現できます。系を広げた空間の射影測定で POVM を実現できるという主張は、ナイマルクの拡張定理と呼ばれます。

**量子チャネルとトレースの保存**　有限次元の量子チャネルとは、完全正でトレースを保つ線形写像です。ここでは $\mathcal E(\rho)=\sum_mK_m\rho K_m^\dagger$ の形の写像を考えます。

完全正とは、任意の有限次元の補助系を加え、補助系には何もせず元の系だけに写像を作用させても、半正定値の行列が半正定値に移ることです。補助系を第2因子とし、その単位行列を $I$、恒等写像を $\mathrm{id}$ と書きます。全体の半正定値行列 $X$ と任意のベクトル $|v\rangle$ に対して $|w_m\rangle=(K_m^\dagger\otimes I)|v\rangle$ とおけば、

$$
\begin{aligned}
\langle v|(\mathcal E\otimes\mathrm{id})(X)|v\rangle
&=\sum_m\langle v|(K_m\otimes I)X(K_m^\dagger\otimes I)|v\rangle\\
&=\sum_m\langle w_m|X|w_m\rangle\ge0 .
\end{aligned}
$$

最初の等号は、$X$ を $|i\rangle\langle j|\otimes|a\rangle\langle b|$ の線形結合に展開し、第1因子だけに $\mathcal E$ を作用させて得られます。各項 $(K_m\otimes I)X(K_m^\dagger\otimes I)$ の随伴をとると、$X^\dagger=X$ から同じ行列に戻ります。したがって和もエルミートです。これで完全正が示せました。

残る条件はトレースの保存です。どの密度行列 $\rho$ でも $\operatorname{tr}\mathcal E(\rho)=\operatorname{tr}\rho$ が成り立つことと、完全性の条件 (A-6) $\sum_mK_m^\dagger K_m=I$ が同値であることを、両方向から示します。まず (A-43) を再掲します。

$$
\operatorname{tr}\big(K_m\rho K_m^\dagger\big)=\operatorname{tr}\big(\rho K_m^\dagger K_m\big)=\operatorname{tr}\big(K_m^\dagger K_m\,\rho\big)\qquad(\text{A-43：再掲})
$$

トレースの線形性（付録A-5-1）で和を外に出し、各項に (A-43) の左端と右端の等号を使い、和をトレースの中に戻します（(A-43) の導出 (T4) も、(A-6) を使いません）。

$$
\operatorname{tr}\Big(\sum_mK_m\rho K_m^\dagger\Big)=\sum_m\operatorname{tr}\big(K_m^\dagger K_m\rho\big)=\operatorname{tr}\Big(\Big(\sum_mK_m^\dagger K_m\Big)\rho\Big)
$$

完全性の条件が成り立てば、$\operatorname{tr}\big(\sum_mK_m\rho K_m^\dagger\big)=\operatorname{tr}\big(\big(\sum_mK_m^\dagger K_m\big)\rho\big)$ の右辺は $\operatorname{tr}(I\rho)=\operatorname{tr}\rho$ で、トレースを保ちます。

逆に、どの密度行列 $\rho$ でもトレースを保つとします。$M:=\sum_mK_m^\dagger K_m$ とおくと、同じ式の左辺は $\operatorname{tr}\rho=\operatorname{tr}(I\rho)$、右辺は $\operatorname{tr}(M\rho)$ なので、どの密度行列でも次の式です。

$$
\operatorname{tr}(M\rho)=\operatorname{tr}(I\rho)
$$

任意のエルミート行列 $A$ は、スペクトル分解 (A-12a)で次のように書けます。$\lambda_l$ は実数の固有値、$|e_l\rangle$ は規格化された固有ベクトルです。

$$
A=\sum_l\lambda_l|e_l\rangle\langle e_l|
$$

各 $|e_l\rangle\langle e_l|$ は純粋状態の密度行列なので、$\operatorname{tr}(M|e_l\rangle\langle e_l|)=\operatorname{tr}(I|e_l\rangle\langle e_l|)$ です。トレースの線形性（付録A-5-1）で、$\lambda_l$ を掛けて足します。

$$
\operatorname{tr}(MA)=\sum_l\lambda_l\operatorname{tr}\big(M|e_l\rangle\langle e_l|\big)=\sum_l\lambda_l\operatorname{tr}\big(I|e_l\rangle\langle e_l|\big)=\operatorname{tr}(IA)
$$

すべてのエルミート行列 $A$ で $\operatorname{tr}(MA)=\operatorname{tr}(IA)$ が成り立ちます。(A-20) を、再掲します。

$$
\Big[\ \operatorname{tr}(XA)=\operatorname{tr}(YA)\ \ (\forall A=A^\dagger\in\mathbb C^{d\times d})\ \Big]\ \Longrightarrow\ X=Y\qquad(\text{A-20：再掲})
$$

(A-20) で $X=M$、$Y=I$ とすると $M=I$ で、完全性の条件が成り立ちます。

**例　励起状態の緩和**　一定時間の間に $|1\rangle$ から $|0\rangle$ に移る確率を $\gamma$ とする模型を考えます。逆向きの励起を無視し、$0\le\gamma\le1$ として、次の二つの演算子を選びます。

$$
K_0=|0\rangle\langle0|+\sqrt{1-\gamma}\,|1\rangle\langle1|,\qquad
K_1=\sqrt\gamma\,|0\rangle\langle1| .
$$

$\langle0|1\rangle=0$ より $K_0^\dagger K_0=|0\rangle\langle0|+(1-\gamma)|1\rangle\langle1|$ で、$K_1^\dagger K_1=\gamma|1\rangle\langle1|$ です。和は $I$ なので、この写像はトレースを保ちます。$K_0|1\rangle=\sqrt{1-\gamma}\,|1\rangle$、$K_1|1\rangle=\sqrt\gamma\,|0\rangle$ から、

$$
\mathcal E(|1\rangle\langle1|)
=(1-\gamma)|1\rangle\langle1|+\gamma|0\rangle\langle0| .
$$

この状態を計算基底で測ると、$0$ を得る確率は $\gamma$ です。$\gamma=0$ なら励起状態のまま、$\gamma=1$ なら必ず基底状態に移ります。

**関連資料**　[緩和時間と量子ビット（Part I §4）](../05_量子力学/noise_modeling_through_mri.md#p1-4)

**例での確かめ**：(E5) の逆向きの作り方を、誤差のある $Z$ 測定の $K_0=G_0$、$K_1=G_1$（$0\le\epsilon\le1$、$d=2$）に当てはめて環境と $U$ を作り、(A-46) から $K_0,K_1$ に戻ることを確かめます。$G_0,G_1$ は、次の対角行列です。

$$
G_0=\begin{pmatrix}\sqrt{1-\epsilon}&0\\0&\sqrt\epsilon\end{pmatrix},\qquad G_1=\begin{pmatrix}\sqrt\epsilon&0\\0&\sqrt{1-\epsilon}\end{pmatrix}
$$

完全性の条件を確かめます。$G_0,G_1$ は実数の対角行列なので、$G_m^\dagger G_m$ は、対角成分を2乗した行列です。

$$
G_0^\dagger G_0+G_1^\dagger G_1=\begin{pmatrix}1-\epsilon&0\\0&\epsilon\end{pmatrix}+\begin{pmatrix}\epsilon&0\\0&1-\epsilon\end{pmatrix}=I
$$

各 $m$ に経路は1つなので、$\alpha$ を略します。(E5) では、環境の次元 $r$ は組 $(m,\alpha)$ の個数なので $r=2$ で、基底は $|m\rangle_E$（$m=0,1$）です。環境を用意するときの状態 $|0_E\rangle$ は、規格化されていればどれでもよいので、基底ベクトル $|0\rangle_E$ を選びます（結果 $m=0$ の基底ベクトルと同じベクトルですが、役割は別です）。

$V$ の定義 (A-63) を、再掲します。

$$
V|v\rangle:=\sum_{m,\alpha}\big(K_{m\alpha}|v\rangle\big)\otimes|m\alpha\rangle_E\qquad(\text{A-63：再掲})
$$

$K_0,K_1$ は対角行列なので、$K_0|0\rangle=\sqrt{1-\epsilon}\,|0\rangle$、$K_1|0\rangle=\sqrt\epsilon\,|0\rangle$、$K_0|1\rangle=\sqrt\epsilon\,|1\rangle$、$K_1|1\rangle=\sqrt{1-\epsilon}\,|1\rangle$ です。(A-63) で $\alpha$ を略した $V|x\rangle=\sum_m\big(K_m|x\rangle\big)\otimes|m\rangle_E$（$x=0,1$）に入れます。

$$
V|0\rangle=\sqrt{1-\epsilon}\,|0\rangle|0\rangle_E+\sqrt\epsilon\,|0\rangle|1\rangle_E,\qquad V|1\rangle=\sqrt\epsilon\,|1\rangle|0\rangle_E+\sqrt{1-\epsilon}\,|1\rangle|1\rangle_E
$$

(E5) の目標の式 (A-65) を、再掲します。

$$
U\big(|v\rangle\otimes|0_E\rangle\big)=V|v\rangle\qquad(\text{A-65：再掲})
$$

(A-65) の $|0_E\rangle$ を $|0\rangle_E$ にすると、$U(|x\rangle\otimes|0\rangle_E)=V|x\rangle$（$x=0,1$）です。これは、(E5) の第3で、$|k\rangle\otimes|0_E\rangle$ を $V|k\rangle$ に移したことにあたります。

残りの基底ベクトル $|x\rangle\otimes|1\rangle_E$（$x=0,1$）は、環境の部分の $\langle0|1\rangle_E=0$ から、$|0\rangle\otimes|0\rangle_E$、$|1\rangle\otimes|0\rangle_E$ のどちらとも直交し、個数は $dr-d=2$ です。したがって、(E5) の第2で $|k\rangle\otimes|0_E\rangle$ の組に加えたベクトル $|a_j\rangle$ にあたります。その行き先 $U(|x\rangle\otimes|1\rangle_E)$ には、(E5) の第2で $V|k\rangle$ の組に加えたベクトル $|b_j\rangle$ にあたるもの、つまり、$V|0\rangle,V|1\rangle$ のどちらとも直交し、互いに直交する、ノルムが $1$ のベクトルを選びます。

$U(|x\rangle\otimes|1\rangle_E)$ を、計算を簡単にするため、系の部分が $|x\rangle$ で係数が実数のベクトル $\mu\,|x\rangle|0\rangle_E+\nu\,|x\rangle|1\rangle_E$ から探します。系の部分が $|x\rangle$ のベクトルは、$\langle x|1-x\rangle=0$ から、$V|1-x\rangle$ と必ず直交します。

$V|x\rangle$ の係数の組を $(a,b)$ と書きます（$x=0$ で $(\sqrt{1-\epsilon},\sqrt\epsilon)$、$x=1$ で $(\sqrt\epsilon,\sqrt{1-\epsilon})$）。残る条件は、$V|x\rangle$ との直交と、ノルムが $1$ であることの2つです。

$$
a\mu+b\nu=0,\qquad\mu^2+\nu^2=1
$$

$x=0,1$ のどちらでも $a^2+b^2=(1-\epsilon)+\epsilon=1$ です。$(\mu,\nu)=(-b,a)$ を2つの条件に入れると、どちらも満たします。

$$
a\cdot(-b)+b\cdot a=0,\qquad(-b)^2+a^2=a^2+b^2=1
$$

$(\mu,\nu)=(b,-a)$ も2つの条件を満たし、どちらを選んでも $U$ はユニタリです。$(\mu,\nu)=(-b,a)$ を選びます。

$$
\begin{aligned}
U(|0\rangle\otimes|0\rangle_E)&=\sqrt{1-\epsilon}\,|0\rangle|0\rangle_E+\sqrt\epsilon\,|0\rangle|1\rangle_E,&U(|0\rangle\otimes|1\rangle_E)&=-\sqrt\epsilon\,|0\rangle|0\rangle_E+\sqrt{1-\epsilon}\,|0\rangle|1\rangle_E\\
U(|1\rangle\otimes|0\rangle_E)&=\sqrt\epsilon\,|1\rangle|0\rangle_E+\sqrt{1-\epsilon}\,|1\rangle|1\rangle_E,&U(|1\rangle\otimes|1\rangle_E)&=-\sqrt{1-\epsilon}\,|1\rangle|0\rangle_E+\sqrt\epsilon\,|1\rangle|1\rangle_E
\end{aligned}
$$

4つの像が正規直交であることを確かめます。どの像も、係数の絶対値の2乗の和は $(1-\epsilon)+\epsilon=1$ です。系の部分が同じ $|x\rangle$ の2つの像は、係数の組 $(a,b)$ と $(-b,a)$ の内積が $a\cdot(-b)+b\cdot a=0$ なので直交します。系の部分が $|0\rangle$ の像と $|1\rangle$ の像は、テンソル積どうしの内積に $\langle0|1\rangle=0$ が掛かるので直交します。正規直交基底 $|x\rangle\otimes|m\rangle_E$ を正規直交なベクトルに移す行列は、(E5) の第3で示したとおりユニタリなので、$U^\dagger U=I$ です。

$K_m$ に戻ることを確かめます。$K_{m\alpha}$ の定義 (A-46) と、写像 (A-47) を、再掲します。

$$
K_{m\alpha}:=\big(I\otimes\langle m\alpha|_E\big)\,U\,\big(I\otimes|0_E\rangle\big)\qquad(\text{A-46：再掲})
$$

$$
I\otimes|0_E\rangle:\ |v\rangle\mapsto|v\rangle\otimes|0_E\rangle,\qquad I\otimes\langle m\alpha|_E:\ |v\rangle\otimes|e\rangle\mapsto\langle m\alpha|e\rangle\,|v\rangle\qquad(\text{A-47：再掲})
$$

(A-46) で $\alpha$ を略し、$|0_E\rangle$ を $|0\rangle_E$ にして、$|x\rangle$ に作用させると、次の式です。

$$
K_m|x\rangle=\big(I\otimes\langle m|_E\big)\,U\big(|x\rangle\otimes|0\rangle_E\big)
$$

右辺の $U(|x\rangle\otimes|0\rangle_E)$ は、$V|x\rangle=a\,|x\rangle|0\rangle_E+b\,|x\rangle|1\rangle_E$ です。$I\otimes\langle m|_E$ を作用させ、(A-47) の写像を使います。

$$
\big(I\otimes\langle m|_E\big)\big(a\,|x\rangle|0\rangle_E+b\,|x\rangle|1\rangle_E\big)=a\langle m|0\rangle_E\,|x\rangle+b\langle m|1\rangle_E\,|x\rangle
$$

$m=0$ なら $a|x\rangle$、$m=1$ なら $b|x\rangle$ です。$x=0$ の $(a,b)=(\sqrt{1-\epsilon},\sqrt\epsilon)$ と、$x=1$ の $(a,b)=(\sqrt\epsilon,\sqrt{1-\epsilon})$ を入れます。

$$
\begin{aligned}
K_0|0\rangle&=\sqrt{1-\epsilon}\,|0\rangle,&K_0|1\rangle&=\sqrt\epsilon\,|1\rangle\\
K_1|0\rangle&=\sqrt\epsilon\,|0\rangle,&K_1|1\rangle&=\sqrt{1-\epsilon}\,|1\rangle
\end{aligned}
$$

$K_m|0\rangle$ が1列目、$K_m|1\rangle$ が2列目なので、$K_0,K_1$ は次の対角行列で、出発点の $G_0,G_1$ に戻ります。

$$
K_0=\begin{pmatrix}\sqrt{1-\epsilon}&0\\0&\sqrt\epsilon\end{pmatrix},\qquad K_1=\begin{pmatrix}\sqrt\epsilon&0\\0&\sqrt{1-\epsilon}\end{pmatrix}
$$

<a id="A-5-3-10"></a>

#### A-5-3-10. 射影測定後の読み出し誤差との比較

**読み出し誤差との違い**：誤差のある $Z$ 測定と、射影測定のあと確率 $\epsilon$ で結果の取り違えが起きる誤差（読み出し誤差）を比べます。2つの模型の $E_0$、確率、測定後の状態を求めて比べ、$E_0$ と確率が同じでも、測定後の状態が違う例を示します。状態を $|+\rangle=\frac1{\sqrt2}(|0\rangle+|1\rangle)$、$\rho=|+\rangle\langle+|$、$\epsilon=0.1$ とし、結果 $0$ が出たときを比べます。

*誤差のある $Z$ 測定*：$K_0=\mathrm{diag}(\sqrt{1-\epsilon},\sqrt\epsilon)$、$E_0=K_0^\dagger K_0=\mathrm{diag}(1-\epsilon,\ \epsilon)$ です。測定演算子による測定の規則 (A-7) を、再掲します。

$$
P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle,\qquad|\Phi_m\rangle=\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}\qquad(\text{A-7：再掲})
$$

$\epsilon=0.1$ を入れ、$K_0|+\rangle$ と、(A-7) の確率 $P(0)=\|K_0|+\rangle\|^2$ を求めます。

$$
K_0|+\rangle=\begin{pmatrix}\sqrt{0.9}&0\\0&\sqrt{0.1}\end{pmatrix}\frac{1}{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}=\frac{1}{\sqrt2}\begin{pmatrix}\sqrt{0.9}\\\sqrt{0.1}\end{pmatrix},\qquad P(0)=\frac12(0.9+0.1)=\frac12
$$

(A-7) から、測定後の状態は、$K_0|+\rangle$ を $\sqrt{P(0)}=\frac1{\sqrt2}$ で割ったものです。

$$
|\Phi_0\rangle=\frac{K_0|+\rangle}{\sqrt{P(0)}}=\sqrt2\cdot\frac{1}{\sqrt2}\begin{pmatrix}\sqrt{0.9}\\\sqrt{0.1}\end{pmatrix}=\begin{pmatrix}\sqrt{0.9}\\\sqrt{0.1}\end{pmatrix}
$$

測定後の状態の密度行列を求めます。非対角成分は $\sqrt{0.9}\sqrt{0.1}=\sqrt{0.09}=0.3$ です。

$$
|\Phi_0\rangle\langle\Phi_0|=\begin{pmatrix}0.9&\sqrt{0.9}\sqrt{0.1}\\\sqrt{0.9}\sqrt{0.1}&0.1\end{pmatrix}=\begin{pmatrix}0.9&0.3\\0.3&0.1\end{pmatrix}
$$

測定後の状態は純粋状態で、非対角成分 $\sqrt{\epsilon(1-\epsilon)}=0.3$ が残ります。

*読み出し誤差の模型*：$Z$ 基底の射影演算子を $Q_0:=|0\rangle\langle0|$、$Q_1:=|1\rangle\langle1|$ と書きます。まず $Z$ 基底の射影測定で、$0$ か $1$ の値 $x$ が確率的に決まり、状態は $|x\rangle\langle x|$ になります。$x$ を「射影測定の結果」と呼びます。射影測定のあと、確率 $1-\epsilon$ では取り違えが起きず、確率 $\epsilon$ では取り違えが起きます。最後に得られる値（取り違えが起きなければ $x$、起きれば $1-x$）を「結果 $m$」と呼びます。結果 $m$ に至る経路は、2つあります。

- $\alpha=1$：射影測定の結果が $m$（取り違えなし、確率 $1-\epsilon$）。
- $\alpha=2$：射影測定の結果が $1-m$（取り違えあり、確率 $\epsilon$）。

経路ごとの演算子 $K_{m\alpha}$ を求めます。添字に数を入れるときは、コンマで区切って書きます（$K_{0,1}$ は $m=0$、$\alpha=1$）。どちらの経路でも、射影測定の結果 $x$ が出た時点で、状態は $Q_x|\Phi\rangle$ の向きになります。読み出し誤差の模型では、取り違えが起きても起きなくても、状態は $Q_x|\Phi\rangle$ の向きのままで、違うのは結果 $m$ だけだと仮定します。経路 $(m,\alpha)$ の射影測定の結果を $x$ として、$K_{m\alpha}$ を $Q_x$ の数倍 $K_{m\alpha}=c_{m\alpha}Q_x$ とおき、数 $c_{m\alpha}$ を経路の確率から決めます。

主張 2 の (A-49) を、再掲します。

$$
P(m)=\sum_\alpha\big\|K_{m\alpha}\Phi\big\|^2\qquad(\text{A-49：再掲})
$$

(A-49) の和の各項 $\|K_{m\alpha}\Phi\|^2$ が、経路 $(m,\alpha)$ をたどる確率です。経路 $(0,1)$ では $\|c_{0,1}Q_0\Phi\|^2=|c_{0,1}|^2\|Q_0\Phi\|^2$ で、$\|Q_0\Phi\|^2$ は、ボルン則から、射影測定の結果が $0$ になる確率です。経路の確率は、射影測定の結果が $0$ になる確率に、取り違えが起きない確率 $1-\epsilon$ を掛けたものなので、すべての測定前の状態 $|\Phi\rangle$ で、次の式が要ります。

$$
|c_{0,1}|^2\,\|Q_0\Phi\|^2=(1-\epsilon)\,\|Q_0\Phi\|^2
$$

$c_{0,1}$ は $|\Phi\rangle$ によらない数なので、$\|Q_0\Phi\|^2>0$ の $|\Phi\rangle$ を1つ選べば決まります。$\|Q_0\Phi\|^2=1$ となる $|\Phi\rangle=|0\rangle$ を選ぶと、$|c_{0,1}|^2=1-\epsilon$ です。

$|c_{0,1}|^2=1-\epsilon$ なら、$\|Q_0\Phi\|^2=0$ の $|\Phi\rangle$ も含めて、すべての $|\Phi\rangle$ で式の両辺が等しくなります。$c_{0,1}$ の位相は、$K_{0,1}\rho K_{0,1}^\dagger$ と $\|K_{0,1}\Phi\|^2$ では $c_{0,1}c_{0,1}^\ast=|c_{0,1}|^2$ として消えるので、$0$ 以上の実数 $c_{0,1}=\sqrt{1-\epsilon}$ を選びます。

経路 $(0,2)$ は、射影測定の結果が $1$ で取り違えが起きる経路なので、$K_{0,2}=c_{0,2}Q_1$ です。経路の確率は、射影測定の結果が $1$ になる確率に、取り違えが起きる確率 $\epsilon$ を掛けたものです。

$$
|c_{0,2}|^2\,\|Q_1\Phi\|^2=\epsilon\,\|Q_1\Phi\|^2
$$

$\|Q_1\Phi\|^2=1$ となる $|\Phi\rangle=|1\rangle$ を選ぶと、$|c_{0,2}|^2=\epsilon$ です。

経路 $(1,1)$ は、射影測定の結果が $1$ で取り違えが起きない経路なので、$K_{1,1}=c_{1,1}Q_1$ です。経路の確率は、射影測定の結果が $1$ になる確率に、$1-\epsilon$ を掛けたものです。

$$
|c_{1,1}|^2\,\|Q_1\Phi\|^2=(1-\epsilon)\,\|Q_1\Phi\|^2
$$

$|\Phi\rangle=|1\rangle$ を選ぶと、$|c_{1,1}|^2=1-\epsilon$ です。

経路 $(1,2)$ は、射影測定の結果が $0$ で取り違えが起きる経路なので、$K_{1,2}=c_{1,2}Q_0$ です。経路の確率は、射影測定の結果が $0$ になる確率に、$\epsilon$ を掛けたものです。

$$
|c_{1,2}|^2\,\|Q_0\Phi\|^2=\epsilon\,\|Q_0\Phi\|^2
$$

$\|Q_0\Phi\|^2=1$ となる $|\Phi\rangle=|0\rangle$ を選ぶと、$|c_{1,2}|^2=\epsilon$ です。

経路 $(0,1)$ と同じく、3つの経路でも、決めた $|c_{m\alpha}|^2$ ですべての $|\Phi\rangle$ で両辺が等しくなり、位相は消えるので、どれも $0$ 以上の実数を選びます。4つの経路の演算子は、次のとおりです。

$$
K_{0,1}=\sqrt{1-\epsilon}\,Q_0,\qquad K_{0,2}=\sqrt\epsilon\,Q_1,\qquad K_{1,1}=\sqrt{1-\epsilon}\,Q_1,\qquad K_{1,2}=\sqrt\epsilon\,Q_0\tag{A-76}
$$

結果 $0$ の確率と測定後の状態は、主張 6 の (A-53) で求めます。(A-53) を使うには、組が完全性の条件を満たすことが要ります。満たせば、主張 5 の後半から、ある環境と $U$ で作れます。$Q_x^\dagger=Q_x$、$Q_x^2=Q_x$ なので $Q_x^\dagger Q_x=Q_x$ で、$Q_0+Q_1=I$ です。

$$
\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}=(1-\epsilon)Q_0+\epsilon Q_1+(1-\epsilon)Q_1+\epsilon Q_0=Q_0+Q_1=I
$$

主張 4 の (A-51) を、再掲します。

$$
E_m:=\sum_\alpha K_{m\alpha}^\dagger K_{m\alpha},\qquad P(m)=\langle\Phi|E_m|\Phi\rangle\qquad(\text{A-51：再掲})
$$

結果 $0$ の $E_0$ を、(A-51) で求めると、誤差のある $Z$ 測定の $E_0$ と同じです。

$$
E_0=K_{0,1}^\dagger K_{0,1}+K_{0,2}^\dagger K_{0,2}=(1-\epsilon)Q_0+\epsilon Q_1=\mathrm{diag}(1-\epsilon,\ \epsilon)\tag{A-77}
$$

$E_0$ が同じなので、(A-51) の確率 $P(0)=\langle+|E_0|+\rangle$ も、誤差のある $Z$ 測定と同じです。

$$
P(0)=\langle+|E_0|+\rangle=\frac12(1-\epsilon)+\frac12\epsilon=\frac12
$$

測定後の状態を求めます。主張 6 の (A-53) と、読み出し誤差の模型の演算子 (A-76) を、再掲します。

$$
P(m)=\operatorname{tr}\Big(\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger\Big),\qquad\rho_m=\frac{\sum_\alpha K_{m\alpha}\rho K_{m\alpha}^\dagger}{P(m)}\qquad(\text{A-53：再掲})
$$

$$
K_{0,1}=\sqrt{1-\epsilon}\,Q_0,\qquad K_{0,2}=\sqrt\epsilon\,Q_1,\qquad K_{1,1}=\sqrt{1-\epsilon}\,Q_1,\qquad K_{1,2}=\sqrt\epsilon\,Q_0\qquad(\text{A-76：再掲})
$$

(A-53) の $\rho_0$ の分子に、(A-76) の $K_{0,1}$、$K_{0,2}$ を入れます。$Q_x^\dagger=Q_x$ なので、次の式です。

$$
\sum_\alpha K_{0\alpha}\rho K_{0\alpha}^\dagger=(1-\epsilon)\,Q_0\rho Q_0+\epsilon\,Q_1\rho Q_1
$$

$\rho=|+\rangle\langle+|$ と $Q_0|+\rangle=\frac1{\sqrt2}|0\rangle$、$Q_1|+\rangle=\frac1{\sqrt2}|1\rangle$ から、$Q_0\rho Q_0=Q_0|+\rangle\langle+|Q_0=\frac12|0\rangle\langle0|=\frac12Q_0$、$Q_1\rho Q_1=Q_1|+\rangle\langle+|Q_1=\frac12|1\rangle\langle1|=\frac12Q_1$ です。$\epsilon=0.1$ を入れます。

$$
\sum_\alpha K_{0\alpha}\rho K_{0\alpha}^\dagger=0.9\cdot\frac12Q_0+0.1\cdot\frac12Q_1=\frac12\mathrm{diag}(0.9,\ 0.1)
$$

分子のトレースは $\frac12(0.9+0.1)=\frac12=P(0)$ です。分子を $P(0)$ で割ります。

$$
\rho_0=\frac{\frac12\mathrm{diag}(0.9,\ 0.1)}{\frac12}=\mathrm{diag}(0.9,\ 0.1)\tag{A-78}
$$

非対角成分は $0$ で、階数 $2$ の混合状態です。

状態 $|+\rangle$、$\epsilon=0.1$ では、2つの模型は、$E_0$ と確率が同じで、測定後の状態が違います。A-5-2 の $W_mK_m$ の例（$K_m$ を $W_mK_m$ に置き換えても $E_m$ は同じ）と違い、結果 $0$ に演算子が2つある例です。

![同じ E_0・同じ確率で、結果 0 のあとの状態が違う](figures/mp17_readout_vs_unsharp.png)

*測定前の状態 $|+\rangle$、$\epsilon=0.1$ で、結果 $0$ が出たときです。左：2つの模型に共通の $E_0=\mathrm{diag}(0.9,\ 0.1)$ で、確率は $P(0)=\langle+|E_0|+\rangle=0.5$ です。中：誤差のある $Z$ 測定の結果 $0$ のあとの状態 $|\Phi_0\rangle\langle\Phi_0|$ で、非対角成分 $0.3$（赤）が残る純粋状態です。右：読み出し誤差の模型の $\rho_0=\mathrm{diag}(0.9,\ 0.1)$ で、非対角成分が $0$ の混合状態です（右の $\rho_0$ が左の $E_0$ と同じ数になるのは、測定前の状態 $|+\rangle$ の対角成分がどちらも $\frac12$ だからです）。図を描くときに、$E_0$、確率、2つの密度行列と階数を、本文の式で確かめています。*

(A-7) と、付録A-5-1 の (A-32) を、再掲します。

$$
P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle,\qquad|\Phi_m\rangle=\frac{K_m|\Phi\rangle}{\sqrt{P(m)}}\qquad(\text{A-7：再掲})
$$

$$
\operatorname{rank}\big(|\psi\rangle\langle\psi|\big)=1\qquad(|\psi\rangle\neq0)\qquad(\text{A-32：再掲})
$$

$0<\epsilon<1$ の読み出し誤差の模型は、結果 $0$ に測定演算子が1つだけ対応する形では書けません。1つの測定演算子 $L_0$ で書けるとすると、(A-7) から、測定後の状態は純粋状態 $L_0|+\rangle/\sqrt{P(0)}$ で、密度行列の階数は $1$ です（(A-32) から）。状態 $|+\rangle$ での読み出し誤差の模型の $\rho_0$ は、分子 $\frac12\mathrm{diag}(1-\epsilon,\ \epsilon)$ を $P(0)=\frac12$ で割った $\mathrm{diag}(1-\epsilon,\ \epsilon)$ です。$0<\epsilon<1$ では対角成分がどちらも正なので、階数は $2$ で、1つの $L_0$ では書けません。

**補足（(A-6) の足す順序）**：(A-6) を、再掲します。

$$
\sum_mK_m^\dagger K_m=I\qquad(\text{A-6：再掲})
$$

(A-6) は、各 $K_m^\dagger K_m$ を作ってから足す条件で、$\sum_mK_m^\dagger$ と $\sum_mK_m$ の積とは違います。積を展開すると、$m\neq m'$ の交差項 $K_m^\dagger K_{m'}$ が入ります。

$$
\Big(\sum_mK_m^\dagger\Big)\Big(\sum_mK_m\Big)=\sum_{m,m'}K_m^\dagger K_{m'}
$$

交差項が零にならない例として、ビット反転（$\sigma_x$ を掛ける）の測定演算子 $K_0=\sqrt{1-p}\,I$、$K_1=\sqrt p\,\sigma_x$（$0\le p\le1$）を考えます。$\sigma_x$ はパウリ行列で、$\sigma_x^\dagger=\sigma_x$、$\sigma_x^2=I$ です。$K_0^\dagger=K_0$、$K_1^\dagger=K_1$ なので、(A-6) が成り立ちます。

$$
K_0^\dagger K_0+K_1^\dagger K_1=(1-p)I+p\sigma_x^2=(1-p)I+pI=I
$$

一方、$\sum_mK_m^\dagger=\sum_mK_m$ で、$I$ はどの行列とも可換なので、積は2乗の展開になり、$0<p<1$ では交差項 $2\sqrt{p(1-p)}\,\sigma_x$ が残って、$I$ になりません。

$$
\Big(\sum_mK_m^\dagger\Big)\Big(\sum_mK_m\Big)=\big(\sqrt{1-p}\,I+\sqrt p\,\sigma_x\big)^2=(1-p)I+2\sqrt{p(1-p)}\,\sigma_x+p\sigma_x^2=I+2\sqrt{p(1-p)}\,\sigma_x\ne I\qquad(0<p<1)
$$

---

<a id="appB"></a>

# 付録B：結果レジスタを測る、係数行列とエンタングルメント

<!-- part-toc:start -->

**この付録の内容**

- [B-1. 係数行列](#B-1)
- [B-2. 結果レジスタを測る](#B-2)
- [B-3. 積状態の判定：係数行列の階数](#B-3)

<!-- part-toc:end -->

(IX-5) で扱った二つの測定の順序を、行列を使って確かめます。付録Bでは、**結果レジスタ**を測ったとき入力レジスタに何が残るかと、$|\Psi\rangle$ がどれだけエンタングルしているかを、状態の係数を並べた行列（係数行列）で調べます。

**記法と次元の宣言**（付録A-1 節・A-2 節と同じ流儀）：入力レジスタの空間を $\mathcal H_A=\mathbb C^m$、結果レジスタの空間を $\mathcal H_B=\mathbb C^n$ とし、計算基底を $|x\rangle$（$x=0,\dots,m-1$）、$|y\rangle$（$y=0,\dots,n-1$）とします。状態は、次の式で書きます。

$$
|\Phi\rangle=\sum_{x=0}^{m-1}\sum_{y=0}^{n-1}c_{x,y}\,|x\rangle\otimes|y\rangle\in\mathcal H_A\otimes\mathcal H_B,\qquad\langle\Phi|\Phi\rangle=1
$$

付録Bで使う対象の大きさは、次のとおりです。次元の文字 $m,n$ と基底の添字 $x,y$ は、A-1 節・A-2 節と同じです（$x,y$ は A-1 節の $k,l$ にあたります）。

| 対象 | 属する空間・写像 | 次元・大きさ |
|---|---|---|
| $\lvert\Phi\rangle$ | $\mathcal H_A\otimes\mathcal H_B$ | $mn$ |
| 係数行列 $C=(c_{x,y})$ | 行が入力 $x$、列が結果 $y$ | $m\times n$ |
| $P_x=\lvert x\rangle\langle x\rvert$、$M_x=P_x\otimes I_n$ | 入力を測る | $m\times m$、$mn\times mn$ |
| $P'_y=\lvert y\rangle\langle y\rvert$、$M'_y=I_m\otimes P'_y$ | 結果を測る | $n\times n$、$mn\times mn$ |

入力の射影演算子 $P_x$ と区別するため、結果レジスタの射影演算子には、$M'_y$ と同じくプライムを付けて $P'_y$ と書きます（$P_0$ と書くと、入力の $|0\rangle\langle0|\in\mathbb C^{m\times m}$ か結果の $|0\rangle\langle0|\in\mathbb C^{n\times n}$ か、区別できないからです）。

<a id="B-1"></a>

## B-1. 係数行列

状態 $|\Phi\rangle=\sum_{x,y}c_{x,y}|x\rangle|y\rangle$(IV-0)の係数を、入力 $x$ を行、結果 $y$ を列とする $m\times n$ の行列に並べたものを、**係数行列** $C=(c_{x,y})$ と呼びます。

本編の、$U_f$ を掛けたあとの状態 (VII-1)は、候補 $x_i$ についての和 $\sum_i\alpha_i|x_i\rangle|f(x_i)\rangle$ です。付録Bでは、和を入力レジスタのすべての基底 $x=0,\dots,m-1$ に広げます。候補 $x=x_i$ の振幅を $\alpha_x:=\alpha_i$ と書き、候補でない入力 $x$ では $\alpha_x:=0$、$f(x):=0$ と決めます（振幅が $0$ の項は状態に寄与しないので、$f(x)$ をどの値に決めても状態は変わりません）。すると、状態は次の式です。

$$
|\Psi\rangle=\sum_x\alpha_x\,|x\rangle|f(x)\rangle,\qquad\sum_x|\alpha_x|^2=1
$$

$|\Psi\rangle$ の入力 $x$ の項 $\alpha_x|x\rangle|f(x)\rangle$ は、基底 $|x\rangle|y\rangle$ のうち $y=f(x)$ のもの1つだけを、係数 $\alpha_x$ で含みます。したがって、係数行列の第 $x$ 行は、第 $f(x)$ 列の成分が $\alpha_x$ で、ほかの成分は $0$ です。

$$
c_{x,y}=\alpha_x\,\delta_{y,f(x)}
$$

$\alpha_x\ne0$ の行には零でない成分がちょうど1つあり、$\alpha_x=0$ の行は成分がすべて $0$ です。

Part VIII の例（$m=4$、$n=2$、$\alpha_x=\tfrac12$、$f(x)=1\Leftrightarrow x=11$）で、行を $x=00,01,10,11$（$x=0,1,2,3$ にあたる）、列を $y=0,1$ の順に並べます。第 $00$ 行は $f(00)=0$ なので、第0列が $\tfrac12$、第1列が $0$ です。第 $01$ 行と第 $10$ 行も、$f(01)=f(10)=0$ なので、第0列が $\tfrac12$、第1列が $0$ です。第 $11$ 行は $f(11)=1$ なので、第0列が $0$、第1列が $\tfrac12$ です。

$$
C=\frac12\begin{pmatrix}1&0\\1&0\\1&0\\0&1\end{pmatrix}
$$

規格化の条件 $\langle\Phi|\Phi\rangle=1$ を、係数で書きます。ブラは係数を複素共役にした $\langle\Phi|=\sum_{x,y}c_{x,y}^\ast\langle x|\langle y|$ で、ケットの側の和の添字を $x',y'$ と書きます。(IV-2) $(\langle a|\langle b|)(|c\rangle|d\rangle)=\langle a|c\rangle\langle b|d\rangle$ で、各項の内積を2つの内積の積にします。

$$
\langle\Phi|\Phi\rangle=\sum_{x,y}\sum_{x',y'}c_{x,y}^\ast\,c_{x',y'}\,\langle x|x'\rangle\langle y|y'\rangle
$$

正規直交性 $\langle x|x'\rangle=\delta_{xx'}$、$\langle y|y'\rangle=\delta_{yy'}$ から、$x'=x$ かつ $y'=y$ の項だけが残ります。左辺は、規格化から $1$ です。

$$
\sum_{x,y}|c_{x,y}|^2=1
$$

係数行列のすべての成分の絶対値の2乗を足すと、$1$ です。入力の確率 (IV-1) $P(x)=\sum_y|c_{x,y}|^2$ は、**係数行列の第 $x$ 行の成分の絶対値の2乗の和**です。

<a id="B-2"></a>

## B-2. 結果レジスタを測る

結果レジスタが $y$ になる測定演算子を、次のように定めます。

$$
M'_y:=I_m\otimes P'_y\in\mathbb C^{mn\times mn},\qquad P'_y:=|y\rangle\langle y|\in\mathbb C^{n\times n}
$$

入力の測定演算子 $M_x$ の3つの性質、$M_xM_{x'}=\delta_{xx'}M_x$（(A-2)）、$\sum_xM_x=I_{mn}$（(A-3)）、$M_x^\dagger=M_x$(IV-5)が、$M'_y$ でも成り立つことを、入力と結果の役割を入れ替えて確かめます。

1つ目は、$M'_yM'_{y'}=\delta_{yy'}M'_y$ です。混合積の公式 (A-1) $(A\otimes B)(A'\otimes B')=AA'\otimes BB'$ を、$A=A'=I_m$、$B=P'_y$、$B'=P'_{y'}$ として使います。

$$
M'_yM'_{y'}=(I_m\otimes P'_y)(I_m\otimes P'_{y'})=I_mI_m\otimes P'_yP'_{y'}=I_m\otimes P'_yP'_{y'}
$$

$P'_yP'_{y'}$ は、A-2 節の $P_xP_{x'}$ と同じく、正規直交性 $\langle y|y'\rangle=\delta_{yy'}$ から次のようになります（$\delta_{yy'}\neq0$ なら $y=y'$）。

$$
P'_yP'_{y'}=|y\rangle\langle y|y'\rangle\langle y'|=\delta_{yy'}\,|y\rangle\langle y'|=\delta_{yy'}P'_y
$$

行列のテンソル積の成分は2つの行列の成分の積なので（Part III §2-d）、数 $\delta_{yy'}$ はテンソル積の外に出せます。したがって、$M'_yM'_{y'}=\delta_{yy'}\,I_m\otimes P'_y=\delta_{yy'}M'_y$ です。

2つ目は、$\sum_yM'_y=I_{mn}$ です。まず、完全性関係 $\sum_yP'_y=I_n$ を確かめます。任意の $|w\rangle=\sum_{y'}w_{y'}|y'\rangle\in\mathbb C^n$ に左辺を作用させると、正規直交性から $\langle y|w\rangle=w_y$ なので、$|w\rangle$ に戻ります。

$$
\sum_yP'_y|w\rangle=\sum_y|y\rangle\langle y|w\rangle=\sum_yw_y|y\rangle=|w\rangle
$$

すべての $|w\rangle$ を変えないので、$\sum_yP'_y=I_n$ です。これと、補題2（和に対する線形性、$I_m\otimes I_n=I_{mn}$）を使います。

$$
\sum_yM'_y=I_m\otimes\sum_yP'_y=I_m\otimes I_n=I_{mn}
$$

3つ目は、$M'^\dagger_y=M'_y$ です。補題3 $(A\otimes B)^\dagger=A^\dagger\otimes B^\dagger$ と、$I_m^\dagger=I_m$、$P'^\dagger_y=P'_y$（Part II の $P_{x^\ast}^\dagger=P_{x^\ast}$ と同じ）を使います。

$$
M'^\dagger_y=(I_m\otimes P'_y)^\dagger=I_m^\dagger\otimes P'^\dagger_y=I_m\otimes P'_y=M'_y
$$

次に、$M'_y$ を $|\Phi\rangle$ に作用させます。手順は Part IV §4 で $P_x\otimes I$ を作用させたときと同じで、射影を掛けるレジスタが、結果レジスタに変わります。まず、基底 $|x\rangle|y'\rangle$ に作用させます。(III-1) $(A\otimes B)(|u\rangle\otimes|v\rangle)=A|u\rangle\otimes B|v\rangle$ と、正規直交性から出る $P'_y|y'\rangle=|y\rangle\langle y|y'\rangle=\delta_{y,y'}|y\rangle$ を使います。

$$
M'_y\big(|x\rangle|y'\rangle\big)=I_m|x\rangle\otimes P'_y|y'\rangle=|x\rangle\otimes\delta_{y,y'}|y\rangle=\delta_{y,y'}\,|x\rangle|y\rangle
$$

(III-3) の線形性で、$|\Phi\rangle$ の和の各項に作用させます。$|\Phi\rangle$ の和の、結果の基底の文字を $y'$ と書くと、次の式です。

$$
M'_y|\Phi\rangle=\sum_{x,y'}c_{x,y'}\,\delta_{y,y'}\,|x\rangle|y\rangle
$$

$\delta_{y,y'}$ は $y'=y$ のときだけ $1$ なので、$y'$ についての和は $y'=y$ の項だけが残ります。残った項はどれも右の因子が $|y\rangle$ なので、双線形性（Part III §2-c）で $|y\rangle$ をくくり出します。

$$
M'_y|\Phi\rangle=\sum_xc_{x,y}\,|x\rangle|y\rangle=\Big(\sum_xc_{x,y}|x\rangle\Big)\otimes|y\rangle\tag{B-1}
$$

結果が $y$ になるのは、入力レジスタの値 $x$ が何であっても $(x,y)$ が出た場合です。異なる $(x,y)$ は同時には起こらないので、Part IV §3 と同じく、ボルン則（Part IV §2）の確率 $|c_{x,y}|^2$ を $x$ について足すと、結果 $y$ の確率です。

$$
P(y)=\sum_x|c_{x,y}|^2
$$

つまり、$P(y)$ は**係数行列の第 $y$ 列の成分の絶対値の2乗の和**です。

$P(y)$ が (B-1) のベクトルのノルムの2乗に等しいことを、Part IV §6 と同じ計算で確かめます。(B-1) のベクトルのブラは、係数を複素共役にした $\sum_xc_{x,y}^\ast\langle x|\langle y|$ です。2つの和を、別々の文字 $x,x'$ で書きます。

$$
\|M'_y\Phi\|^2=\sum_x\sum_{x'}c_{x,y}^\ast\,c_{x',y}\,\big(\langle x|\langle y|\big)\big(|x'\rangle|y\rangle\big)
$$

(IV-2) と正規直交性から $\big(\langle x|\langle y|\big)\big(|x'\rangle|y\rangle\big)=\langle x|x'\rangle\langle y|y\rangle=\delta_{x,x'}\cdot1$ なので、$x'$ についての和は $x'=x$ の項だけが残ります。

$$
\|M'_y\Phi\|^2=\sum_xc_{x,y}^\ast c_{x,y}=\sum_x|c_{x,y}|^2=P(y)
$$

測定後の状態を決めます。射影仮説 (A-5) $|\Phi_x\rangle=M_x|\Phi\rangle/\sqrt{P(x)}$ は、入力レジスタの射影演算子 $M_x$ について仮定したものです。結果レジスタの射影測定 $M'_y$ にも、同じ規則を仮定し、$M_x$ を $M'_y$ に置き換えます（$P(y)>0$ の $y$ についてです。$P(y)=0$ の結果は起こりません）。(B-1) を代入すると、次の式です。

$$
|\Phi_y\rangle:=\frac{M'_y|\Phi\rangle}{\sqrt{P(y)}}=\frac{1}{\sqrt{P(y)}}\Big(\sum_xc_{x,y}|x\rangle\Big)\otimes|y\rangle\tag{B-2}
$$

右辺は、入力レジスタのベクトル $\frac{1}{\sqrt{P(y)}}\sum_xc_{x,y}|x\rangle$ と、結果レジスタの $|y\rangle$ のテンソル積です。したがって、測定後の状態は**積状態**です。

$|\Psi\rangle$ では、B-1 節の $c_{x,y}=\alpha_x\delta_{y,f(x)}$ を代入します。$\delta_{y,f(x)}$ が $1$ になるのは $f(x)=y$ の入力 $x$ だけなので、(B-1) の和には $f(x)=y$ の入力だけが残ります。

$$
\sum_xc_{x,y}|x\rangle=\sum_x\alpha_x\,\delta_{y,f(x)}|x\rangle=\sum_{x:\,f(x)=y}\alpha_x|x\rangle
$$

$f(x)=y$ を満たす入力 $x$ の集合を、$y$ の**逆像**と呼び、$f^{-1}(y):=\{x\mid f(x)=y\}$ と書きます。$P(y)$ の和も、$\delta_{y,f(x)}$ が $0$ か $1$ なので $|\alpha_x\delta_{y,f(x)}|^2=|\alpha_x|^2\delta_{y,f(x)}$ となり、逆像 $f^{-1}(y)$ の入力についての和になります。$P(y)>0$ の $y$（逆像に $\alpha_x\ne0$ の入力があるもの）について、$P(y)$ と (B-2) は次の式になります。

$$
P(y)=\sum_{x\in f^{-1}(y)}|\alpha_x|^2,\qquad|\Psi_y\rangle=\frac{1}{\sqrt{P(y)}}\Big(\sum_{x\in f^{-1}(y)}\alpha_x|x\rangle\Big)\otimes|y\rangle\tag{B-3}
$$

**結果 $y$ を測ると、入力レジスタは、逆像 $f^{-1}(y)$ の入力だけの重ね合わせに絞り込まれます。**

**例（Part VIII）**：係数行列は、B-1 節の $C=\frac12\begin{pmatrix}1&0\\1&0\\1&0\\0&1\end{pmatrix}$ です。第0列 $\frac12(1,1,1,0)^T$ の成分の絶対値の2乗を足すと、結果 $0$ の確率です。

$$
P(0)=\tfrac14+\tfrac14+\tfrac14+0=\tfrac34
$$

逆像は $f^{-1}(0)=\{00,01,10\}$ で、$\alpha_x=\tfrac12$ なので、(B-3) から、結果 $0$ のときの測定後の状態は次の式です（$\tfrac12\big/\sqrt{3/4}=\tfrac12\cdot\tfrac2{\sqrt3}=\tfrac1{\sqrt3}$）。

$$
|\Psi_0\rangle=\frac{1}{\sqrt{3/4}}\cdot\frac12\big(|00\rangle+|01\rangle+|10\rangle\big)\otimes|0\rangle=\frac{|00\rangle+|01\rangle+|10\rangle}{\sqrt3}\otimes|0\rangle
$$

第1列 $\frac12(0,0,0,1)^T$ からは、$P(1)=\tfrac14$ です。逆像は $f^{-1}(1)=\{11\}$ なので、結果 $1$ のときの測定後の状態は次の式です（$\tfrac12\big/\sqrt{1/4}=1$）。

$$
|\Psi_1\rangle=\frac{1}{\sqrt{1/4}}\cdot\frac12|11\rangle\otimes|1\rangle=|11\rangle|1\rangle
$$

確率の和は $\tfrac34+\tfrac14=1$ です。

**入力と結果の両方を測る**：入力レジスタの測定 $M_x=P_x\otimes I_n$ と、結果レジスタの測定 $M'_y$ の積を、2つの順序で計算します。(A-1) を $A=P_x$、$B=I_n$、$A'=I_m$、$B'=P'_y$ として使うと、次の式です。

$$
M_xM'_y=(P_x\otimes I_n)(I_m\otimes P'_y)=P_xI_m\otimes I_nP'_y=P_x\otimes P'_y
$$

逆の順序では、(A-1) を $A=I_m$、$B=P'_y$、$A'=P_x$、$B'=I_n$ として使います。

$$
M'_yM_x=(I_m\otimes P'_y)(P_x\otimes I_n)=I_mP_x\otimes P'_yI_n=P_x\otimes P'_y
$$

どちらの順序で測っても、状態に掛かる演算子は同じ $P_x\otimes P'_y$ です。

(B-1) の $M'_y|\Phi\rangle$ に $M_x$ を作用させます。(B-1) の和の文字を $x'$ と書きます。(III-1) から、$M_x=P_x\otimes I_n$ は入力レジスタのベクトルに $P_x$ を掛けます。$P_x|x'\rangle=\delta_{xx'}|x\rangle$ なので、$x'$ についての和は $x'=x$ の項だけが残ります。

$$
M_xM'_y|\Phi\rangle=\Big(P_x\sum_{x'}c_{x',y}|x'\rangle\Big)\otimes I_n|y\rangle=c_{x,y}\,|x\rangle|y\rangle
$$

ノルムの2乗は、(IV-2) から $\big(\langle x|\langle y|\big)\big(|x\rangle|y\rangle\big)=\langle x|x\rangle\langle y|y\rangle=1$ なので、次の式です。

$$
\|M_xM'_y\Phi\|^2=|c_{x,y}|^2\,\big(\langle x|\langle y|\big)\big(|x\rangle|y\rangle\big)=|c_{x,y}|^2
$$

このノルムの2乗が、続けて測ったときの確率になることを確かめます。結果レジスタを先に測って $y$ が出る確率は $P(y)$ で（$P(y)>0$ とします）、そのあとの状態は (B-2) の $|\Phi_y\rangle=M'_y|\Phi\rangle/\sqrt{P(y)}$ です。この状態で入力レジスタを測って $x$ が出る確率は、(IV-4) の $P(x)=\|M_x\Phi\|^2$ の $|\Phi\rangle$ を $|\Phi_y\rangle$ に置き換えたものです。

$$
\|M_x\Phi_y\|^2=\frac{\|M_xM'_y\Phi\|^2}{P(y)}=\frac{|c_{x,y}|^2}{P(y)}
$$

2つの確率を掛けると、$y$ が出て、続けて $x$ が出る確率です。

$$
P(y)\cdot\frac{|c_{x,y}|^2}{P(y)}=|c_{x,y}|^2
$$

入力レジスタを先に測っても、$P(x)>0$ なら、$M_xM'_y=M'_yM_x$ なので、同じ計算で $|c_{x,y}|^2$ です。$P(y)=0$ や $P(x)=0$ のときは、その結果は起こらず、$P(y)=\sum_x|c_{x,y}|^2=0$ や $P(x)=\sum_y|c_{x,y}|^2=0$ から $c_{x,y}=0$ なので、確率 $0$ と $|c_{x,y}|^2$ は一致します。この値は、ボルン則（Part IV §2）で全体を計算基底で測って $(x,y)$ が得られる確率と同じです。入力と結果を両方測って $x$ と $y$ が出る確率（同時確率）は、どちらの順序で測っても $|c_{x,y}|^2$ です。

<a id="B-3"></a>

## B-3. 積状態の判定：係数行列の階数

階数は、一次独立な列の最大本数です。Part III §2-g-1 のとおり、$|u\rangle\otimes|v\rangle$ の形（積状態）に書けない純粋状態を、エンタングルしている、といいます。

**主張**：$|\Phi\rangle$ が入力レジスタの状態と結果レジスタの状態のテンソル積 $|u\rangle\otimes|v\rangle$ の形に書けることと、係数行列 $C$ の階数が $1$ であることは同値です。

**証明**：まず、積の形なら階数が $1$ であることを示します。$|\Phi\rangle=|u\rangle\otimes|v\rangle$、$|u\rangle=\sum_xu_x|x\rangle$、$|v\rangle=\sum_yv_y|y\rangle$ とすると、Part III §2-c から次の式です。

$$|u\rangle\otimes|v\rangle=\sum_{x,y}u_xv_y|x\rangle|y\rangle$$

係数を比べると $c_{x,y}=u_xv_y$ なので、$C$ の第 $y$ 列は、列ベクトル $u=(u_0,\dots,u_{m-1})^T$ の $v_y$ 倍です。

$$(c_{0,y},\dots,c_{m-1,y})^T=v_y\,(u_0,\dots,u_{m-1})^T$$

(IV-2) から $\langle\Phi|\Phi\rangle=\langle u|u\rangle\langle v|v\rangle=1$ なので、$u$ も $v$ も零ベクトルではなく、$v_y\ne0$ の列が少なくとも1本あります。零でない列はどれも $u$ の定数倍なので、どの2本も一次従属です。したがって、一次独立な列の最大本数は $1$ で、階数は $1$ です。

逆に、階数が $1$ なら積の形であることを示します。規格化 $\sum_{x,y}|c_{x,y}|^2=1$（B-1 節）から $C$ は零行列でないので、零でない列があります。零でない列を1本選び、成分を $u=(u_0,\dots,u_{m-1})^T$ とします。階数が $1$ なので、ほかのどの列も $u$ と一次従属で、$u\ne0$ なので $u$ の定数倍です。第 $y$ 列を $v_yu$ と書きます（選んだ列では $v_y=1$、零の列では $v_y=0$）。

$$c_{x,y}=u_xv_y$$

$|u\rangle:=\sum_xu_x|x\rangle$、$|v\rangle:=\sum_yv_y|y\rangle$ とおき、Part III §2-c の式を右辺から左辺へ使うと、次の式です。

$$|\Phi\rangle=\sum_{x,y}u_xv_y|x\rangle|y\rangle=|u\rangle\otimes|v\rangle$$

(IV-2) から $\langle u|u\rangle\langle v|v\rangle=\langle\Phi|\Phi\rangle=1$ なので、$|u\rangle$ を $\|u\|$ で割り、$|v\rangle$ に $\|u\|$ を掛けると、どちらも規格化された状態になり、積は変わりません。$\square$

$m=n=2$ では、$C=\begin{pmatrix}c_{00}&c_{01}\\c_{10}&c_{11}\end{pmatrix}$ の階数が $1$ であることは、$c_{00}c_{11}-c_{01}c_{10}=0$（$\det C=0$）と同値です。$2\times2$ 行列では、2つの列が一次従属であることと $\det C=0$ が同値で、規格化から $C\neq0$ なので、$\det C=0$ なら階数は $1$ です。Part III §2-f-5 の $|\Phi^+\rangle=\frac1{\sqrt2}(|00\rangle+|11\rangle)$ は、$C=\frac1{\sqrt2}I_2$ で $\det C=\frac12\neq0$ なので、積状態ではありません。

**$|\Psi\rangle$ の場合**。この表に限り、すべての入力基底 $x$ で $\alpha_x\ne0$ とします。表の例ではその全体を均等に重ね合わせます。

| 関数 | 係数行列 | 階数 | 状態 |
|---|---|---|---|
| 定数 $f(x)=0$ | 第0列だけが零でない | $1$ | 積状態：$\big(\sum_x\alpha_x\lvert x\rangle\big)\otimes\lvert0\rangle$ |
| Part VIII の例 | 列が2つとも使われる | $2$ | エンタングルしている |
| 1対1（$f(x)=x$、$n\ge m\ge2$） | 各行と、使われる各列に1つずつ | $m$ | エンタングルしている |

表の階数は、一般に次のように決まります。B-1 節から、$\alpha_x\ne0$ の行 $x$ は第 $f(x)$ 列だけに零でない成分 $\alpha_x$ を持ち、$\alpha_x=0$ の行は成分がすべて $0$ です。したがって、零でない列は、振幅が零でない入力の上で $f$ が取る値 $y$ の列です。零でない列 $y$ の列ベクトルを $\mathbf c_y$ とし、零でない列の一次結合が零ベクトルになるとします。

一次結合の係数は、振幅 $\alpha_x$ と見分けやすいように $t_y$ と書きます。

$$
\sum_yt_y\mathbf c_y=0
$$

列 $y$ には、$f(x)=y$ かつ $\alpha_x\ne0$ の行 $x$ があります。行 $x$ の零でない成分は第 $y$ 列の $\alpha_x$ だけなので、左辺の第 $x$ 成分は $t_y\alpha_x$ です。$t_y\alpha_x=0$ と $\alpha_x\ne0$ から $t_y=0$ で、すべての係数が $0$ なので、零でない列は一次独立です。

つまり、**階数は、振幅が零でない入力の上で $f$ が取る値の個数**です。積状態（階数 $1$）になるのは、振幅が零でない入力の上で、$f$ が1つの値しか取らないときだけです。

**シュミット分解**：目標は、$|\Phi\rangle$ を、正規直交な入力レジスタのベクトル $|u_k\rangle$、正規直交な結果レジスタのベクトル $|v_k\rangle$、$0$ 以上の数 $s_k$ を使って、$\sum_ks_k|u_k\rangle\otimes|v_k\rangle$ の形に書くことです（シュミット分解）。道具は、係数行列 $C\in\mathbb C^{m\times n}$ の特異値分解です。

**特異値分解を構成する**。$C$ の列は一般には正規直交しません。そこで、結果側の座標をどのように組み合わせたら、$C$ を掛けた後の列が互いに直交するかを調べます。$w_j,w_k\in\mathbb C^n$ の像の内積は $(Cw_j)^\dagger(Cw_k)=w_j^\dagger(C^\dagger C)w_k$ です。

1. **右側の基底を選ぶ**。$C^\dagger C$ は $n\times n$ で、$(C^\dagger C)^\dagger=C^\dagger(C^\dagger)^\dagger=C^\dagger C$ です。(A-8c) により、正規直交固有基底 $w_1,\dots,w_n$ を取れます。対応する固有値 $\lambda_k$ を大きい順に並べます。$w_k^\dagger w_k=1$ と固有方程式から

$$
\lambda_k=w_k^\dagger(\lambda_k w_k)=w_k^\dagger C^\dagger Cw_k
=(Cw_k)^\dagger(Cw_k)=\|Cw_k\|^2\ge0 .\tag{B-3a}
$$

2. **像を規格化する**。正の固有値の個数を $r$ とします。$k\le r$ に限って $s_k:=\sqrt{\lambda_k}$、$u_k:=Cw_k/s_k$ とします。$1\le j,k\le r$ で

$$
u_j^\dagger u_k=\frac{w_j^\dagger C^\dagger Cw_k}{s_js_k}
=\frac{\lambda_k w_j^\dagger w_k}{s_js_k}
=\frac{s_k^2\delta_{jk}}{s_js_k}=\delta_{jk} .\tag{B-3b}
$$

$j\ne k$ なら分子が零、$j=k$ なら分子と分母が等しいからです。$k>r$ では (B-3a) から $Cw_k=0$ です。この列は規格化しません。

3. **左右の基底を行列に並べる**。(XIV-3) で $u_1,\ldots,u_r$ を $\mathbb C^m$ の正規直交基底に延長できます。延長後は $m$ 本なので $r\le m$ です。初めから $r=m$ なら加える列はありません。$C=0$ なら $r=0$ で、左側には計算基底を選べます。零行列は一般の行列としては扱えますが、規格化された状態の係数行列にはなりません。

左側の基底を列に持つユニタリ行列を $U\in\mathbb C^{m\times m}$、$w_1,\ldots,w_n$ を列に持つユニタリ行列を $V\in\mathbb C^{n\times n}$ とします。$S\in\mathbb R^{m\times n}$ は $k\le r$ で $S_{kk}=s_k$ とし、ほかをすべて零にします。$r<k\le\min(m,n)$ では $s_k=0$ と書きます。

$CV$ の第 $k$ 列は、$k\le r$ なら $Cw_k=s_ku_k$、$k>r$ なら零です。これらは順に $US$ の第 $k$ 列です。$m<n$ のときの $k>m$ の列も両方とも零です。したがって $CV=US$ となり、右から $V^\dagger$ を掛けて $VV^\dagger=I_n$ を使えば、

$$
C=USV^\dagger .\tag{B-3c}
$$

この (B-3c) が**特異値分解**で、$s_1\ge\cdots\ge s_{\min(m,n)}\ge0$ を**特異値**と呼びます。$U$ の行は入力 $x$ で、列は $k=1,\dots,m$ で数えます。$V$ の行は結果 $y$ で、列は $k=1,\dots,n$ で数えます。

行列の積の定義から、(B-3c) の $(x,y)$ 成分は次の式です。

$$
c_{x,y}=\sum_{k=1}^{m}\sum_{k'=1}^{n}U_{xk}\,S_{kk'}\,(V^\dagger)_{k'y}
$$

$S_{kk'}$ は $k=k'\le\min(m,n)$ のときだけ $s_k$ で、ほかは $0$ なので、$k'$ についての和は $k'=k$ の項だけが残ります。また、随伴は転置して複素共役を取ったものなので、$(V^\dagger)_{ky}=V_{yk}^\ast$ です。

$$
c_{x,y}=\sum_{k=1}^{\min(m,n)}U_{xk}\,s_k\,V_{yk}^\ast
$$

$U$ の第 $k$ 列を成分とする入力レジスタのベクトルと、$V$ の第 $k$ 列の複素共役を成分とする結果レジスタのベクトルを、次のように書きます（$k=1,\dots,\min(m,n)$）。

$$
|u_k\rangle:=\sum_xU_{xk}|x\rangle,\qquad|v_k\rangle:=\sum_yV_{yk}^\ast|y\rangle
$$

$c_{x,y}$ を $|\Phi\rangle=\sum_{x,y}c_{x,y}|x\rangle|y\rangle$ に代入し、$k$ についての和を外に出します（和の順序の入れ替え）。

$$
|\Phi\rangle=\sum_ks_k\sum_{x,y}U_{xk}V_{yk}^\ast\,|x\rangle|y\rangle
$$

内側の和に、Part III §2-c の式 $\big(\sum_xa_x|x\rangle\big)\otimes\big(\sum_yb_y|y\rangle\big)=\sum_{x,y}a_xb_y|x\rangle|y\rangle$ を、$a_x=U_{xk}$、$b_y=V_{yk}^\ast$ として右辺から左辺へ使います。

$$
|\Phi\rangle=\sum_ks_k\Big(\sum_xU_{xk}|x\rangle\Big)\otimes\Big(\sum_yV_{yk}^\ast|y\rangle\Big)=\sum_ks_k\,|u_k\rangle\otimes|v_k\rangle\tag{B-4}
$$

$U$ はユニタリで $U^\dagger U=I_m$ なので、$|u_k\rangle$ は正規直交です。ブラ $\langle u_k|$ の成分は、複素共役 $U_{xk}^\ast$ です。

$$
\langle u_k|u_{k'}\rangle=\sum_xU_{xk}^\ast\,U_{xk'}=(U^\dagger U)_{kk'}=\delta_{kk'}
$$

$|v_k\rangle$ の成分は $V_{yk}^\ast$ なので、ブラ $\langle v_k|$ の成分は、複素共役を2回取った $V_{yk}$ です。$(V^\dagger V)_{k'k}=\sum_y(V^\dagger)_{k'y}V_{yk}=\sum_yV_{yk'}^\ast V_{yk}$ と $V^\dagger V=I_n$ から、$|v_k\rangle$ も正規直交です。

$$
\langle v_k|v_{k'}\rangle=\sum_yV_{yk}\,V_{yk'}^\ast=(V^\dagger V)_{k'k}=\delta_{kk'}
$$

**複素共役を取る側を部分トレースで確かめる**。入力を $A$、結果を $B$ とします。(XI-2) の和を取る側を入れ替え、$|\Phi\rangle\langle\Phi|$ から結果だけの密度行列 $\rho_B$ を作ります。$C^\ast$ は各成分を複素共役にした行列です。

$$
\begin{aligned}
(\rho_B)_{yy'}&=\sum_x\langle x,y|\Phi\rangle\langle\Phi|x,y'\rangle
=\sum_x c_{x,y}c_{x,y'}^\ast\\
&=(C^TC^\ast)_{yy'}=(C^\dagger C)_{y'y}.
\end{aligned}\tag{B-4a}
$$

最後は各項の二つの数を入れ替えたものです。つまり $\rho_B=(C^\dagger C)^T$ です。入力側は (XI-2) のまま和を取り、$(\rho_A)_{xx'}=\sum_y c_{x,y}c_{x',y}^\ast=(CC^\dagger)_{xx'}$ です。

$C^\dagger C$ はエルミートなので、その転置は成分ごとの複素共役と一致します。$C^\dagger Cw_k=\lambda_k w_k$ の両辺の成分を複素共役にすると、$\lambda_k$ は実数なので $\rho_B w_k^\ast=\lambda_k w_k^\ast$ です。$k\le\min(m,n)$ では、この $w_k^\ast$ が (B-4) の $|v_k\rangle$ の成分です。対角成分や固有値だけを比べても転置の有無は判定できません。

たとえば $|b_{\pi/2}\rangle=(|0\rangle+i|1\rangle)/\sqrt2$ とし、$|\Phi\rangle=|0\rangle\otimes|b_{\pi/2}\rangle$ とします。係数を入力の行、結果の列に並べて掛け算すると、

$$
C=\frac{1}{\sqrt2}\begin{pmatrix}1&i\\0&0\end{pmatrix},\qquad
C^\dagger C=\frac12\begin{pmatrix}1&i\\-i&1\end{pmatrix},\qquad
\rho_B=\frac12\begin{pmatrix}1&-i\\i&1\end{pmatrix} .\tag{B-4b}
$$

$\rho_B$ を $|b_{\pi/2}\rangle$ に作用させると、第1成分の分子は $1-i^2=2$、第2成分は $i+i=2i$ で、元の単位ベクトルが戻ります。$C^\dagger C$ ではそれぞれ $1+i^2=0$、$-i+i=0$ です。したがって、この方向を測ると

$$
\langle b_{\pi/2}|\rho_B|b_{\pi/2}\rangle=1,\qquad
\langle b_{\pi/2}|C^\dagger C|b_{\pi/2}\rangle=0 .\tag{B-4c}
$$

積状態の結果側に用意したケットから直接得る確率は $1$ です。実係数だけの例では見えない符号の違いが、この測定で確かめられます。

特異値と $C$ の関係を、3つ確かめます。

*(1) $s_k^2$ は $C^\dagger C$ の固有値*：積の随伴は、順序を逆にした各因子の随伴（$(XY)^\dagger=Y^\dagger X^\dagger$）なので、$C^\dagger=(USV^\dagger)^\dagger=VS^\dagger U^\dagger$ です。$S$ は実行列なので、$S^\dagger=S^T$ です。

$$
C^\dagger C=\big(VS^TU^\dagger\big)\big(USV^\dagger\big)
$$

$U$ はユニタリなので、中央の $U^\dagger U$ は $I_m$ になって消えます。

$$
C^\dagger C=V\big(S^TS\big)V^\dagger
$$

$S^TS$ は $n\times n$ の対角行列で、対角成分は、$k\le\min(m,n)$ で $s_k^2$、ほかは $0$ です。第 $k$ 成分だけが $1$ の列ベクトルを $\mathbf e_k$ とします。$V^\dagger V=I_n$ から $V^\dagger(V\mathbf e_k)=\mathbf e_k$ なので、$V$ の第 $k$ 列 $V\mathbf e_k$ に $C^\dagger C$ を作用させると、次の式です。

$$
C^\dagger C\,(V\mathbf e_k)=V\big(S^TS\big)\mathbf e_k=(S^TS)_{kk}\,V\mathbf e_k
$$

したがって、$V$ の第 $k$ 列は $C^\dagger C$ の固有ベクトルで、固有値は $s_k^2$（$k\le\min(m,n)$）です。

*(2) $\sum_ks_k^2=1$*：$C^\dagger C$ のトレース（対角成分の和）を、2通りに計算します。1通り目は、成分からです。$(C^\dagger)_{yx}=c_{x,y}^\ast$ なので、対角成分は $(C^\dagger C)_{yy}=\sum_xc_{x,y}^\ast c_{x,y}$ で、B-1 節の規格化から次の式です。

$$
\operatorname{tr}(C^\dagger C)=\sum_y\sum_xc_{x,y}^\ast c_{x,y}=\sum_{x,y}|c_{x,y}|^2=1
$$

2通り目は、(1) の $C^\dagger C=V(S^TS)V^\dagger$ からです。トレースの巡回性 (A-16) $\operatorname{tr}(XY)=\operatorname{tr}(YX)$ を、$X=V$、$Y=S^TSV^\dagger$ として使い、$V^\dagger V=I_n$ で消します。

$$
\operatorname{tr}(C^\dagger C)=\operatorname{tr}\big(S^TSV^\dagger V\big)=\operatorname{tr}(S^TS)=\sum_ks_k^2
$$

2つを比べて、$\sum_ks_k^2=1$ です。

*(3) 階数は、零でない特異値の個数*：$C=USV^\dagger$ に右から $V$ を掛けると、$V^\dagger V=I_n$ から $CV=US$ です。$k\le\min(m,n)$ では、$S$ の第 $k$ 列は $S_{kk}=s_k$ 以外の成分が $0$ なので、$US$ の $(x,k)$ 成分は次の式です。

$$
(US)_{xk}=\sum_jU_{xj}S_{jk}=U_{xk}\,s_k
$$

$k>\min(m,n)$ では、$S$ の第 $k$ 列がすべて $0$ なので、$US$ の第 $k$ 列も $0$ です。$k\le\min(m,n)$ では、$US$ の第 $k$ 列は $|u_k\rangle$ の成分の $s_k$ 倍です。$s_k>0$ の列が一次独立であることを示します。$\sum_ka_ks_k|u_k\rangle=0$ とし、$\langle u_j|$ との内積を取ると、正規直交性から $a_js_j=0$ で、$s_j>0$ から $a_j=0$ です。したがって、$US$ の階数は、零でない特異値の個数です。

次に、$C$ と $CV$ の階数が等しいことを示します。$CV$ の各列は $C$ の列の一次結合で、$C=(CV)V^\dagger$ の各列は $CV$ の列の一次結合です。したがって、$C$ の列の一次結合の全体と、$CV$ の列の一次結合の全体は、同じ空間です。

列から一次独立な組を最大本数だけ選びます。ほかの列の中にこの組の一次結合で書けないものがあれば、それを1本加えても一次独立です。実際、新しい列の係数が零でない関係式があれば、その係数で割って新しい列をもとの列の一次結合で表せてしまいます。したがって最大本数の組は全列を張ります。

この組に (XIV-3) の直交化を順に行うと、元の組が一次独立なので途中で残りが零になることはなく、張る空間も変わりません。得られた正規直交基底の本数は空間だけで決まるので（[付録A-5-3-5](#A-5-3-5)）、最大本数はその空間の次元です。列がすべて零ならどちらも $0$ です。したがって同じ空間を張る $C$ と $CV=US$ は階数が等しいです。

まとめると、$C$ の階数は、零でない特異値の個数です。B-3 の主張と合わせると、$|\Phi\rangle$ が積状態であることと、零でない特異値がちょうど1つであることは同値です。零でない特異値が $s_1$ だけなら、(2) から $s_1^2=1$ で、(B-4) は $|\Phi\rangle=|u_1\rangle\otimes|v_1\rangle$ です。

**エンタングルメントエントロピー**：階数は、積状態かどうかを判定する整数です。特異値の大きさの違いまで表す量を作ります。(2) から、$p_k:=s_k^2$ は $p_k\ge0$、$\sum_kp_k=1$ を満たすので、確率分布とみなせます。$p_k$ の偏りを表す量として、次のエントロピーを使います（$p_k=0$ の項は $0\log_20:=0$ とします。特異値の行列 $S$ と区別するため、$H_{\mathrm{ent}}$ と書きます）。

$$
H_{\mathrm{ent}}:=-\sum_kp_k\log_2p_k .\tag{B-5}
$$

$0<p_k<1$ の項は $-p_k\log_2p_k>0$ です。したがって、$H_{\mathrm{ent}}=0$ となるのは、$p_k$ の1つが $1$ で残りが $0$ のとき、つまり零でない特異値が1つだけのとき（(3) から積状態）に限ります。零でない $p_k$ の個数を $r$（(3) から階数）とします。$r$ 個の $p_k$ がすべて $\frac1r$ なら、次の値です。

$$
H_{\mathrm{ent}}=-r\cdot\frac1r\log_2\frac1r=\log_2r
$$

Part VIII の例で、$C$ から $p_k$ と (B-5) の $H_{\mathrm{ent}}$ を求めます。$C$ は実数なので $C^\dagger=C^T$ で、$C^TC$ の $(y,y')$ 成分は、第 $y$ 列と第 $y'$ 列の対応する成分の積の和 $\sum_xc_{x,y}c_{x,y'}$ です。第0列同士は $\frac14(1+1+1)=\frac34$、第1列同士は $\frac14$、第0列と第1列は、どの行でも片方が $0$ なので $0$ です。

$$
C^\dagger C=C^TC=\frac14\begin{pmatrix}3&0\\0&1\end{pmatrix}
$$

対角行列の固有値は対角成分なので、(1) から $p_k=s_k^2=(\tfrac34,\tfrac14)$ です。エントロピーは、次の値です。

$$
H_{\mathrm{ent}}=-\tfrac34\log_2\tfrac34-\tfrac14\log_2\tfrac14\approx0.311+0.5=0.811\ \text{bit}
$$

対角成分 $(C^\dagger C)_{yy}=\sum_x|c_{x,y}|^2$ は、どの状態でも、結果レジスタの確率 $P(y)$（B-2 節）です。Part VIII の例では $C^\dagger C$ が対角なので、固有値 $p_k$ が $P(y)=(\tfrac34,\tfrac14)$ と一致します。$C^\dagger C$ が対角でない状態では、固有値と $P(y)$ は一般に一致しません。たとえば積状態 $|+\rangle\otimes|+\rangle$ では $C=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$ で、$C^\dagger C=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$ の固有値は $(1,0)$、$P(y)=(\tfrac12,\tfrac12)$ です。

定数関数 $f(x)=0$ では、零でない列は第0列だけです。$C^\dagger C$ は、$(0,0)$ 成分 $\sum_x|\alpha_x|^2=1$ だけが零でない対角行列なので、$p_k=(1)$、$H_{\mathrm{ent}}=0$ です。1対1の $f(x)=x$ では、$C$ の第 $x$ 行は第 $x$ 列だけに $\alpha_x$ を持つので、$C^\dagger C$ は、対角成分が $|\alpha_x|^2$ の対角行列です。$p_k$ は $|\alpha_x|^2$ を大きい順に並べたもので、$m=4$ の均等な重ね合わせなら $p_k=(\tfrac14,\tfrac14,\tfrac14,\tfrac14)$、$H_{\mathrm{ent}}=\log_24=2$ bit です。

| 関数 | $p_k$ | $H_{\mathrm{ent}}$ |
|---|---|---|
| 定数 | $(1)$ | $0$ bit |
| Part VIII の例 | $(\tfrac34,\tfrac14)$ | $0.811$ bit |
| 1対1（$m=4$、均等） | $(\tfrac14,\tfrac14,\tfrac14,\tfrac14)$ | $\log_24=2$ bit |

![係数行列と階数](figures/mp05_coefficient_matrices.png)

*図 B-1。係数行列 $C=(c_{x,y})$（行が入力、列が結果）。定数関数（階数 $1$、エントロピー $0$）、Part VIII の例（階数 $2$、$0.811$ bit）、1対1（階数 $4$、$2$ bit）。図を描くときに、階数とエントロピーを式で確かめています。*

階数とエントロピーを、次の4つの例で比べます。$p_k$ は $C^\dagger C$ の固有値（$C$ の特異値の2乗）です。

| 例 | $p_k$（特異値の2乗） | 階数 | エントロピー |
|---|---|---|---|
| 1対1、$\alpha=(\sqrt{0.9},\sqrt{0.1},0,0)$ | $(0.9,\ 0.1)$ | $2$ | 約 $0.469$ bit |
| 1対1、$\alpha=(\sqrt{0.4},\sqrt{0.3},\sqrt{0.2},\sqrt{0.1})$ | $(0.4,\ 0.3,\ 0.2,\ 0.1)$ | $4$ | 約 $1.846$ bit |
| $C=\mathrm{diag}\big(\sqrt{0.999},\sqrt{0.0005},\sqrt{0.0005}\big)$ | $(0.999,\ 0.0005,\ 0.0005)$ | $3$ | 約 $0.012$ bit |
| $C=\frac1{\sqrt2}I_2$（ベル状態） | $(0.5,\ 0.5)$ | $2$ | $1$ bit |

- **1行目と2行目**（1対1の関数）：$p_k$ は、零でない振幅の $|\alpha_x|^2$ です。1行目は、振幅が零でない入力が $00$ と $01$ の2つなので階数 $2$、2行目は、すべて $0$ でないので階数 $4$ です。$r$ 個の $p_k$ がすべて $\frac1r$ のときの値 $\log_2r$ は、$r=2$ で $1$ bit、$r=4$ で $2$ bit です。どちらの行も $p_k$ が偏っていて、エントロピーは $\log_2r$ より小さいです。
- **3行目と4行目**：3行目は階数 $3$ ですが、$p_k$ が $0.999$ に偏っているので、エントロピーは約 $0.012$ bit で、階数 $2$ の4行目の $1$ bit より小さいです。

階数が大きくても、エントロピーは小さくなりえます。階数は積状態かどうかの判定で、エンタングルメントの**量**は、$p_k$ の偏り（エントロピー）が表します。

**関数の計算でエンタングルメントが生じる条件**。(VII-1) では、振幅が零でない入力に限って $f$ の値を比べます。値が一つなら (XI-4) の積状態で、二つ以上なら (XI-7) の正のシュミット係数が二つ以上あります。候補を均等に重ね合わせた場合にも、候補外の $f$ の値には依存しません。(XI-11) がその例です。

入力だけを**計算基底で**測る確率は (VII-3) のとおり $|\alpha_x|^2$ です。別の基底では (XI-9) のように変わる場合があります。結果側も測るとき、正の確率で得た値 $y$ に条件付ければ (B-3) の状態です。測定しても記録を捨てれば、入力の縮約密度行列は (XI-8) のままです。

**結果のラベルを変えると、入力の干渉はどう変わるか**　入力が1量子ビットで振幅がともに $1/\sqrt2$ の場合を考えます。結果を計算基底に書き込むと、全体の状態は

$$
|\Psi\rangle=\frac{|0\rangle|f(0)\rangle+|1\rangle|f(1)\rangle}{\sqrt2} .
$$

入力をそのまま測れば、$0$ と $1$ はどちらも確率 $1/2$ です。今度は測定の前に、入力だけにアダマールゲート $H$ を掛けます。$H|0\rangle=(|0\rangle+|1\rangle)/\sqrt2$、$H|1\rangle=(|0\rangle-|1\rangle)/\sqrt2$ から、入力の $|0\rangle$ に付く係数ベクトルは $(|f(0)\rangle+|f(1)\rangle)/2$ です。このとき入力に $0$ を得る確率を $P_H(0)$ と書き、係数ベクトルのノルムの2乗をとります。

$$
\begin{aligned}
P_H(0)
&=\frac{2+\langle f(0)|f(1)\rangle+\langle f(1)|f(0)\rangle}{4}\\
&=\frac{1+\delta_{f(0),f(1)}}{2}.
\end{aligned}\tag{B-4d}
$$

最後の等号では、異なる結果の基底ベクトルが直交することを使いました。同じラベルなら二つの振幅が強め合い、確率は $1$ になります。異なるラベルなら交差項が消え、確率は $1/2$ のままです。結果を読み取る操作は一度も使っていません。

**関連資料**　[入力にアダマールゲートを掛けたときの確率（Part V §1）](partial_trace_reduced_density_matrix.md#p5-1)

---

<a id="appC"></a>

# 付録C：Qiskit の並び順

<!-- part-toc:start -->

**この付録の内容**

- [C-1. Qiskit の並び順](#C-1)

<!-- part-toc:end -->

<a id="C-1"></a>

## C-1. Qiskit の並び順

**記法と次元の宣言**：量子ビットの個数を $L$ とします。$L$ 量子ビットの系の状態空間は $\mathcal H=\mathbb C^{2^L}$（$2^L$ 次元）で、計算基底は $2^L$ 個の $|b_1b_2\cdots b_L\rangle$（$b_j\in\{0,1\}$）です。Qiskit で添字 $i$ を持つ量子ビットを $q_i$ と呼び、基底ベクトルでの $q_i$ の値（$0$ または $1$）を $\beta_i$ と書きます。付録Cでは、同じ基底ベクトルを2つの流儀で書き表します。

| | 教科書（本編） | Qiskit |
|---|---|---|
| 量子ビットの呼び方 | 第 $1,2,\dots,L$ | 添字 $0,1,\dots,L-1$（$q_0,q_1,\dots$） |
| 基底ベクトルのラベル | $\lvert b_1b_2\cdots b_L\rangle$（**左が第1**） | $\lvert\beta_{L-1}\cdots\beta_1\beta_0\rangle$（**右端が $q_0$ の値**） |
| 列ベクトルの添字（0から数える） | $\sum_{j=1}^{L}b_j\,2^{\,L-j}$（第1が最上位の桁） | $\sum_{i=0}^{L-1}\beta_i\,2^{\,i}$（$q_0$ の値が最下位の桁） |

どちらも、ラベルを2進数と読んだ値が、列ベクトルの添字（上から何番目か、0から数える）です。違いは、**どの量子ビットが2進数の最上位の桁か**だけです。教科書の $\otimes$ は、$|u\rangle\otimes|v\rangle\otimes|w\rangle$ の成分で $u$ が最上位の添字になる並べ方です（Part III §2-c）。

**対応を導く**：方針は、2つの添字の式で、重みが同じ桁どうしを対応させることです。同じ基底ベクトルについて、教科書の第 $j$ 量子ビットの値 $b_j$ が、Qiskit の $q_i$ の値 $\beta_i$ にあたるとします。添字が一致する条件は、次の式です。

$$
\sum_{j=1}^{L}b_j\,2^{\,L-j}=\sum_{i=0}^{L-1}\beta_i\,2^{\,i}
$$

左辺の第 $j$ 項の重みは $2^{L-j}$、右辺の第 $i$ 項の重みは $2^i$ です。重みが等しい項どうし、つまり $i=L-j$ を対応させると、$b_j=\beta_{L-j}$ のとき両辺が一致します。2進展開は一意なので、すべての基底ベクトルで添字が一致するには、各桁の値が等しいことが必要です。したがって、対応は次の1通りだけです。

$$
b_j=\beta_{L-j}\qquad(j=1,\dots,L)
$$

量子ビットでは、教科書の第 $j$ が、Qiskit の $q_{L-j}$ に対応します。第1 は $q_{L-1}$、第2 は $q_{L-2}$、…、第 $L$ は $q_0$ で、**番号の大きい方から順に**対応します。3量子ビット（$L=3$）なら、第1 $\leftrightarrow q_2$、第2 $\leftrightarrow q_1$、第3 $\leftrightarrow q_0$ で、添字は $4b_1+2b_2+b_3=4\beta_2+2\beta_1+\beta_0$ です。

![教科書とQiskitの並び順](figures/mp06_qiskit_order.png)

*図 C-1。教科書の「第 $j$」は、Qiskit では番号の大きい方から順に対応させる。下の2つの行列は、教科書の CNOT（制御が左＝第1）が Qiskit の cx(1, 0) と同じ行列で、cx(0, 1) は別の行列であることを示す。図を描くときに、Qiskit の `Operator` と比べています。*

**確かめた例**：

**例1：1つの量子ビットに $X$ を掛ける**（$L=2$、第1 $\leftrightarrow q_1$、第2 $\leftrightarrow q_0$）。教科書の第 $j$ と Qiskit の $q_{L-j}$ の対応を、$|00\rangle$ に $X$ を掛けて確かめます。使うのは、$X|0\rangle=|1\rangle$、$I_2|0\rangle=|0\rangle$ です。

- Qiskit で $q_0$ に $X$ を掛けると（`x(0)`）、$|00\rangle$（添字 $0$）の $\beta_0$ が $1$ になるので、ラベルは `'01'`（$\beta_1=0$、$\beta_0=1$）、添字は $2\cdot0+1=1$ です。状態ベクトルは、添字 $1$（上から2番目）の成分だけが $1$ の $(0,1,0,0)^T$ です。
- Qiskit で $q_1$ に $X$ を掛けると（`x(1)`）、ラベルは `'10'`（$\beta_1=1$、$\beta_0=0$）、添字は $2\cdot1+0=2$ で、状態ベクトルは $(0,0,1,0)^T$ です。

教科書の「第2量子ビットに $X$」は $I_2\otimes X$ です。(III-1) $(A\otimes B)(|u\rangle\otimes|v\rangle)=A|u\rangle\otimes B|v\rangle$ を、$A=I_2$、$B=X$ として使います。

$$
(I_2\otimes X)\big(|0\rangle\otimes|0\rangle\big)=I_2|0\rangle\otimes X|0\rangle=|0\rangle\otimes|1\rangle=|01\rangle
$$

ラベル $01$ の添字は $2\cdot0+1=1$ なので、列ベクトルは $(0,1,0,0)^T$ で、Qiskit の `x(0)` と同じです。教科書の「第1量子ビットに $X$」は $X\otimes I_2$ で、(III-1) を $A=X$、$B=I_2$ として使います。

$$
(X\otimes I_2)\big(|0\rangle\otimes|0\rangle\big)=X|0\rangle\otimes I_2|0\rangle=|1\rangle\otimes|0\rangle=|10\rangle
$$

ラベル $10$ の添字は $2\cdot1+0=2$ なので、列ベクトルは $(0,0,1,0)^T$ で、Qiskit の `x(1)` と同じです。第2 $\leftrightarrow q_0$、第1 $\leftrightarrow q_1$ の対応のとおりです。

**例2：CNOT の行列**。教科書の CNOT（制御が左＝第1、標的が第2）は $|a\rangle|b\rangle\mapsto|a\rangle|b\oplus a\rangle$（$\oplus$ は mod 2 の足し算）です。基底ベクトルの行き先は、次のとおりです。

$$
|00\rangle\mapsto|00\rangle,\quad|01\rangle\mapsto|01\rangle,\quad|10\rangle\mapsto|11\rangle,\quad|11\rangle\mapsto|10\rangle
$$

行列の第 $k$ 列は、添字 $k$ の基底ベクトルの行き先の列ベクトルです（量子ビットの添字の $j$ と区別して、列の添字は $k$ と書きます）。第 $0,1,2,3$ 列に、$|00\rangle,|01\rangle,|10\rangle,|11\rangle$ の行き先を並べると、次の行列です。

$$
\mathrm{CNOT}=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}
$$

Qiskit の `cx(1, 0)`（制御 $q_1$、標的 $q_0$）は、ラベル $|\beta_1\beta_0\rangle$ で $|\beta_1,\beta_0\rangle\mapsto|\beta_1,\beta_0\oplus\beta_1\rangle$ です。ラベルの行き先が教科書の CNOT と同じなので、**同じ行列**になります（第1 $\leftrightarrow q_1$、第2 $\leftrightarrow q_0$ のため）。一方、`cx(0, 1)`（制御 $q_0$、標的 $q_1$）は $|\beta_1,\beta_0\rangle\mapsto|\beta_1\oplus\beta_0,\beta_0\rangle$ で、行き先は次のとおりです。

$$
|00\rangle\mapsto|00\rangle,\quad|01\rangle\mapsto|11\rangle,\quad|10\rangle\mapsto|10\rangle,\quad|11\rangle\mapsto|01\rangle
$$

第 $0,1,2,3$ 列に行き先を並べると、次の行列です。

$$
\begin{pmatrix}1&0&0&0\\0&0&0&1\\0&0&1&0\\0&1&0&0\end{pmatrix}
$$

教科書の CNOT とは、**別の行列**です。Qiskit の `Operator` で求めても、`cx(1, 0)` は教科書の CNOT と同じ行列、`cx(0, 1)` は違う行列になります（付録D）。

**例3：Part VIII の回路**。入力レジスタを $q_2,q_1$、結果レジスタを $q_0$ として作ります：

```python
qc = QuantumCircuit(3)
qc.h(2); qc.h(1)      # 入力レジスタを均等な重ね合わせに
qc.ccx(2, 1, 0)       # f(x)=1 ⇔ x=11：入力がどちらも 1 のとき、結果レジスタを反転
```

状態を順に追います。初期状態は $|000\rangle$ です（ラベルは $|\beta_2\beta_1\beta_0\rangle$）。アダマールゲート $H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ の第0列から、$H|0\rangle=\frac1{\sqrt2}(|0\rangle+|1\rangle)$ です。$q_2$ と $q_1$ に $H$ を掛けると、(III-1) から、ラベルの左の2つの $|0\rangle$ が、それぞれ $\frac1{\sqrt2}(|0\rangle+|1\rangle)$ になります。

$$
\tfrac1{\sqrt2}\big(|0\rangle+|1\rangle\big)\otimes\tfrac1{\sqrt2}\big(|0\rangle+|1\rangle\big)\otimes|0\rangle
$$

双線形性（Part III §2-c）で展開し、係数 $\frac1{\sqrt2}\cdot\frac1{\sqrt2}=\frac12$ をまとめます。

$$
\tfrac12\big(|000\rangle+|010\rangle+|100\rangle+|110\rangle\big)
$$

次に、`ccx(2, 1, 0)` は $\beta_2=\beta_1=1$ のときだけ $q_0$ の値を反転するので、$|110\rangle\mapsto|111\rangle$ で、ほかの3つは変わりません。

$$
\tfrac12\big(|000\rangle+|010\rangle+|100\rangle+|111\rangle\big)
$$

添字は $4\beta_2+2\beta_1+\beta_0$ で、$|000\rangle,|010\rangle,|100\rangle,|111\rangle$ がそれぞれ $0,2,4,7$（0から数える）なので、状態ベクトルは $\tfrac12(1,0,1,0,1,0,0,1)^T$ です。Part VIII の状態 $|\Psi\rangle=\frac12(|000\rangle+|010\rangle+|100\rangle+|111\rangle)$ と**完全に一致**します（教科書の第1を、番号の大きい量子ビットに対応させたため）。

状態ベクトルの成分を、添字の順に $\psi_0,\dots,\psi_7$ と書きます。入力レジスタ $(q_2,q_1)$ の値が $\beta_2\beta_1$ になる確率は、$q_0$ の値 $\beta_0=0,1$ について足し合わせた、添字 $4\beta_2+2\beta_1$ と $4\beta_2+2\beta_1+1$ の成分の絶対値の2乗の和です。

$$
P(00)=|\psi_0|^2+|\psi_1|^2=\tfrac14,\quad P(01)=|\psi_2|^2+|\psi_3|^2=\tfrac14,\quad P(10)=|\psi_4|^2+|\psi_5|^2=\tfrac14,\quad P(11)=|\psi_6|^2+|\psi_7|^2=0+\tfrac14=\tfrac14
$$

Qiskit の `Statevector.probabilities([2, 1])` も、同じ4つの確率を返します。出力の並び順は、リストの先頭の量子ビットが、出力の添字の最下位の桁になる順です。出力の添字は、`[2, 1]` では $\beta_2+2\beta_1$、`[1, 2]` では $\beta_1+2\beta_2$ です。

Part VIII の状態では4つの確率がすべて $\tfrac14$ なので、どちらの順でも $(\tfrac14,\tfrac14,\tfrac14,\tfrac14)$ です。

並び順の違いは、$q_2$ だけが $1$ の状態 $|100\rangle$（$\beta_2=1$、$\beta_1=0$）で見えます。`[2, 1]` では添字 $\beta_2+2\beta_1=1$ の位置が $1$ になり、`[1, 2]` では添字 $\beta_1+2\beta_2=2$ の位置が $1$ になります。

$$
\texttt{probabilities([2, 1])}=(0,1,0,0),\qquad\texttt{probabilities([1, 2])}=(0,0,1,0)
$$

$M_{11}=P_{11}\otimes I_2$ は、$\beta_2=\beta_1=1$ の添字 $6,7$ の対角成分だけが $1$ の、$8\times8$ の対角行列 $\operatorname{diag}(0,0,0,0,0,0,1,1)$ です。対角行列をベクトルに掛けると、各成分に対応する対角成分が掛かります。

$$
M_{11}\cdot\tfrac12(1,0,1,0,1,0,0,1)^T=\tfrac12(0,0,0,0,0,0,0,1)^T=\tfrac12|111\rangle
$$

Part VIII §4 で求めた $M_{11}|\Psi\rangle=\tfrac12|111\rangle$ と同じです。

Qiskit のコードと教科書の式を突き合わせるときは、最初に、**量子ビットの番号とラベルの並び順の対応**を決めてください。

---

<a id="appD"></a>

# 付録D：検算の一覧

式を検算するときは、まず何を等しいと主張しているかを決めます。たとえば (A-11a) なら、確率で重み付けした平均と、行列を状態ベクトルで挟んだ値を別々に求めます。固有値そのものとの一致を調べると、問いが変わってしまいます。

表では、分数や根号を保つ記号計算と、有限の精度で行う数値計算を区別します。回路の検算では Qiskit で理想回路の状態ベクトルを求めました。有限個の例での一致から、一般の場合や無限級数の収束を結論することはできません。

**関連資料**　[検算の実行方法と環境](../../experiments/measurement_projection/README.md)　[図の生成と数値の照合](figures/make_measurement_projection_figures.py)

| 本書の箇所 | 確かめたこと | テスト |
|---|---|---|
| Part II | $P^2=P$、$P^\dagger=P$、正解以外を零にする | `test_projector_properties` |
| Part III §2-e | $(A\otimes B)(u\otimes v)=Au\otimes Bv$（(III-1)）。$(a,b)\otimes(c,d)=(ac,ad,bc,bd)$、$\lvert0\rangle\otimes\lvert0\rangle=(1,0,0,0)^T$ | `test_mixed_product_rule_3_1`、`test_kron_components_and_labels` |
| Part III §2-f | $(A\otimes I_n)(I_m\otimes B)=A\otimes B=(I_m\otimes B)(A\otimes I_n)$、$X\otimes I\ne I\otimes X$、$A\otimes I_m$ の次元 | `test_identity_commutes_with_other_register_operator` |
| Part III §2-f-5 | $\lvert\Phi^+\rangle$ は積状態でない。積状態の条件 $w_{00}w_{11}=w_{01}w_{10}$ | `test_entangled_state_is_not_product` |
| Part III §2-g-2 | CNOT は $B_1\otimes B_2$ に書けない（再配置行列の階数 $2$） | `test_cnot_is_not_a_tensor_product` |
| Part IV | $P(x)=\sum_y\lvert c_{x,y}\rvert^2=\lVert(P_x\otimes I)\Phi\rVert^2=\langle\Phi\vert P_x\otimes I\vert\Phi\rangle$、$(P\otimes I)^\dagger(P\otimes I)=P\otimes I$ | `test_born_rule_and_projector_agree_for_random_states` |
| Part IV §5 | $(\langle a\lvert\langle b\rvert)(\lvert c\rangle\lvert d\rangle)=\langle a\vert c\rangle\langle b\vert d\rangle$ | `test_inner_product_of_tensor_products_4_2` |
| Part V、VI（全基底が候補） | $M_{x}\lvert\Psi\rangle=\frac1{\sqrt N}\lvert x\rangle\lvert f(x)\rangle$、$P(x)=\frac1N$（3つの $(n_{\mathrm{in}},n_{\mathrm{out}})$） | `test_uniform_superposition_gives_one_over_N` |
| Part VII | $P(x^\ast)=\lvert\alpha_{x^\ast}\rvert^2$ | `test_general_amplitudes_give_alpha_squared` |
| Part VIII | $\lvert\Psi\rangle$ の成分、$M_{11}$ の対角、$M_{11}\lvert\Psi\rangle=\frac12\lvert111\rangle$、確率 $\frac14$ | `test_example_8` |
| Part VIII §2〜§6 | 基底の添字 $4a+2b+c+1$、4つの項の列ベクトル（1・3・5・8番目）、$M_x$ の対角と成分ごとの積、入力ごとのペアの確率 | `test_part8_column_vector_walkthrough` |
| Part IX | 確率零の結果と微小な正の確率の区別 | `test_conditioning_requires_positive_probability` |
| Part IX | 二乗後の丸めと規格化の分離 | `test_subnormal_probability_does_not_set_state_norm` |
| Part IX・XI | 候補外・零振幅・測定順・部分トレース（全16関数） | `test_candidates_support_and_commuting_registers` |
| (XI-5)〜(XI-11) | 同じ関数で候補を替えた反例、複素振幅での逆像とシュミット係数、入力の準備方向への射影 | `test_uniform_candidates_and_schmidt_weights_by_result` |
| Part X | 位相を変えた射影確率（SymPy） | `test_phase_and_discarded_record_exact` |
| (X-5)、(X-6) | 非対角成分の虚部の符号・異なる準備で同じ密度行列（SymPy） | `test_pairwise_probabilities_determine_hermitian_entries` |
| (XII-2a)〜(XII-2d) | 平方完成で効果を因数分解。零の対角、複素非対角成分、半正定値でない反例（SymPy） | `test_construct_effects_by_completing_the_square` |
| (XII-12)〜(XII-18)、(A-44a)、(A-44b) | 非射影の効果と表示の再現性、行列一つの場合のトレース恒等式、同じ射影に対する二つの更新（SymPy） | `test_repeatability_for_effects_with_and_without_hidden_records` |
| Part XII〜XIV | 同じ効果を持つ装置とユニタリ拡張 | `test_same_effects_different_updates_and_dilation` |
| (XII-7)〜(XII-11)、(XIV-6) | 三つの装置の効果・再現性・状態更新（SymPy）、記録を含む4量子ビット回路での条件付き確率（Qiskit） | `test_repeatable_instruments_on_rank_two_projectors_exact`、`test_repeatable_instruments_with_record_qubits` |
| [Part XV §3](#p15-3) | 絶対値関数の4次・10次の近似と誤差の積分、定数・余弦・正弦への射影（SymPy） | `test_abs_projection_by_moments`、`test_abs_projection_on_three_trigonometric_functions` |
| (XV-10)〜(XV-17)、(XV-19a)〜(XV-19d) | 因子の選び方の列挙、重みの和と分散、絶対値の近似と原点での誤差（SymPy・有理数） | `test_binomial_weights_and_bernstein_abs_exact` |
| (XV-8a)〜(XV-8d) | 区間で消える重み、余弦への置換、第一種チェビシェフ多項式の直交性、定数への射影、基底の位相（SymPy） | `test_weighted_projection_chebyshev_and_conjugates` |
| Part XV・XVI | 符号関数の例・複素係数の有限和・幅と高さの積（SymPy） | `test_projection_and_norm_examples_exact` |
| (XVI-13a)〜(XVI-13c) | 入れ子の指示関数の有限和を2通りで積分し、層ごとの級数を記号計算 | `test_nested_indicator_tails_exact` |
| (XVI-16b)、(XVI-16c) | 段差の左右の積分、原点の誤差、実数値だけで近似できない複素定数（SymPy） | `test_continuous_ramp_error_exact` |
| (XVI-21a)〜(XVI-21e) | 区間の確率と条件付き状態、内部の記録を捨てた後の干渉（SymPy・Qiskit の2量子ビット） | `test_interval_measurement_and_discarded_subdivision` |
| (XVI-21f) | 交わりの長さと差の二乗積分を別々に計算（SymPy） | `test_narrowing_intervals_do_not_define_a_normalized_point` |
| (XVI-22)〜(XVI-30) | 次数0〜8でロドリゲスの公式、直交性、二乗ノルム、直交化、微分方程式、変数変換の向き（SymPy） | `test_legendre_rodrigues_and_gram_schmidt_exact` |
| (XVI-30a) | $t=\cos\theta$ の連鎖律と、次数0〜4の角度の方程式（SymPy） | `test_legendre_polar_coordinate_change` |
| 付録A-1 | $(A\otimes B)(A'\otimes B')=AA'\otimes BB'$（(A-1)）、$\mathrm{CNOT}^2=I$ | `test_mixed_product_of_tensor_products_and_cnot_squared` |
| 付録A-1 | トレース、転置、共役転置、固有値、行列式、ユニタリ性 | `test_tensor_product_invariants` |
| 付録A-1 | 大きさの違う組での混合積、$\Pi(A\otimes I_n)\Pi^{-1}=I_n\otimes A$、$\det(A\otimes I_n)=(\det A)^n$、$A\otimes B$ の対角化、3個の固有ベクトルのテンソル積 | `test_swap_permutation_turns_a_kron_i_into_i_kron_a` |
| Part III §2-e、Part IV §5、付録A-1 の補題6・7、付録B-3 | (III-1) と (IV-2) の数値例（複素ベクトル）、補題6（固有値の符号の積）・補題7（$\det=288$）の例、CNOT が積状態のままになる入力とベル状態になる入力、$s_k^2$ が $C^\dagger C$ の固有値であること・$\sum s_k^2=1$・階数 $=$ 零でない特異値の個数、零ベクトルの外積の階数 $0$、エントロピーの表の数値 | `test_numeric_examples_added_to_the_main_note` |
| 付録A-2 | $M_xM_{x'}=\delta_{xx'}M_x$、$\sum M_x=I$、$\sum P(x)=1$ | `test_projective_measurement_is_complete` |
| 付録A-3、A-4 | 測定後の状態の規格化、再現性、Part VIII の測定後の状態 | `test_post_measurement_state_and_repeatability`、`test_post_measurement_of_example_is_a_product_state` |
| 付録A-5 | $\sum K^\dagger K=I$、$P(0)=(1-\epsilon)\cos^2(\theta/2)+\epsilon\sin^2(\theta/2)$、$\epsilon=0$ で射影測定、$0<\epsilon<1$ では $K_0$ は射影でない | `test_general_measurement_kraus_completeness` |
| (A-11a) | 測定値が $1,3$ のときの確率と期待値、行列要素との一致（SymPy） | `test_two_eigenvalues_and_expectation` |
| 付録A-5-1 | $\operatorname{tr}(\lvert a\rangle\langle b\rvert)=\langle b\vert a\rangle$、$\operatorname{tr}(K_m\rho K_m^\dagger)=\lVert K_m\Phi\rVert^2$（純粋状態）、アンサンブルでは確率の平均、$\operatorname{tr}(K\rho K^\dagger)=\operatorname{tr}(K^\dagger K\rho)$（巡回性）、$\sum_m\operatorname{tr}(K_m\rho K_m^\dagger)=1$ | `test_trace_of_kraus_form_is_the_outcome_probability` |
| (A-37a) | 複素振幅を並べた行列 $C$ について、部分トレースと $CC^\dagger$ の全成分を比較（NumPy） | `test_reduced_state_is_C_Cdagger_and_CTCbar` |
| 付録A-5-3 | $K_{m\alpha}=(I\otimes\langle m\alpha\rvert_E)\,U\,(I\otimes\lvert0_E\rangle)$ から $\sum K^\dagger K=I$（環境の基底が結果 $m$ だけの場合） | `test_stinespring_form_of_kraus` |
| [付録A-5-3-9](#A-5-3-9) | 振幅減衰の完全性の条件と、励起状態の変化。$\gamma=0,1$ を含む（SymPy） | `test_relaxation_channel_on_excited_state` |
| 付録A-5 | 誤差のある $Z$ 測定 $K_0$ と、読み出し誤差の模型は、確率が同じで測定後の状態が違う（非対角成分 $\sqrt{\epsilon(1-\epsilon)}$ と $0$） | `test_unsharp_measurement_differs_from_readout_error_after_the_measurement` |
| 付録A-5 | 読み出し誤差の模型は、$\epsilon=0.1$ で、結果 $0$ に2つの演算子が要る（状態 $\lvert+\rangle$ での結果 $0$ のあとの状態 $\rho_0=\mathrm{diag}(1-\epsilon,\epsilon)$ は階数 $2$、$E_0=(1-\epsilon)Q_0+\epsilon Q_1$） | `test_readout_error_needs_several_operators_per_outcome` |
| 付録A-5 | $\sum K^\dagger K=I$ だが $(\sum K^\dagger)(\sum K)=I+2\sqrt{p(1-p)}\sigma_x$。振幅減衰の $K_1^\dagger K_1=\gamma\lvert1\rangle\langle1\rvert$ | `test_sum_of_kraus_then_product_is_not_identity` |
| 付録B-2 | 結果レジスタを測ったときの確率と状態、逆像の重ね合わせ | `test_result_register_collapse_for_example`、`test_result_register_collapse_is_uniform_on_preimage` |
| (A-8b)、(A-8c)、(B-3a)〜(B-3c)、(B-4a)〜(B-4c) | 固有値の符号・重複・零、矩形行列の特異方向、複素係数の縮約状態と転置（SymPy） | `test_hermitian_maximum_and_singular_directions_exact` |
| 付録B-2、B-3 | $M'_y$ の直交・完全性、$M_xM'_y=P_x\otimes P'_y=M'_yM_x$、$M_xM'_y\Phi=c_{x,y}\lvert x\rangle\lvert y\rangle$、特異値分解の成分式とシュミット基底の正規直交性 | `test_result_projectors_and_schmidt_expansion_components` |
| 付録B-3 | 係数行列の階数（定数 $1$、例 $2$、1対1 $4$）、階数 $1$ ⇔ 積状態、特異値とエントロピー | `test_rank_of_coefficient_matrix_decides_product_form`、`test_schmidt_numbers_of_example_and_entropy` |
| 付録B-3 | 階数はエンタングルメントの量でない（偏った振幅の1対1は階数2・約 $0.469$ bit。階数3でも $p=(0.999,\ldots)$ は階数2の $p=(0.5,0.5)$ よりエントロピーが小さい） | `test_rank_is_not_a_measure_of_entanglement` |
| 付録B-3 | 1対1では階数 $=$ 振幅が零でない入力の個数（$\alpha=(\sqrt{0.4},\ldots)$ は階数 $4$ でエントロピーは $2$ bit 未満）。入力が $\lvert0\rangle$ だけなら、非定数の $f$ でも積状態 | `test_injective_function_rank_counts_nonzero_amplitudes` |
| 付録B-3 | $2^{-50}$ の正の確率を含むエントロピーと確率零の規約 | `test_entropy_keeps_small_positive_schmidt_probabilities` |
| (B-4d) | 結果が3種類のとき、ラベルの全9通りについて入力の干渉を確認（SymPy） | `test_hadamard_interference_from_equal_labels` |
| 付録B | $CC^\dagger$ の対角成分が $P(x)$ | `test_reduced_state_diagonal_is_input_probability` |
| 付録C-1 | Qiskit の並び順、cx(1, 0) の行列、Part VIII の回路の状態ベクトルと確率。$q_0$ に $X$ は $I\otimes X$、$q_1$ に $X$ は $X\otimes I$ | `test_qiskit_ordering_matches_the_note`、`test_qiskit_single_qubit_gate_positions` |
| [付録F](#appF) | 1〜4候補の全履歴を列挙。測り直しと独立な準備を比較 | `test_repeat_or_prepare_independently` |
| [付録G](#appG) | 順序の違いと、非可換でも差が出ない状態。二つの記録を残す理想回路 | `test_two_projections_in_both_orders`、`test_two_projection_records_in_qiskit` |
| 図 | 作図に使った値を本文の式と照合 | `figures/make_measurement_projection_figures.py` |

---

<a id="appE"></a>

# 付録E：グラム行列で見直す

<!-- part-toc:start -->

**この付録の内容**

- [E-1. 定義と性質](#E-1)
- [E-2. 本書に現れるグラム行列](#E-2)
- [E-3. まとめ](#E-3)

<!-- part-toc:end -->

本書では、ベクトルの組の内積を並べた行列を、名前を付けずに何度も使いました。この付録では、それにグラム行列という名前を付け、性質を1か所で導きます。そのあと、本書のどこで使ったかを見直します。見直しのついでに、直交しない組での係数（E-2 の (3)）と、ヒルベルト行列との関係（E-2 の (4)）を少し足します。

<a id="E-1"></a>

## E-1. 定義と性質

この付録では、$d$ と $s$ を正の整数とします。$|\xi_1\rangle,\dots,|\xi_s\rangle\in\mathbb C^d$ をベクトルの組とし、これを列に並べた $d\times s$ 行列を $A$ とします。行列の成分の添字は、この節では $1$ から数えます。

**定義**：組のどの2本の内積も並べた $s\times s$ 行列 $G$ を、組の**グラム行列**と呼びます（名前は、デンマークの数学者グラムにちなみます。グラム・シュミットの直交化のグラムと同じ人です）。

$$
G_{jk}:=\langle\xi_j|\xi_k\rangle\qquad(j,k=1,\dots,s)
$$

$G$ は、$A^\dagger A$ と同じ行列です。$A$ の $(i,k)$ 成分は $|\xi_k\rangle$ の第 $i$ 成分 $(\xi_k)_i$ で、$A^\dagger$ の $(j,i)$ 成分は $(\xi_j)_i^\ast$ です。行列の積の成分を、記号の表の内積 $\langle\phi|\psi\rangle=\sum_i\phi_i^\ast\psi_i$ と比べます。

$$
(A^\dagger A)_{jk}=\sum_{i=1}^d(\xi_j)_i^\ast(\xi_k)_i=\langle\xi_j|\xi_k\rangle=G_{jk}
$$

グラム行列は、次の4つの性質を持ちます。

**性質1（エルミート）**：内積の2つの入力を入れ替えると、値は複素共役になります（成分の式 $\sum_i\phi_i^\ast\psi_i$ の複素共役は $\sum_i\psi_i^\ast\phi_i$ です）。したがって、$G_{kj}=G_{jk}^\ast$ で、$G^\dagger=G$ です。

**性質2（$0$ 以上）**：任意の $|c\rangle=(c_1,\dots,c_s)^T\in\mathbb C^s$ について、$\langle c|G|c\rangle$ は、$A|c\rangle=\sum_kc_k|\xi_k\rangle$ のノルムの2乗です。$\langle c|$ の成分は $c_j^\ast$ で、$\sum_kc_k|\xi_k\rangle$ のブラは $\sum_jc_j^\ast\langle\xi_j|$ なので、次のとおりです。

$$
\langle c|G|c\rangle=\sum_{j,k}c_j^\ast\,\langle\xi_j|\xi_k\rangle\,c_k=\Big(\sum_jc_j^\ast\langle\xi_j|\Big)\Big(\sum_kc_k|\xi_k\rangle\Big)=\Big\|\sum_kc_k|\xi_k\rangle\Big\|^2\ge0
$$

**性質3（一次独立）**：ノルムの2乗が $0$ になるのは、零ベクトルのときだけです（成分の絶対値の2乗の和なので、どれかの成分が $0$ でなければ正です）。したがって、性質2の右辺が $0$ になるのは、$\sum_kc_k|\xi_k\rangle=0$ のときだけです。

付録A-5-1 の (A-11) のあとで、$d$ 本の組について一次独立を定義しました。$s$ 本の組についても同じく、$\sum_kc_k|\xi_k\rangle=0$ ならすべての $c_k=0$ のとき、一次独立と呼びます。この定義と上のことから、組が一次独立であることは、「$|c\rangle\neq0$ なら $\langle c|G|c\rangle>0$」と同じです。

**性質4（正規直交）**：組が正規直交であることは、$G_{jk}=\delta_{jk}$、つまり $G=I_s$ と同じです。$G=A^\dagger A$ なので、次の2つは同じことの言いかえです。

$$
\text{列が正規直交}\iff A^\dagger A=I_s
$$

$A^\dagger A=I_s$ なら、$A$ は内積を保ちます。$|v\rangle,|w\rangle\in\mathbb C^s$ について、(P1) から $A|v\rangle$ のブラは $\langle v|A^\dagger$ なので、次の式です。

$$
\langle Av|Aw\rangle=\langle v|A^\dagger A|w\rangle=\langle v|w\rangle
$$

逆に、内積を保つなら、$|v\rangle,|w\rangle$ に $\mathbb C^s$ の計算基底を入れると $(A^\dagger A)_{jk}=\delta_{jk}$ です。内積を保つ写像を、等長写像と呼びます。

$\mathbb C^d$ の中に $s$ 本の正規直交な組があるのは、$s\le d$ のときだけです。正規直交な組は、性質 (a)（付録A-5-3）で $\mathbb C^d$ の正規直交基底に広げられ、加える本数 $d-s$ が $0$ 以上だからです。

ユニタリは、正方行列についての言葉です（付録A-1 の定義 $W^\dagger W=I$ は、$d\times d$ の行列についてのものです）。正方（$s=d$）の等長写像がユニタリです。$s<d$ の等長写像はユニタリではなく、$AA^\dagger$ は $I_d$ になりません。トレースの巡回性 (A-16) から、トレースが違うからです。

$$
\operatorname{tr}(AA^\dagger)=\operatorname{tr}(A^\dagger A)=\operatorname{tr}I_s=s<d=\operatorname{tr}I_d
$$

<a id="E-2"></a>

## E-2. 本書に現れるグラム行列

**(1) 測定の確率**：測定演算子 $K_m$ による結果 $m$ の確率は、次の式でした。

$$
P(m)=\|K_m\Phi\|^2=\langle\Phi|K_m^\dagger K_m|\Phi\rangle\qquad(\text{A-7 の第1式：再掲})
$$

$K_m^\dagger K_m$ は、$A=K_m$ としたグラム行列で、(A-7) の2つ目の等号は、性質2で $|c\rangle=|\Phi\rangle$ としたものです。付録A-5-2 で、$E_m=K_m^\dagger K_m$ がエルミートで、固有値が $0$ 以上であることを導いたのは、この性質1・性質2を $A=K_m$ で示したものです。(A-51) の $E_m=\sum_\alpha K_{m\alpha}^\dagger K_{m\alpha}$ は、グラム行列の和なので、同じく $\langle\Phi|E_m|\Phi\rangle\ge0$ です。

**(2) 完全性と等長写像**：付録A-5-3 では、測定演算子の組から、次の写像 $V$ を作りました。

$$
V|v\rangle:=\sum_{m,\alpha}\big(K_{m\alpha}|v\rangle\big)\otimes|m\alpha\rangle_E\qquad(\text{A-63：再掲})
$$

$V|v\rangle$ と $V|w\rangle$ の内積は、次の式でした。

$$
\langle Vv|Vw\rangle=\sum_{m,\alpha}\big\langle K_{m\alpha}v\big|K_{m\alpha}w\big\rangle=\Big\langle v\Big|\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}\Big|w\Big\rangle\qquad(\text{A-64 の途中まで：再掲})
$$

この項だけ、行列の成分の添字を、計算基底と同じく $0$ から数え、$X_{jk}:=\langle j|X|k\rangle$（$j,k=0,\dots,d-1$）とします。$|v\rangle=|j\rangle$、$|w\rangle=|k\rangle$ とすると、$\langle Vv|Vw\rangle$ は $V|j\rangle$ と $V|k\rangle$ の内積で、(P1) から $\langle j|V^\dagger V|k\rangle$ です。

$$
(V^\dagger V)_{jk}=\langle j|V^\dagger V|k\rangle=\Big(\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}\Big)_{jk}
$$

$V$ の列のグラム行列は、各 $K_{m\alpha}$ の列のグラム行列の和です。したがって、完全性の条件 (A-52) $\sum_{m,\alpha}K_{m\alpha}^\dagger K_{m\alpha}=I$ は、性質4で $A=V$（E-1 の $d$ を $dr$、$s$ を $d$ として）とした「$V$ の列が正規直交」、つまり「$V$ が等長写像」と同じです。組 $(m,\alpha)$ が2つ以上（$r\ge2$）なら、$V$ は正方でないので、ユニタリではありません。

付録A-5-3 では、出力側の正規直交な組 $V|k\rangle$ と、入力側の正規直交な組 $|k\rangle\otimes|0_E\rangle$ を、性質 (a) でそれぞれ $\mathbb C^{dr}$ の正規直交基底に広げ、2つの基底を対応させてユニタリ $U$ を作りました。等長写像を、性質4の正方の場合（ユニタリ）に広げる操作です。

**(3) 基底での展開の係数**：$|v\rangle=\sum_kc_k|\xi_k\rangle$ と書けるとき、両辺に $\langle\xi_j|$ を左から掛けると、係数 $c_k$ はグラム行列を係数とする連立方程式を満たします。

$$
\langle\xi_j|v\rangle=\sum_{k=1}^sG_{jk}\,c_k\qquad(j=1,\dots,s)
$$

組が互いに直交する基底だと、$G$ は対角行列で、どの $|\xi_j\rangle$ も $0$ でないので $G_{jj}=\langle\xi_j|\xi_j\rangle>0$ です。各式に $c_j$ が1つずつしか現れず、$c_j=\langle\xi_j|v\rangle/G_{jj}$ です。(A-22) の $e_j$ を $|\xi_j\rangle$、$e_j^\dagger e_j$ を $G_{jj}$ と読み替えたものが、この式です。正規直交なら $G=I_s$ で、$c_j=\langle\xi_j|v\rangle$ です。

直交しない組では、連立方程式を解く必要があります。組が一次独立なら、係数は一通りに決まります。$G|c\rangle=0$ なら $\langle c|G|c\rangle=0$ で、性質3から $|c\rangle=0$ なので、$G$ は逆行列を持つからです。一次従属なら、係数は一通りとは限りません。

**直交射影が最も近い点を与える理由**　組が張る空間を $W$ とし、$W$ の正規直交基底を $|u_1\rangle,\ldots,|u_r\rangle$ とします。これは、もとの組から、それまでに選んだベクトルの線形結合で表せるものを順に除き、残った組を直交化して作れます。$W$ が零ベクトルだけなら、下の和は空で、射影は零です。次のベクトルは $W$ に属します。

$$
P|v\rangle=\sum_{i=1}^r |u_i\rangle\langle u_i|v\rangle .
$$

左から $\langle u_j|$ を掛けると、$\langle u_j|u_i\rangle=\delta_{ji}$ より $\langle u_j|P|v\rangle=\langle u_j|v\rangle$ です。したがって残り $|v\rangle-P|v\rangle$ は $W$ のどのベクトルとも直交します。任意の $|w\rangle\in W$ に対して差を二つに分け、直交するため交差項が消えることを使うと、

$$
\begin{aligned}
\big\||v\rangle-|w\rangle\big\|^2
&=\big\|(|v\rangle-P|v\rangle)+(P|v\rangle-|w\rangle)\big\|^2\\
&=\big\||v\rangle-P|v\rangle\big\|^2+\big\|P|v\rangle-|w\rangle\big\|^2 .
\end{aligned}
$$

右辺の第2項が零になるのは $|w\rangle=P|v\rangle$ のときだけです。これが、直交射影が最も近いベクトルを一つに決める理由です。

もとの組で $P|v\rangle=\sum_k c_k|\xi_k\rangle$ と書き、残りとの直交条件 $\langle\xi_j|(|v\rangle-P|v\rangle)=0$ を展開すれば、上と同じ $\sum_k G_{jk}c_k=\langle\xi_j|v\rangle$ を得ます。これを最小二乗法の**正規方程式**と呼びます。組が一次従属なら、零ベクトルを表す零でない係数の組を加えられます。したがって射影先が一つでも、係数の組は一つに決まりません。

**関連資料**　[内積と直交射影（Part IX §4）](../01_基礎・ベクトル解析/functions_linear_maps_derivatives_integrals.md#p9-4)

一方、組が一次独立でも、互いに直交していなければ、1本足したときに前からあった係数が変わることがあります。たとえば $|\xi_1\rangle=(1,0)^T$、$|v\rangle=(0,1)^T$ では、$|\xi_1\rangle$ だけの組の係数は $c_1=\langle\xi_1|v\rangle/G_{11}=0$ です。$|\xi_2\rangle=(1,1)^T$ を足すと、$|v\rangle=-|\xi_1\rangle+|\xi_2\rangle$ と書けるので、$c_1=-1$ に変わります。組が正規直交なら、足したベクトルは前の組と直交するので、前の係数 $\langle\xi_j|v\rangle$ は変わりません。

**(4) グラム・シュミットの直交化と、ヒルベルト行列**：グラム・シュミットの直交化（付録A-5-3）は、一次独立な組から、張る空間が同じで、グラム行列が $I$ の組を作る手順です。

「計算機での誤差」の比較の表に使ったヒルベルト行列 $A_{jk}=\frac1{j+k-1}$（$j,k=1,\dots,s$）は、区間 $[0,1]$ の実数値の連続関数に積分 $\langle f,g\rangle=\int_0^1f(t)\,g(t)\,dt$ で内積を入れたときの、関数の組 $1,t,\dots,t^{s-1}$ のグラム行列でもあります（E-1 の定義を、関数の組に広げたものです）。

$$
\int_0^1t^{j-1}t^{k-1}\,dt=\frac1{j+k-1}
$$

ただし、比較の表で直交化したのは、関数ではなく、ヒルベルト行列の列（$\mathbb C^s$ のベクトル）です。その列のグラム行列は、ヒルベルト行列そのものではなく、$A^\dagger A=A^2$（$A$ は実対称）です。2つの組は別のものです。

**(5) 付録B の係数行列**：係数行列 $C=(c_{x,y})$ は $m\times n$ です（$m,n$ は付録B のレジスタの次元で、測定の結果の添字 $m$ とは別です）。$C^\dagger C$ は、$C$ の列のグラム行列です（E-1 の $d$ を $m$、$s$ を $n$ として）。付録B-3 で、Part VIII の例の $C^TC$ を「第 $y$ 列と第 $y'$ 列の対応する成分の積の和」として計算したのは、このグラム行列を求めたものです。

対角成分 $(C^\dagger C)_{yy}=\sum_x|c_{x,y}|^2$ は、第 $y$ 列のノルムの2乗で、結果レジスタの確率 $P(y)$（付録B-2）です。$C^\dagger C$ の固有値も $0$ 以上です。固有値 $\lambda$ の固有ベクトル $|w\rangle$ について、性質2から $\lambda\langle w|w\rangle=\langle w|C^\dagger C|w\rangle\ge0$ で、$\langle w|w\rangle>0$ だからです（付録A-5-2 で $E_m$ について行ったのと同じ手順です）。(B-4a) により、結果レジスタの密度行列はこのグラム行列の転置です。(B-3a) と (B-3c) から、$k\le\min(m,n)$ に対応する固有値は特異値の2乗 $s_k^2$ で、残りの固有値は $0$ です（特異値の $s_k$ は、E-1 の本数 $s$ とは別の文字です）。

同じく、$CC^\dagger=(C^\dagger)^\dagger C^\dagger$ は $C^\dagger$ の列のグラム行列で、対角成分 $\sum_y|c_{x,y}|^2$ は、入力レジスタの確率 $P(x)$（Part IV、付録B-1）です。

<a id="E-3"></a>

## E-3. まとめ

- 「列が正規直交」「グラム行列が単位行列」「等長写像」は、同じことの言いかえです。等長写像のうち、正方のものがユニタリです。
- 測定の確率が $0$ 以上なのはグラム行列の性質2から、完全性の条件は (A-63) の $V$ の列のグラム行列が $I$ であることです。
- グラム・シュミットの直交化は、グラム行列を $I$ にする手順です。直交しない組では、係数を求めるのにグラム行列の連立方程式が要り、組が一次独立なら係数は一通りに決まります。

<!-- 出典（グラム行列の名前）：Jørgen Pedersen Gram（1850–1916）。Wikipedia "Gram matrix"、"Jørgen Pedersen Gram"、MacTutor "Jorgen Pedersen Gram"（2026-11-23 に確かめた）。 -->

---

<a id="appF"></a>

# 付録F：2回のうち一度でも正解する確率

<!-- part-toc:start -->

**この付録の内容**

- [F-1. 同じ系を測り直す](#F-1)
- [F-2. 毎回、独立に準備し直す](#F-2)
- [F-3. 候補が N 個で、測定が r 回のとき](#F-3)

<!-- part-toc:end -->

<a id="F-1"></a>

## F-1. 同じ系を測り直す

[Part VIII](#p8) の4候補をもう一度使います。正解は $11$ です。入力レジスタを計算基底で2回測り、どちらかで $11$ が出たら成功とします。1回目は両方の手順で同じ状態 (VIII-2) を用意します。

$$
|\Psi\rangle=\frac12\bigl(|00\rangle|0\rangle+|01\rangle|0\rangle
+|10\rangle|0\rangle+|11\rangle|1\rangle\bigr).
$$

**同じ系に続けて測定を行う場合**を考えます。間に別の操作や時間発展を挟まず、各結果について (IX-3) の射影仮説を使います。入力の値を測った順に $X_1,X_2$ と書きます。

1回目の結果が $x$ なら、残るのは振幅 $1/2$ の1項です。確率 $1/4$ の平方根で割ると、測定後の状態は $|x\rangle|f(x)\rangle$ です。この状態に2回目の入力の射影 $M_{x'}$ を掛けると、(IX-3a) から

$$
M_{x'}\bigl(|x\rangle|f(x)\rangle\bigr)
=\delta_{x'x}|x\rangle|f(x)\rangle .
$$

ノルムの二乗を取ると、2回目も $x$ が出る確率は $1$ です。最初に外した3通りのどの結果でも、2回目も外します。したがって、

$$
\begin{aligned}
P(X_1\ne11,\ X_2\ne11)
&=\sum_{x\in\{00,01,10\}}P(X_1=x)P(X_2\ne11\mid X_1=x)\\
&=3\cdot\frac14\cdot1=\frac34 .
\end{aligned}\tag{F-1}
$$

1行目では互いに重ならない3通りに分けて、条件付き確率の定義を使いました。「一度でも正解する」は「2回とも外す」の余事象です。全体の確率 $1$ から (F-1) を引くと、成功確率は $1/4$ です。

<a id="F-2"></a>

## F-2. 毎回、独立に準備し直す

今度は2回目の前に、最初の記録を残して、新たに (VIII-2) を準備します。2回目の結果が1回目の結果に依存しないと仮定します。最初に外したと分かっても、次に外す確率は $3/4$ です。

$$
\begin{aligned}
P(X_1\ne11,\ X_2\ne11)
&=P(X_1\ne11)P(X_2\ne11\mid X_1\ne11)\\
&=\frac34\cdot\frac34=\frac9{16}.
\end{aligned}\tag{F-2}
$$

この場合も $1$ から (F-2) を引きます。二つの手順を並べると、差が生じるのは2回目の条件付き確率です。

| 測る手順 | 最初に外したとき、次も外す確率 | 2回とも外す確率 | 一度以上当たる確率 |
|---|---|---|---|
| 同じ系をすぐに測り直す | $1$ | $(3/4)\times1=3/4$ | $1-3/4=1/4$ |
| 毎回独立に準備し直す | $3/4$ | $(3/4)^2=9/16$ | $1-9/16=7/16$ |

後者では、初回に当たる確率 $1/4$ に、最初に外して次に当たる確率 $(3/4)(1/4)=3/16$ が加わります。これは別の数え方で同じ $7/16$ を確かめたものです。

<a id="F-3"></a>

## F-3. 候補が $N$ 個で、測定が $r$ 回のとき

候補数 $N$ と測定回数 $r$ を正の整数とします。初期状態は (I-2) で、候補集合に正解がちょうど一つあります。各回で入力の計算基底全体を測ります。候補外の基底に対する確率は零です。

同じ系を続けて測ると、1回目に得た値を2回目も得ます。その状態にもう一度同じ射影を掛けても変わりません。これを繰り返せば、何回測っても最初の結果だけで成否が決まります。

毎回独立に準備すると、指定した結果の列が出る確率は各回の確率の積です。(VI-1) を各候補に適用すると、候補だけからなる長さ $r$ の列はどれも確率 $(1/N)^r$ で出ます。全回外す列は、各回で正解以外の $N-1$ 個を選ぶので $(N-1)^r$ 通りです。互いに重ならないこれらの確率を足し、全体から引きます。

$$
\begin{aligned}
P(\text{一度以上正解する})
&=\begin{cases}
1/N & \text{同じ系を測り直す場合},\\
1-(N-1)^r(1/N)^r & \text{独立に準備し直す場合}.
\end{cases}
\end{aligned}\tag{F-3}
$$

2行目は $1-(1-1/N)^r$ です。$r=1$ ならどちらも $1/N$ です。$N=1$ なら初回で必ず正解するので、どちらも $1$ です。この場合、外れたという条件を付けて割る必要はありません。

**表題との関係**　(VI-1) は1回の測定についての式です。独立な再準備で増えるのは正解を得る機会です。各回の正解確率は変わりません。同じ系を測り直す場合の結論には、ボルン則に加えて [Part IX §2](#p9-2) の状態更新の仮定を使いました。

---

<a id="appG"></a>

# 付録G：入力だけを二通りに測ると順序は効くか

<!-- part-toc:start -->

**この付録の内容**

- [G-1. 二つの「はい」をどう計算するか](#G-1)
- [G-2. 4候補で順序を入れ替える](#G-2)
- [G-3. 非可換ならどの状態でも差が出るか](#G-3)

<!-- part-toc:end -->

<a id="G-1"></a>

## G-1. 二つの「はい」をどう計算するか

[Part IX §3](#p9-3) では、入力と結果を別々に測りました。(IX-4) で二つの射影を掛ける順序を入れ替えられたのは、作用するレジスタが別だったからです。ここでは入力レジスタだけに二つの異なる問いを向けます。

初期状態は付録Fでも使った (VIII-2) です。以下の $x$ は $00,01,10,11$ を動きます。入力の4次元空間で、関数値を書き込む前に準備した方向を (XI-12) と同じく

$$
|a\rangle=\frac12\sum_x|x\rangle
$$

とします。結果側の恒等演算子を $I_2$ と書き、全体系の8次元空間で「はい」に対応する射影を次のように定めます。

$$
M=|11\rangle\langle11|\otimes I_2,\qquad
Q=|a\rangle\langle a|\otimes I_2 .\tag{G-1}
$$

$M$ は「入力は $11$ か」、$Q$ は「入力は準備した方向か」を問い、それぞれ「いいえ」には $I_8-M$、$I_8-Q$ を使います。二つの方向はともに規格化されているので、外積を二度掛けると中央の内積が $1$ になり、元の射影に戻ります。

**測定の仮定**　各測定で、得た結果の射影を掛けて規格化する (IX-3) と同じ更新を使います。測定の間には別の操作や時間発展を挟みません。二つの順序を比較するときは、同じ初期状態から出発します。

まず $M$ を測ります。「はい」の確率を $p_M=\|M|\Psi\rangle\|^2$ とします。$p_M>0$ のとき、最初の「はい」を条件とする状態に $Q$ を掛け、そのノルムを二乗します。両方が「はい」となる確率は、最初の確率とこの条件付き確率の積です。

$$
\begin{aligned}
P(M\text{ で「はい」、次に }Q\text{ で「はい」})
&=p_M\left\|Q\frac{M|\Psi\rangle}{\sqrt{p_M}}\right\|^2\\
&=\frac{p_M}{p_M}\|QM|\Psi\rangle\|^2
=\|QM|\Psi\rangle\|^2 .
\end{aligned}\tag{G-2}
$$

$Q$ の線形性と、ベクトルの定数倍でノルムの二乗に定数の絶対値の二乗が掛かることを使いました。$p_M=0$ なら最初の「はい」は起こらず、両方が「はい」の確率も零です。このとき $M|\Psi\rangle=0$ なので最後の式も零です。条件付き状態は作りません。

先に $Q$ を測る場合は、最初の射影が右に来るので、(G-2) の $M$ と $Q$ を入れ替えた $\|MQ|\Psi\rangle\|^2$ を計算します。

<a id="G-2"></a>

## G-2. 4候補で順序を入れ替える

**先に入力が $11$ かを測る場合**　(VIII-2) の最後の1項だけが残ります。次の $Q$ は $|11\rangle$ に $|a\rangle\langle a|$ を作用させます。$|a\rangle$ の $11$ 成分が $1/2$ なので、

$$
\begin{aligned}
M|\Psi\rangle&=\frac12|11\rangle|1\rangle,\\
QM|\Psi\rangle&=\frac12|a\rangle\langle a|11\rangle|1\rangle
=\frac14|a\rangle|1\rangle .
\end{aligned}
$$

二つの因子のノルムはどちらも $1$ です。(IV-2) と (G-2) より、

$$
\|QM|\Psi\rangle\|^2
=\left(\frac14\right)^2\langle a|a\rangle\langle1|1\rangle
=\frac1{16} .\tag{G-3}
$$

**先に準備した方向かを測る場合**　各 $x$ で $\langle a|x\rangle=1/2$ です。今度は (VIII-2) の4項とも残り、結果が $0$ の3項はすべて同じベクトルになります。係数を足してから次の $M$ を掛けると、

$$
\begin{aligned}
Q|\Psi\rangle
&=\frac14|a\rangle\bigl(3|0\rangle+|1\rangle\bigr),\\
MQ|\Psi\rangle
&=\frac14|11\rangle\langle11|a\rangle\bigl(3|0\rangle+|1\rangle\bigr)\\
&=\frac18|11\rangle\bigl(3|0\rangle+|1\rangle\bigr).
\end{aligned}
$$

結果の $|0\rangle$ と $|1\rangle$ は直交するので、二乗ノルムの交差項は零です。したがって、

$$
\|MQ|\Psi\rangle\|^2
=\frac{3^2+1^2}{8^2}=\frac{10}{64}=\frac5{32} .\tag{G-4}
$$

1回目の確率は、上の二つの計算の1行目からも求まります。$M$ なら $(1/2)^2=1/4$、$Q$ なら $(3^2+1^2)/4^2=5/8$ で、[Part XI §5](#p11-5) の (XI-12) と一致します。両方が「はい」の確率を、先の「はい」の確率で割って比べます。

| 測る順序 | 最初に「はい」 | 最初が「はい」のとき次も「はい」 | 両方が「はい」 |
|---|---|---|---|
| $M$ の後に $Q$ | $1/4$ | $(1/16)/(1/4)=1/4$ | $1/16$ |
| $Q$ の後に $M$ | $5/8$ | $(5/32)/(5/8)=1/4$ | $5/32$ |

この例で差が出たのは最初の確率です。2回目には一方の方向から他方への射影を測るので、どちらの順序でも二つの方向の内積の絶対値の二乗が現れます。

<a id="G-3"></a>

## G-3. 非可換ならどの状態でも差が出るか

(G-3) と (G-4) は同じ状態で異なる値なので、$QM$ と $MQ$ は異なる演算子です。積の順序を入れ替えると演算子が変わることを**非可換**といいます。ここから、どの状態でも二つの確率が異なると言えるでしょうか。

前の例で、二つの測定を始める**前**に入力を計算基底で一度測り、その記録を捨ててみます。(X-2) により、四つの入力の間の非対角成分が消えます。入力だけの密度行列を $\rho_A'$ とすると、(XI-12) の直前の図の対角成分だけが残るので、

$$
\rho_A'=\frac14\sum_x|x\rangle\langle x|=\frac14 I_4 .
$$

最後の等号では4入力が計算基底全体であることを使いました。規格化された入力の方向 $|u\rangle$ なら、(X-1b) から

$$
\langle u|\rho_A'|u\rangle
=\frac14\langle u|u\rangle=\frac14 .
$$

従って $|11\rangle$ と $|a\rangle$ のどちらを先に調べても「はい」の確率は $1/4$ です。その結果を得ると、入力は選んだ方向にそろいます。実際、各試行の入力 $|x\rangle$ に $|u\rangle\langle u|$ を掛けると、残るのは $|u\rangle$ の定数倍です。零になった項はこの結果を与えません。

次の「はい」の条件付き確率は、どちらの順序でも $|\langle 11|a\rangle|^2=1/4$ です。したがって、今度は両方が「はい」となる確率がいずれも $(1/4)(1/4)=1/16$ です。

**順序と状態**　演算子が可換なら (G-2) の積を入れ替えても同じです。非可換な (G-1) の組では、[§G-2](#G-2) で差が出て、この節では一致しました。順序による差を見るには、測定の組と、どの状態を準備したかをともに指定する必要があります。
