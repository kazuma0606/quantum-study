"""measurement_projection_born_rule.md（射影演算子による測定確率の計算）用の図を生成するスクリプト。

実行（リポジトリのルートから）:
    uv run python 研究ノート/08_量子コンピュータ/figures/make_measurement_projection_figures.py          # すべて
    uv run python 研究ノート/08_量子コンピュータ/figures/make_measurement_projection_figures.py mp01    # 1つだけ

出力（このスクリプトと同じ figures/ ディレクトリ）:
    mp01_flow.png               Part I   回路の流れ：U_f → M_x* = P ⊗ I → ノルムの2乗
    mp02_block_matrix.png       Part VIII  P_11 ⊗ I_2 の行列（8×8、右下の 2×2 ブロックだけが I_2）
    mp03_amplitudes.png         Part VIII  |Ψ⟩ の8成分、M_11|Ψ⟩、入力ごとの確率
    mp04_post_measurement.png   付録A  測定後の状態（入力を測る・結果を測る）と、誤差のある測定（POVM）
    mp05_coefficient_matrices.png  付録B  係数行列 c_{x,y} の階数と、エンタングルメント
    mp06_qiskit_order.png       付録C  教科書と Qiskit のラベルの並び順、CNOT の行列
    mp07_reduced_states.png     partial_trace ノート Part IV  縮約密度行列 ρ_A = CC†（3つの関数）
    mp08_interference_visibility.png  partial_trace ノート Part V  環境の重なりと干渉の見えやすさ
    mp09_pauli_components.png   付録A-5-1 補足  I, σx, σy, σz の成分と、積のトレースが 0 になる仕組み
    mp10_pauli_inner_product.png  付録A-5-1 補足  積 σjσk の表と、内積の表 tr(PjPk)=2δjk
    mp11_pauli_dimension.png    付録A-5-1 補足  2×2 行列は4次元＝3（トレース0）＋1（I）
    mp12_pauli_coefficients.png 付録A-5-1 補足  数値例の X と Y のパウリ展開の係数（σx の係数だけが違う）
    mp13_ensemble_pure_mixed.png  付録A-5-1  アンサンブル → 密度行列 → 純粋状態／混合状態の関係
    mp14_ensemble_many_to_one.png 付録A-5-1  3 つのアンサンブルと 2 つの密度行列（異なるアンサンブルが同じ ½I を作る）
    mp15_unsharp_p0_range.png   付録A-5-3  誤差のある Z 測定の P(0)：θ と cos²(θ/2) を横軸に、範囲 ε〜1−ε と両端
    mp16_unsharp_post_state.png 付録A-5-3  測定前の状態と結果 0 のあとの状態（ε=0 と ε=0.1）
    mp17_readout_vs_unsharp.png 付録A-5-3  読み出し誤差との違い：同じ E_0・確率で、結果 0 のあとの密度行列が違う
    mp18_partial_trace_blocks.png  付録A-5-3  環境のトレースアウト：d=2, r=3 の 6×6 行列をブロック R^(k,k') に分け、対角成分の和で 2×2 を作る
    mp19_partial_trace_example.png 付録A-5-3  トレースアウトの数値例：4×4 の |Ω_m><Ω_m| から 2×2 を作る
    mp20_state_vectors_not_subspace.png 付録A-5-3 (E5)  状態ベクトルの全体 Q（成分が実数の部分は円周）と、線形結合が Q から外れること、規格化で戻ること
    mp21_continuous_norm_positive.png  Part XV  連続関数 f≠0 のノルムの2乗が正：f(t)^2 > c の区間の長方形（面積 ℓc）と、外の部分は 0 以上
    mp22_power_functions.png  Part XV  χ0(t)=1、χ1(t)=t、χ2(t)=t^2 のグラフと、t=0.5 での値 1、0.5、0.25
    mp23_abs_expansion.png    Part XV  |t| を e_k で展開した和 s_N（N=0,2,4,10）
    mp24_bernstein_abs.png    Part XV  |t| とバーンスタイン多項式から作った w（q=2,8,32,128）
    mp25_expansion_map.png    Part XV  係数の決め方（微分・内積・連立方程式や最適化）と組の作り方で並べた、主な展開の見取り図
    mp26_overlap_intervals.png  Part XV  一様連続性の証明：J を重なりのある J^-, J^+ に分ける様子と、距離 ℓ/4 未満の2点が入る区間（2つの場合）
    mp27_riemann_sum.png       Part XVI §1-d  放物線のリーマン和と二つの長方形の面積
    mp28_lebesgue_bands.png    Part XVI §1-d  同じ放物線で値の範囲を分けたときの二つの区間
    mp29_joint_condition.png     Part IX   同時確率と条件付き確率
    mp30_reduced_input.png       Part XI   測定方向と入力の密度行列
    mp31_squared_error.png       Part XV   符号関数への二乗誤差
    mp32_basis_position.png      Part XVI  基底の測定と位置の測定
    mp33_open_cover.png          Part XVI  開被覆と端点
    mp34_monotone_threshold.png  Part XVI  単調収束で比較する高さ
    mp35_record_overlap.png      付録A-5-3  環境の記録と交差項

各図は、描く値が本文の式と一致することを assert で確認してから保存する。
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Patch, Rectangle

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "experiments" / "measurement_projection"))
import measurement_projection as mp  # noqa: E402

OUT = Path(__file__).resolve().parent


def _jp_font():
    """全図で日本語を描けるフォントを使う。文字化けした図で原図を上書きしない。"""
    from matplotlib import font_manager

    fonts = {f.name for f in font_manager.fontManager.ttflist}
    for name in ("Noto Sans CJK JP", "Yu Gothic", "Meiryo", "Hiragino Sans",
                 "IPAexGothic", "IPA Gothic", "IPAGothic", "Noto Sans JP"):
        if name in fonts:
            return name
    raise RuntimeError("日本語フォントが必要です。Noto Sans CJK JP などを導入してください。")


plt.rcParams["font.family"] = _jp_font()
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "cm"
C_A, C_B, C_BAD, C_GRAY, C_C = "#1f77b4", "#e67e00", "#d62728", "#888888", "#2ca02c"

F_EX = lambda x: 1 if x == 3 else 0
KETS3 = ["000", "001", "010", "011", "100", "101", "110", "111"]


def ketlabel(s):
    return r"$|" + s + r"\rangle$"


# ------------------------------------------------------------------------------------- mp01
def mp01():
    fig, ax = plt.subplots(figsize=(11, 4.2))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.2)
    ax.axis("off")
    ys = {"in": 3.0, "out": 1.2}
    # 配線
    for key, y in ys.items():
        ax.plot([0.6, 10.4], [y, y], color=C_GRAY, lw=1.2, zorder=1)
    ax.text(0.5, ys["in"], "入力レジスタ\n" + r"$\frac{1}{\sqrt{N}}\sum_i|x_i\rangle$", ha="right", va="center", fontsize=10)
    ax.text(0.5, ys["out"], "結果レジスタ\n" + r"$|0\cdots0\rangle$", ha="right", va="center", fontsize=10)

    def box(x0, x1, y0, y1, text, color, fs=11):
        ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0.05", fc=color, ec="k", lw=1.2, alpha=0.85, zorder=3))
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, text, ha="center", va="center", fontsize=fs, zorder=4)

    box(1.5, 3.1, 0.7, 3.5, r"$U_f$", "#cfe2f3")
    ax.text(3.8, 3.75, r"$|\Psi\rangle=\frac{1}{\sqrt{N}}\sum_i|x_i\rangle|f(x_i)\rangle$", ha="center", fontsize=11)
    ax.plot([3.8, 3.8], [0.8, 3.5], color=C_BAD, lw=1.0, ls="--")
    box(4.6, 6.2, 2.7, 3.3, r"$P_{x^*}=|x^*\rangle\langle x^*|$", "#fde9c8", fs=10)
    box(4.6, 6.2, 0.9, 1.5, r"$I$", "#e6e6e6")
    ax.text(5.4, 0.35, r"$M_{x^*}=P_{x^*}\otimes I$", ha="center", fontsize=11)
    ax.add_patch(Rectangle((4.45, 0.7), 1.9, 2.8, fill=False, ec=C_B, lw=1.5, ls="--", zorder=2))
    ax.text(7.5, 3.75, r"$M_{x^*}|\Psi\rangle=\frac{1}{\sqrt{N}}|x^*\rangle|f(x^*)\rangle$", ha="center", fontsize=11)
    ax.plot([7.5, 7.5], [0.8, 3.5], color=C_BAD, lw=1.0, ls="--")
    box(8.5, 10.2, 1.4, 3.0, r"$\|\cdot\|^2$" + "\n" + r"$=P(x^*)=\frac{1}{N}$", "#d9ead3", fs=11)
    ax.text(5.4, 4.05, "Part III", ha="center", fontsize=9, color=C_GRAY)
    ax.text(2.3, 4.05, "Part I", ha="center", fontsize=9, color=C_GRAY)
    ax.text(9.35, 3.35, "Part IV〜VI", ha="center", fontsize=9, color=C_GRAY)
    # 値の確認（本文の式）
    psi = mp.psi_state(F_EX, 2, 1)
    assert np.isclose(mp.prob_input(psi, 3, 4, 2), 1 / 4)
    assert np.allclose(mp.M_op(3, 4, 2) @ psi, 0.5 * mp.ket(7, 8))
    fig.savefig(OUT / "mp01_flow.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp02
def mp02():
    P = mp.proj(3, 4).real
    I = np.eye(2)
    M = mp.M_op(3, 4, 2).real
    assert np.allclose(M, np.kron(P, I)) and np.allclose(np.diag(M), [0] * 6 + [1, 1])  # Part VIII §3
    fig = plt.figure(figsize=(12, 4.4))
    gs = fig.add_gridspec(1, 3, width_ratios=[4, 2, 8], wspace=0.55)

    def show(ax, A, rowl, coll, title, block=None):
        ax.imshow(A, cmap="Blues", vmin=0, vmax=1.2)
        n = A.shape[0]
        for i in range(n):
            for j in range(n):
                if A[i, j] != 0:
                    ax.text(j, i, f"{A[i, j]:.0f}", ha="center", va="center", fontsize=11, color="w")
        ax.set_xticks(range(n))
        ax.set_yticks(range(n))
        ax.set_xticklabels(coll, fontsize=8, rotation=90)
        ax.set_yticklabels(rowl, fontsize=8)
        ax.set_title(title, fontsize=11)
        ax.set_xticks(np.arange(-0.5, n, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, n, 1), minor=True)
        ax.grid(which="minor", color="#cccccc", lw=0.6)
        ax.tick_params(which="minor", length=0)
        if block:
            for k in range(0, n + 1, block):
                ax.axhline(k - 0.5, color=C_B, lw=1.4)
                ax.axvline(k - 0.5, color=C_B, lw=1.4)

    k2 = [r"$|" + s + r"\rangle$" for s in ["00", "01", "10", "11"]]
    k1 = [r"$|0\rangle$", r"$|1\rangle$"]
    k3 = [r"$|" + s + r"\rangle$" for s in KETS3]
    show(fig.add_subplot(gs[0]), P, k2, k2, r"$P_{11}=|11\rangle\langle11|$")
    show(fig.add_subplot(gs[1]), I, k1, k1, r"$I_2$")
    ax = fig.add_subplot(gs[2])
    show(ax, M, k3, k3, r"$M_{11}=P_{11}\otimes I_2$  （$P_{11}$ の各成分に $I_2$ を掛けて並べた $8\times8$）", block=2)
    ax.add_patch(Rectangle((5.5, 5.5), 2, 2, fill=False, ec=C_BAD, lw=2.5))
    ax.text(-0.2, 1.0, r"橙の線：$2\times2$ のブロックの境目" + "\n" + r"（$P_{11}$ の1成分が1ブロック）", ha="left", fontsize=9, color=C_B)
    ax.text(-0.2, 3.2, r"右下の $2\times2$（赤）だけ $1\cdot I_2$" + "\n" + r"（入力が $11$ の2つの基底）", ha="left", fontsize=9, color=C_BAD)
    fig.text(0.31, 0.5, r"$\otimes$", fontsize=28, ha="center", va="center")
    fig.savefig(OUT / "mp02_block_matrix.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp03
def mp03():
    psi = mp.psi_state(F_EX, 2, 1).real
    post = (mp.M_op(3, 4, 2) @ psi.astype(complex)).real
    probs = [mp.prob_input(psi.astype(complex), x, 4, 2) for x in range(4)]
    assert np.allclose(psi, 0.5 * np.array([1, 0, 1, 0, 1, 0, 0, 1])) and np.allclose(post, 0.5 * mp.ket(7, 8).real)  # Part VIII §2, §4
    assert np.allclose(probs, 0.25) and np.isclose(sum(probs), 1)  # Part VIII §6
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.8), gridspec_kw={"width_ratios": [4, 4, 2.6]})
    xs = np.arange(8)
    cols = [C_B if k in (6, 7) else C_A for k in range(8)]
    axs[0].bar(xs, psi, color=cols)
    axs[0].set_title(r"$|\Psi\rangle$ の成分（橙：入力が $11$）", fontsize=11)
    axs[1].bar(xs, post, color=cols)
    axs[1].set_title(r"$M_{11}|\Psi\rangle=\frac{1}{2}|111\rangle$", fontsize=11)
    for ax in axs[:2]:
        ax.set_xticks(xs)
        ax.set_xticklabels([ketlabel(s) for s in KETS3], rotation=90, fontsize=8)
        ax.set_ylim(0, 0.62)
        ax.axhline(0.5, color=C_GRAY, lw=0.8, ls=":")
        ax.set_ylabel("振幅", fontsize=9)
    axs[2].bar(range(4), probs, color=C_C)
    axs[2].set_xticks(range(4))
    axs[2].set_xticklabels([ketlabel(s) for s in ["00", "01", "10", "11"]], fontsize=9)
    axs[2].set_ylim(0, 0.4)
    axs[2].set_title(r"入力 $x$ の確率 $P(x)$", fontsize=11)
    axs[2].axhline(0.25, color=C_BAD, lw=1.0, ls="--")
    axs[2].text(3.4, 0.262, r"$\frac{1}{N}=\frac{1}{4}$", fontsize=10, color=C_BAD, ha="right")
    fig.tight_layout()
    fig.savefig(OUT / "mp03_amplitudes.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp04
def mp04():
    rng = np.random.default_rng(5)
    p_in = np.array([0.1, 0.2, 0.3, 0.4])
    alpha = np.sqrt(p_in) * np.exp(1j * rng.uniform(0, 2 * np.pi, 4))
    psi = mp.psi_state(F_EX, 2, 1, alpha)
    post_in, p10 = mp.post_measurement_state(psi, 2, 4, 2)  # 入力 10 を測る
    post_out, py0 = mp.result_register_collapse(psi, 0, 4, 2)  # 結果 0 を測る
    assert np.isclose(p10, 0.3) and np.isclose(py0, 0.6)  # 付録A-3、付録B-2 の確率
    assert np.allclose(np.abs(post_in), mp.ket(4, 8).real)  # |10⟩|0⟩（添字 4。位相 α_x は残る）
    eps_list = [0.0, 0.1, 0.3]
    th = np.linspace(0, np.pi, 200)

    fig, axs = plt.subplots(2, 2, figsize=(11.5, 7))
    xs = np.arange(8)
    xl = [ketlabel(s) for s in KETS3]

    def bars(ax, v, title, hi=None):
        cols = [C_BAD if (hi is not None and k in hi) else C_A for k in range(8)]
        ax.bar(xs, np.abs(v) ** 2, color=cols)
        ax.set_xticks(xs)
        ax.set_xticklabels(xl, rotation=90, fontsize=8)
        ax.set_ylim(0, 1.05)
        ax.set_title(title, fontsize=10.5)
        ax.set_ylabel(r"$|c|^2$", fontsize=9)

    bars(axs[0, 0], psi, r"測定前：$\sum_i\alpha_i|x_i\rangle|f(x_i)\rangle$（$|\alpha_i|^2=0.1,0.2,0.3,0.4$）")
    bars(axs[0, 1], post_in, r"入力を測って $10$：$M_{10}|\Psi\rangle/\sqrt{P(10)}=|10\rangle|0\rangle$（$P=0.3$）", hi=[4])
    bars(axs[1, 0], post_out, r"結果を測って $0$：$|00\rangle,|01\rangle,|10\rangle$ の重ね合わせ（$P=0.6$）", hi=[0, 2, 4])
    ax = axs[1, 1]
    for eps, c in zip(eps_list, [C_A, C_B, C_C]):
        K0, K1 = mp.unsharp_measurement_kraus(eps)
        p0 = np.array([np.linalg.norm(K0 @ np.array([np.cos(t / 2), np.sin(t / 2)])) ** 2 for t in th])
        assert np.allclose(p0, (1 - eps) * np.cos(th / 2) ** 2 + eps * np.sin(th / 2) ** 2)  # 付録A-5 の式
        ax.plot(th, p0, color=c, lw=2, label=rf"$\epsilon={eps}$" + ("（射影測定）" if eps == 0 else ""))
    ax.set_xlabel(r"$\theta$（状態 $\cos\frac{\theta}{2}|0\rangle+\sin\frac{\theta}{2}|1\rangle$）", fontsize=9)
    ax.set_ylabel(r"結果 $0$ の確率", fontsize=9)
    ax.set_xticks([0, np.pi / 2, np.pi])
    ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$"])
    ax.set_title(r"誤差 $\epsilon$ のある $Z$ 測定（POVM）：確率が $1,0$ に届かない", fontsize=10.5)
    ax.legend(fontsize=9, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / "mp04_post_measurement.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp05
def mp05():
    cases = [("定数関数  $f(x)=0$", lambda x: 0, 1, 4, 2), ("例（Part VIII） $f(x)=1\\Leftrightarrow x=11$", F_EX, 1, 4, 2), ("1対1  $f(x)=x$", lambda x: x, 2, 4, 4)]
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.6))
    for ax, (title, f, n_out, N, M) in zip(axs, cases):
        M = 2**n_out
        psi = mp.psi_state(f, 2, n_out)
        C = mp.coefficient_matrix(psi, N, M).real
        s2 = mp.schmidt_probabilities(psi, N, M)
        rank = int(np.linalg.matrix_rank(C))
        ent = abs(mp.entropy_bits(s2))
        ax.imshow(C, cmap="Blues", vmin=0, vmax=0.55)
        for i in range(N):
            for j in range(M):
                if C[i, j] != 0:
                    ax.text(j, i, f"{C[i, j]:.2f}", ha="center", va="center", color="w", fontsize=10)
        ax.set_yticks(range(N))
        ax.set_yticklabels([ketlabel(s) for s in ["00", "01", "10", "11"]])
        ax.set_xticks(range(M))
        ax.set_xticklabels([ketlabel(format(j, f"0{n_out}b")) for j in range(M)])
        ax.set_xlabel("結果 $y$", fontsize=9)
        ax.set_ylabel("入力 $x$", fontsize=9)
        ax.set_title(title + "\n" + rf"階数 {rank}、エントロピー {ent:.3f} bit", fontsize=10.5)
        ax.set_xticks(np.arange(-0.5, M, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, N, 1), minor=True)
        ax.grid(which="minor", color="#cccccc", lw=0.6)
        ax.tick_params(which="minor", length=0)
    # 付録B-3 の値
    assert [int(np.linalg.matrix_rank(mp.coefficient_matrix(mp.psi_state(f, 2, k), 4, 2**k))) for _, f, k, _, _ in cases] == [1, 2, 4]
    s_ex = mp.schmidt_probabilities(mp.psi_state(F_EX, 2, 1), 4, 2)
    assert np.allclose(sorted(s_ex), [0.25, 0.75]) and np.isclose(mp.entropy_bits(s_ex), 0.8113, atol=1e-4)
    fig.suptitle(r"係数行列 $C=(c_{x,y})$：階数 $1$ ⇔ 積状態（エンタングルメントの量はエントロピーで測る）", fontsize=11.5, y=1.02)
    fig.tight_layout()
    fig.savefig(OUT / "mp05_coefficient_matrices.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp06
def mp06():
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Operator

    cx10, cx01 = QuantumCircuit(2), QuantumCircuit(2)
    cx10.cx(1, 0)
    cx01.cx(0, 1)
    A10, A01 = np.round(Operator(cx10).data.real), np.round(Operator(cx01).data.real)
    assert np.allclose(A10, mp.CNOT.real) and not np.allclose(A01, mp.CNOT.real)  # 付録C-1

    fig = plt.figure(figsize=(12, 6))
    ax = fig.add_axes([0.02, 0.5, 0.96, 0.46])
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 4.2)
    ax.axis("off")
    ax.text(0.2, 3.6, "教科書", fontsize=12, va="center", fontweight="bold")
    ax.text(0.2, 1.2, "Qiskit", fontsize=12, va="center", fontweight="bold")
    xs = [3.0, 5.0, 7.0]
    for x, t in zip(xs, ["第1（入力）", "第2（入力）", "第3（結果）"]):
        ax.add_patch(Rectangle((x - 0.8, 3.2), 1.6, 0.8, fc="#cfe2f3", ec="k"))
        ax.text(x, 3.6, t, ha="center", va="center", fontsize=10)
    ax.text(9.6, 3.6, r"ラベル $|x_1x_2y\rangle$：左が第1", fontsize=10, va="center")
    for x, t in zip(xs, [r"$q_2$", r"$q_1$", r"$q_0$"]):
        ax.add_patch(Rectangle((x - 0.8, 0.8), 1.6, 0.8, fc="#fde9c8", ec="k"))
        ax.text(x, 1.2, t, ha="center", va="center", fontsize=12)
    ax.text(9.6, 1.2, r"ラベル $|q_2q_1q_0\rangle$：右端が $q_0$", fontsize=10, va="center")
    for x in xs:
        ax.annotate("", xy=(x, 1.65), xytext=(x, 3.15), arrowprops=dict(arrowstyle="<->", color=C_BAD, lw=1.6))
    ax.text(9.6, 2.4, "教科書の「第 $k$」は、Qiskit では\n番号の大きい方から順に対応させる", ha="left", va="center", fontsize=10.5, color=C_BAD)
    ax.text(3.0, 0.3, "添字 $=4q_2+2q_1+q_0$", fontsize=10)

    for k, (A, title) in enumerate([(A10, r"教科書の CNOT（制御が左＝第1）" + "\n" + r"= Qiskit の cx(1, 0)"), (A01, "Qiskit の cx(0, 1)（別の行列）")]):
        a = fig.add_axes([0.14 + 0.45 * k, 0.04, 0.30, 0.38])
        a.imshow(A, cmap="Blues", vmin=0, vmax=1.2)
        for i in range(4):
            for j in range(4):
                if A[i, j] != 0:
                    a.text(j, i, f"{A[i, j]:.0f}", ha="center", va="center", color="w", fontsize=11)
        lab = [ketlabel(s) for s in ["00", "01", "10", "11"]]
        a.set_xticks(range(4))
        a.set_yticks(range(4))
        a.set_xticklabels(lab, fontsize=9)
        a.set_yticklabels(lab, fontsize=9)
        a.set_title(title, fontsize=10.5)
    fig.savefig(OUT / "mp06_qiskit_order.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp07
def mp07():
    cases = [("定数関数 $f(x)=0$", lambda x: 0, 1), (r"例  $f(x)=1\Leftrightarrow x=11$", F_EX, 1), ("1対1  $f(x)=x$", lambda x: x, 2)]
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.4))
    labels = [ketlabel(s) for s in ["00", "01", "10", "11"]]
    for ax, (title, f, n_out) in zip(axs, cases):
        M = 2**n_out
        psi = mp.psi_state(f, 2, n_out)
        rho = mp.partial_trace(mp.density(psi), 4, M, "A")
        C = mp.coefficient_matrix(psi, 4, M)
        assert np.allclose(rho, C @ C.conj().T)  # 部分トレース = C C†（付録・Part III）
        ev = np.sort(np.linalg.eigvalsh(rho))[::-1]
        ax.imshow(rho.real, cmap="Blues", vmin=0, vmax=1.0)
        for i in range(4):
            for j in range(4):
                if abs(rho[i, j]) > 1e-12:
                    ax.text(j, i, f"{rho[i, j].real:.2f}", ha="center", va="center", color="w" if rho[i, j].real > 0.45 else "k", fontsize=10)
        ax.set_xticks(range(4))
        ax.set_yticks(range(4))
        ax.set_xticklabels(labels, fontsize=9)
        ax.set_yticklabels(labels, fontsize=9)
        ev_txt = ", ".join(f"{e:.2f}" for e in ev if e > 1e-12)
        ax.set_title(title + "\n" + rf"$\rho_A$ の固有値：{ev_txt}", fontsize=10.5)
        ax.set_xticks(np.arange(-0.5, 4, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, 4, 1), minor=True)
        ax.grid(which="minor", color="#cccccc", lw=0.6)
        ax.tick_params(which="minor", length=0)
    # Part IV の値
    psi = mp.psi_state(F_EX, 2, 1)
    rho = mp.partial_trace(mp.density(psi), 4, 2, "A")
    assert np.allclose(rho, 0.25 * np.array([[1, 1, 1, 0], [1, 1, 1, 0], [1, 1, 1, 0], [0, 0, 0, 1]]))
    assert np.allclose(np.sort(np.linalg.eigvalsh(rho))[::-1][:2], [0.75, 0.25])
    fig.suptitle(r"入力レジスタの縮約密度行列 $\rho_A=\mathrm{Tr}_B|\Psi\rangle\langle\Psi|=CC^\dagger$（結果レジスタをトレースアウト）", fontsize=11.5, y=1.03)
    fig.tight_layout()
    fig.savefig(OUT / "mp07_reduced_states.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp08
def mp08():
    th = np.linspace(0, np.pi, 181)
    coh, p0, ent = [], [], []
    for t_ in th:
        phi = mp.two_qubit_state(t_)
        rho = mp.partial_trace(mp.density(phi), 2, 2, "A")
        coh.append(2 * abs(rho[0, 1]))
        H = mp.hadamard_all(1)
        p0.append((H @ rho @ H.conj().T)[0, 0].real)
        ent.append(mp.entropy_bits(np.linalg.eigvalsh(rho)))
    coh, p0, ent = map(np.array, (coh, p0, ent))
    assert np.allclose(coh, np.abs(np.cos(th))) and np.allclose(p0, (1 + np.cos(th)) / 2)  # Part V の式
    assert np.isclose(ent[90], 1.0) and np.isclose(ent[0], 0.0, atol=1e-9)  # θ=π/2 でベル状態（1 bit）、θ=0 で積状態

    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4), gridspec_kw={"width_ratios": [4.2, 3]})
    ax = axs[0]
    ax.plot(th, p0, color=C_A, lw=2.2, label=r"$H$ をかけて $0$ が出る確率 $\frac{1+\cos\theta}{2}$")
    ax.plot(th, coh, color=C_B, lw=2.2, label=r"コヒーレンス $2|\rho_{01}|=|\cos\theta|$")
    ax.plot(th, ent, color=C_BAD, lw=2.2, ls="--", label=r"エンタングルメントエントロピー（bit）")
    ax.set_xticks([0, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi])
    ax.set_xticklabels(["0", r"$\pi/4$", r"$\pi/2$", r"$3\pi/4$", r"$\pi$"])
    ax.set_xlabel(r"結果レジスタの2つの状態の角度 $\theta$（重なり $\langle e_0|e_1\rangle=\cos\theta$）", fontsize=10)
    ax.set_title(r"$|\Phi_\theta\rangle=\frac{1}{\sqrt{2}}\left(|0\rangle|e_0\rangle+|1\rangle|e_1\rangle\right)$：結果レジスタが入力を「覚える」ほど、干渉が消える", fontsize=10.5)
    ax.annotate("積状態（干渉は完全）", xy=(0, 1.0), xytext=(0.05, 1.08), fontsize=9)
    ax.annotate("ベル状態（干渉なし）", xy=(np.pi / 2, 1.0), xytext=(np.pi / 2 - 0.55, 1.08), fontsize=9)
    ax.set_ylim(-0.02, 1.15)
    ax.legend(fontsize=9, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=1)
    ax2 = axs[1]
    probs = []
    for f, n_out in [(lambda x: 0, 1), (F_EX, 1), (lambda x: x, 2)]:
        psi = mp.psi_state(f, 2, n_out)
        rho = mp.partial_trace(mp.density(psi), 4, 2**n_out, "A")
        probs.append(mp.prob_all_zero_after_hadamard(rho, 2))
    assert np.allclose(probs, [1.0, 5 / 8, 0.25])  # Part V の値
    ax2.bar(range(3), probs, color=[C_C, C_B, C_A])
    ax2.axhline(0.25, color=C_GRAY, lw=1.0, ls=":")
    ax2.set_xticks(range(3))
    ax2.set_xticklabels(["定数\n(積状態)", "例\n(エンタングル)", "1対1\n(最大)"], fontsize=9)
    for i, v in enumerate(probs):
        ax2.text(i, v + 0.02, f"{v:.3f}", ha="center", fontsize=10)
    ax2.set_ylim(0, 1.15)
    ax2.set_title(r"入力に $H^{\otimes2}$ をかけて $00$ が出る確率" + "\n" + r"（$\frac{1}{N}\sum_{x,x'}\rho_{xx'}$）", fontsize=10.5)
    fig.tight_layout()
    fig.savefig(OUT / "mp08_interference_visibility.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- パウリ行列の展開（付録A-5-1 の補足）用
I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
PAULI = [("I", I2), ("σx", SX), ("σy", SY), ("σz", SZ)]
PAULI_TEX = [r"$I$", r"$\sigma_x$", r"$\sigma_y$", r"$\sigma_z$"]
C_VAL = {1: "#4a90c9", -1: "#d94c4c", 1j: "#4caf50", -1j: "#a679c6", 0: "#ffffff"}
L_VAL = {1: "1", -1: "−1", 1j: "i", -1j: "−i", 0: "0"}


def _val_key(v):
    for k in C_VAL:
        if abs(v - k) < 1e-12:
            return k
    raise ValueError(v)


def _draw_matrix(ax, M, x0, y0, cell=0.9):
    """2×2 の成分を、値ごとに色分けして描く（左上が (1,1) 成分）。"""
    for a in range(2):
        for b in range(2):
            k = _val_key(M[a, b])
            ax.add_patch(Rectangle((x0 + b * cell, y0 - (a + 1) * cell), cell, cell, fc=C_VAL[k], ec="#444444", lw=1.2))
            ax.text(x0 + (b + 0.5) * cell, y0 - (a + 0.5) * cell, L_VAL[k], ha="center", va="center", fontsize=14, color="white" if k != 0 else "#999999")


# ------------------------------------------------------------------------------------- mp09
def mp09():
    # 本文の式：tr(PQ)=Σ_{a,b} P_{ab} Q_{ba}（成分の積の和）。I と σz、σx と σy で打ち消し合う
    def tr_terms(P, Q):
        return [P[a, b] * Q[b, a] for a in range(2) for b in range(2)]

    assert np.isclose(np.trace(I2 @ SZ), 0) and np.isclose(sum(tr_terms(I2, SZ)), 0)
    assert np.isclose(np.trace(SX @ SY), 0) and np.isclose(sum(tr_terms(SX, SY)), 0)
    assert np.isclose(np.trace(SX @ SX), 2) and np.isclose(sum(tr_terms(SX, SX)), 2)
    # 4つの行列の成分の位置：σz と I は対角だけ、σx と σy は非対角だけ
    assert all(abs(M[0, 1]) < 1e-12 and abs(M[1, 0]) < 1e-12 for M in (I2, SZ))
    assert all(abs(M[0, 0]) < 1e-12 and abs(M[1, 1]) < 1e-12 for M in (SX, SY))

    fig = plt.figure(figsize=(12.5, 6.2))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 12.5)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    ax.text(6.25, 5.95, r"4つの行列 $I,\sigma_x,\sigma_y,\sigma_z$ の成分（色は成分の値）", ha="center", fontsize=13)
    xs = [0.8, 3.9, 7.0, 10.1]
    for x0, (name, M), tex in zip(xs, PAULI, PAULI_TEX):
        _draw_matrix(ax, M, x0, 5.2)
        ax.text(x0 + 0.9, 3.15, tex, ha="center", fontsize=15)
    ax.text(6.25, 2.55, r"積のトレース $\mathrm{tr}(PQ)=\sum_{a,b}P_{ab}Q_{ba}$（$P$ の $(a,b)$ 成分 × $Q$ の $(b,a)$ 成分の和）", ha="center", fontsize=12)
    boxes = [
        (0.4, r"$I$ と $\sigma_z$（どちらも対角）" + "\n" + r"$\mathrm{tr}(I\sigma_z)=1\cdot1+1\cdot(-1)=0$" + "\n符号が逆で打ち消す"),
        (4.5, r"$\sigma_x$ と $\sigma_y$（どちらも非対角）" + "\n" + r"$\mathrm{tr}(\sigma_x\sigma_y)=1\cdot i+1\cdot(-i)=0$" + "\n位相が逆で打ち消す"),
        (8.6, r"同じ行列どうし" + "\n" + r"$\mathrm{tr}(\sigma_x\sigma_x)=1\cdot1+1\cdot1=2$" + "\n同じ向きで足し合わさる"),
    ]
    for x0, text in boxes:
        ax.add_patch(FancyBboxPatch((x0, 0.55), 3.7, 1.3, boxstyle="round,pad=0.05", fc="#f4f6fb", ec="#555555", lw=1.2))
        ax.text(x0 + 1.85, 1.2, text, ha="center", va="center", fontsize=11)
    fig.savefig(OUT / "mp09_pauli_components.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp10
def mp10():
    mats = [SX, SY, SZ]
    # 積の表：本文の表と一致（行が左、列が右）
    expected = {
        (0, 0): "I", (0, 1): "iσz", (0, 2): "-iσy",
        (1, 0): "-iσz", (1, 1): "I", (1, 2): "iσx",
        (2, 0): "iσy", (2, 1): "-iσx", (2, 2): "I",
    }
    base = {"σx": SX, "σy": SY, "σz": SZ}

    def parse(lab):
        if lab == "I":
            return I2
        if lab.startswith("-i"):
            return -1j * base[lab[2:]]
        return 1j * base[lab[1:]]

    prod_tr = np.zeros((3, 3))
    for (a, b), lab in expected.items():
        assert np.allclose(mats[a] @ mats[b], parse(lab))
        prod_tr[a, b] = np.trace(mats[a] @ mats[b]).real
    assert np.allclose(prod_tr, 2 * np.eye(3))  # 対角は tr(I)=2、非対角は tr(±iσ)=0
    gram = np.array([[np.trace(P @ Q).real for _, Q in PAULI] for _, P in PAULI])
    assert np.allclose(gram, 2 * np.eye(4))  # 内積の表：2δ_{jk}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.0), gridspec_kw=dict(width_ratios=[1.15, 1]))
    # (a) 積の表
    ax1.set_xlim(0, 3)
    ax1.set_ylim(3, 0)
    pretty = {"I": r"$I$", "iσz": r"$i\sigma_z$", "-iσy": r"$-i\sigma_y$", "-iσz": r"$-i\sigma_z$", "iσx": r"$i\sigma_x$", "iσy": r"$i\sigma_y$", "-iσx": r"$-i\sigma_x$"}
    for (a, b), lab in expected.items():
        diag = a == b
        ax1.add_patch(Rectangle((b, a), 1, 1, fc="#4a90c9" if diag else "#f1dcb0", ec="#444444", lw=1.2))
        ax1.text(b + 0.5, a + 0.42, pretty[lab], ha="center", va="center", fontsize=17, color="white" if diag else "k")
        ax1.text(b + 0.5, a + 0.78, f"tr = {int(prod_tr[a, b])}", ha="center", va="center", fontsize=10.5, color="white" if diag else "#555555")
    ax1.set_xticks([0.5, 1.5, 2.5])
    ax1.set_xticklabels([r"$\sigma_x$", r"$\sigma_y$", r"$\sigma_z$"], fontsize=13)
    ax1.set_yticks([0.5, 1.5, 2.5])
    ax1.set_yticklabels([r"$\sigma_x$", r"$\sigma_y$", r"$\sigma_z$"], fontsize=13)
    ax1.xaxis.tick_top()
    ax1.set_title(r"(a) 積 $\sigma_j\sigma_k$（行が左、列が右）と、そのトレース", fontsize=11.5, pad=28)
    for s in ax1.spines.values():
        s.set_visible(False)
    # (b) 内積の表
    ax2.imshow(gram, cmap="Blues", vmin=0, vmax=2.6)
    for a in range(4):
        for b in range(4):
            ax2.text(b, a, f"{int(gram[a, b])}", ha="center", va="center", fontsize=15, color="white" if gram[a, b] > 1 else "#999999")
    ax2.set_xticks(range(4))
    ax2.set_xticklabels(PAULI_TEX, fontsize=13)
    ax2.set_yticks(range(4))
    ax2.set_yticklabels(PAULI_TEX, fontsize=13)
    ax2.xaxis.tick_top()
    ax2.set_title(r"(b) 内積の表 $\mathrm{tr}(P_jP_k)=2\delta_{jk}$（対角だけ $2$）", fontsize=11.5, pad=28)
    fig.tight_layout()
    fig.savefig(OUT / "mp10_pauli_inner_product.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp11
def mp11():
    # 例：M=[[1,2],[3,4]]。c0=tr(M)/2。M−c0 I はトレースが 0 で、I と直交する
    M = np.array([[1, 2], [3, 4]], dtype=complex)
    c0 = np.trace(M) / 2
    R = M - c0 * I2
    assert np.isclose(c0, 2.5) and np.isclose(np.trace(R), 0)
    assert np.isclose(np.trace(I2 @ R), 0)  # tr(I R)=0：I と直交
    # R は σx, σy, σz の組み合わせで書ける（係数は ½tr(σR)）
    coef = [np.trace(P @ R) / 2 for P in (SX, SY, SZ)]
    assert np.allclose(R, sum(c * P for c, P in zip(coef, (SX, SY, SZ))))
    assert 4 == 3 + 1

    fig, ax = plt.subplots(figsize=(10.5, 6.0))
    ax.set_xlim(-0.8, 10.2)
    ax.set_ylim(-0.7, 6.4)
    ax.axis("off")
    # トレースが 0 の行列の空間（3次元）：平面で表す
    ax.add_patch(plt.Polygon([[0.5, 1.2], [8.6, 1.2], [9.8, 2.9], [1.7, 2.9]], fc="#fff1d6", ec="#e67e00", lw=1.6, alpha=0.9))
    ax.text(2.75, 1.4, r"トレースが $0$ の行列の部分空間（次元 3）" + "\n" + r"$\{\,a_x\sigma_x+a_y\sigma_y+a_z\sigma_z\,\}$", ha="center", va="bottom", fontsize=11.5)
    # I の軸（1次元）
    ax.annotate("", xy=(5.1, 6.0), xytext=(5.1, 2.05), arrowprops=dict(arrowstyle="-|>", lw=2.4, color=C_A))
    ax.text(5.35, 5.8, r"$I$ の方向（次元 1）", color=C_A, fontsize=12, va="top")
    ax.text(3.4, 4.0, r"$\mathrm{tr}(I\sigma_j)=0$" + "\n（平面と直交）", color=C_A, fontsize=11, va="center", ha="center")
    # M とその成分
    px, py = 7.6, 4.6
    ax.annotate("", xy=(px, py), xytext=(5.1, 2.05), arrowprops=dict(arrowstyle="-|>", lw=2.6, color=C_BAD))
    ax.text(px + 0.15, py, r"$M$", color=C_BAD, fontsize=16, va="center")
    ax.plot([px, px], [py, 2.05], color=C_GRAY, lw=1.0, ls=":")
    ax.plot([px, 5.1], [2.05, 2.05], color=C_GRAY, lw=1.0, ls=":")
    ax.text(px + 0.12, 3.3, r"$c_0I$" + "\n" + r"$c_0=\frac{1}{2}\mathrm{tr}(M)$", fontsize=11, color=C_BAD, va="center")
    ax.text(6.4, 1.85, "平面の中の成分" + "\n" + r"（$\mathrm{tr}=0$）", fontsize=10.5, color="#555555", ha="center", va="top")
    ax.text(5.1, 0.0, r"全体：$\mathbb{C}^{2\times2}$ の次元は 4 ＝ 3（トレース $0$ の部分空間）＋ 1（$I$）" + "\n" + r"3つ（$\sigma_x,\sigma_y,\sigma_z$）だけでは、平面の外（$\mathrm{tr}(M)\neq0$）の $M$ を書けない。$I$ も含めた4つで全体を張れる", ha="center", va="top", fontsize=11.5)
    fig.savefig(OUT / "mp11_pauli_dimension.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp12
def mp12():
    # 数値例（本文）：|Φ>=(3,4)/5、K0=diag(1,1/2)、K1=diag(0,√3/2)。X=ΣKρK†、Y=ρ
    phi = np.array([3, 4]) / 5
    rho = np.outer(phi, phi.conj()).astype(complex)
    K0 = np.diag([1, 0.5]).astype(complex)
    K1 = np.diag([0, np.sqrt(3) / 2]).astype(complex)
    assert np.allclose(K0.conj().T @ K0 + K1.conj().T @ K1, np.eye(2))
    X = K0 @ rho @ K0.conj().T + K1 @ rho @ K1.conj().T
    Y = rho
    assert np.allclose(X * 25, [[9, 6], [6, 16]]) and np.allclose(Y * 25, [[9, 12], [12, 16]])
    cX = np.array([np.trace(P @ X).real / 2 for _, P in PAULI])
    cY = np.array([np.trace(P @ Y).real / 2 for _, P in PAULI])
    assert np.allclose(cX, [1 / 2, 6 / 25, 0, -7 / 50])  # (c0, cx, cy, cz)
    assert np.allclose(cY, [1 / 2, 12 / 25, 0, -7 / 50])
    # 係数から元の行列に戻る（展開の式）
    assert np.allclose(sum(c * P for c, (_, P) in zip(cX, PAULI)), X)
    assert np.allclose(sum(c * P for c, (_, P) in zip(cY, PAULI)), Y)
    D = X - Y
    cD = cX - cY
    assert np.allclose(cD, [0, -6 / 25, 0, 0])  # D=-(6/25)σx：σx の係数だけが違う
    assert np.allclose(D, -6 / 25 * SX)

    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    w = 0.36
    xs = np.arange(4)
    ax.bar(xs - w / 2, cX, w, color=C_A, label=r"$X=\sum_mK_m\rho K_m^\dagger$（測定後、結果を記録しない）")
    ax.bar(xs + w / 2, cY, w, color=C_B, label=r"$Y=\rho$（測定前）")
    for x, a, b in zip(xs, cX, cY):
        ax.text(x - w / 2, a + 0.012 if a >= 0 else a - 0.04, f"{a:.2f}", ha="center", fontsize=10)
        ax.text(x + w / 2, b + 0.012 if b >= 0 else b - 0.04, f"{b:.2f}", ha="center", fontsize=10)
    ax.set_xticks(xs)
    ax.set_xticklabels(PAULI_TEX, fontsize=14)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_ylabel(r"係数 $c_j=\frac{1}{2}\mathrm{tr}(P_jM)$", fontsize=12)
    ax.set_ylim(-0.2, 0.88)
    ax.annotate(r"$\sigma_x$ の係数だけが違う" + "\n" + r"$D=X-Y=-\frac{6}{25}\sigma_x$", xy=(1, 0.46), xytext=(1.9, 0.6), fontsize=11.5, color=C_BAD, arrowprops=dict(arrowstyle="->", color=C_BAD))
    ax.legend(loc="upper left", fontsize=10)
    ax.set_title(r"数値例の $X$ と $Y$ のパウリ展開の係数", fontsize=12.5)
    fig.tight_layout()
    fig.savefig(OUT / "mp12_pauli_coefficients.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp13, mp14
KET0 = np.array([1, 0], dtype=complex)
KET1 = np.array([0, 1], dtype=complex)
KETP = (KET0 + KET1) / np.sqrt(2)
KETM = (KET0 - KET1) / np.sqrt(2)


def _density(ensemble):
    """アンサンブル [(p_j, |ψ_j>), ...] の密度行列 Σ p_j |ψ_j><ψ_j|（式 (A-29)）。"""
    ps = [p for p, _ in ensemble]
    assert np.isclose(sum(ps), 1) and all(p >= 0 for p in ps)
    assert all(np.isclose(np.linalg.norm(v), 1) for _, v in ensemble)
    return sum(p * np.outer(v, v.conj()) for p, v in ensemble)


def _draw_box(ax, x, y, w, h, text, fc, ec, fs=11.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.12", fc=fc, ec=ec, lw=1.6))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs)


def _draw_matrix_text(ax, cx, cy, rows, fs=15, dx=0.5, dy=0.42):
    """2×2 の行列を、数字を並べてかっこで囲んで描く。rows は 2×2 の文字列。"""
    for i in range(2):
        for j in range(2):
            ax.text(cx + (j - 0.5) * dx * 2, cy + (0.5 - i) * dy * 2, rows[i][j], ha="center", va="center", fontsize=fs)
    for s in (-1, 1):
        xb = cx + s * (dx * 2 + 0.05)
        ax.plot([xb, xb], [cy - dy * 1.3, cy + dy * 1.3], color="k", lw=1.4)
        ax.plot([xb, xb - s * 0.12], [cy + dy * 1.3, cy + dy * 1.3], color="k", lw=1.4)
        ax.plot([xb, xb - s * 0.12], [cy - dy * 1.3, cy - dy * 1.3], color="k", lw=1.4)


def mp13():
    # 関係図：アンサンブル → 密度行列 (A-29) → 純粋状態 (A-30) / 混合状態。階数の例（(A-31)〜(A-33)）は、図では示さず、assert でだけ確かめる
    rho_pure = _density([(1.0, KETP)])
    rho_mix = _density([(0.5, KET0), (0.5, KET1)])
    assert np.allclose(rho_pure, np.outer(KETP, KETP.conj()))  # 1 つだけのアンサンブル → |+><+|（(A-30) の形）
    assert np.linalg.matrix_rank(rho_pure) == 1
    assert np.allclose(rho_mix, np.eye(2) / 2) and np.linalg.matrix_rank(rho_mix) == 2  # (A-31)：階数 2

    fig, ax = plt.subplots(figsize=(11.5, 5.4))
    ax.set_xlim(0, 11.5)
    ax.set_ylim(0, 5.4)
    ax.axis("off")
    _draw_box(ax, 0.2, 1.9, 3.0, 1.9, "アンサンブル\n" + r"$\{p_j,\ |\psi_j\rangle\}$" + "\n確率 $p_j$ で状態 $|\\psi_j\\rangle$ を\n用意する混ぜ合わせ", "#e8f1fa", C_A)
    ax.annotate("", xy=(4.3, 2.85), xytext=(3.35, 2.85), arrowprops=dict(arrowstyle="-|>", lw=2.0, color="k"))
    ax.text(3.82, 3.05, "(A-29)", ha="center", fontsize=10.5)
    _draw_box(ax, 4.4, 1.9, 2.9, 1.9, r"密度行列 $\rho_{\mathrm{ens}}$" + "\n" + r"$\rho_{\mathrm{ens}}=\sum_jp_j|\psi_j\rangle\langle\psi_j|$" + "\n（状態を表す行列）", "#fff1d6", C_B)
    ax.annotate("", xy=(8.3, 4.3), xytext=(7.4, 3.5), arrowprops=dict(arrowstyle="-|>", lw=2.0, color=C_C))
    ax.annotate("", xy=(8.3, 1.4), xytext=(7.4, 2.2), arrowprops=dict(arrowstyle="-|>", lw=2.0, color=C_BAD))
    ax.text(7.2, 4.35, r"どれかの $\rho_{\mathrm{pure}}$ と等しい", ha="center", fontsize=10.5, color=C_C)
    ax.text(6.2, 1.0, r"どんな $\rho_{\mathrm{pure}}$ とも等しくない", ha="center", fontsize=10.5, color=C_BAD)
    _draw_box(ax, 8.4, 3.6, 2.9, 1.5, "純粋状態\n" + r"$\rho_{\mathrm{pure}}=|\psi\rangle\langle\psi|$ (A-30)", "#e6f4e6", C_C, fs=11.5)
    _draw_box(ax, 8.4, 0.4, 2.9, 1.5, "混合状態\n状態ベクトルでは書けない", "#fbe6e6", C_BAD, fs=11.5)
    ax.text(0.3, 0.3, "混ぜる状態が 1 つだけ（$p_j=1$）、または全部同じ状態の\nアンサンブルは、純粋状態になる", ha="left", va="center", fontsize=10.5, color="#555555")
    ax.set_title("アンサンブル、密度行列、純粋状態、混合状態の関係", fontsize=12.5)
    fig.savefig(OUT / "mp13_ensemble_pure_mixed.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def mp14():
    # 多対一：3 つのアンサンブルから 2 つの密度行列（本文の (A-31) の ½I と、|+><+|）。内部の名前 E1〜E3 は、図・本文では ア・イ・ウ
    ens = {
        "E1": [(1.0, KETP)],
        "E2": [(0.5, KET0), (0.5, KET1)],
        "E3": [(0.5, KETP), (0.5, KETM)],
    }
    rho = {k: _density(v) for k, v in ens.items()}
    assert np.allclose(rho["E1"], np.array([[1, 1], [1, 1]]) / 2)
    assert np.allclose(rho["E2"], np.eye(2) / 2)  # (A-31)
    assert np.allclose(rho["E3"], rho["E2"])  # 別のアンサンブルが同じ密度行列
    assert not np.allclose(rho["E1"], rho["E2"])
    pur = {k: np.trace(r @ r).real for k, r in rho.items()}  # tr(ρ²)：純粋 1、混合 1 未満
    assert np.isclose(pur["E1"], 1) and np.isclose(pur["E2"], 0.5) and np.isclose(pur["E3"], 0.5)
    rk = {k: np.linalg.matrix_rank(r) for k, r in rho.items()}
    assert rk == {"E1": 1, "E2": 2, "E3": 2}
    # 区別できない：どんな観測量でも期待値が同じ（E2 と E3）
    rng = np.random.default_rng(0)
    for _ in range(5):
        A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        A = A + A.conj().T
        assert np.isclose(np.trace(rho["E2"] @ A), np.trace(rho["E3"] @ A))

    fig, ax = plt.subplots(figsize=(11.5, 5.6))
    ax.set_xlim(0, 11.5)
    ax.set_ylim(-0.4, 6.0)
    ax.axis("off")
    labels = [
        (4.4, r"ア：$\{1:\ |+\rangle\}$" + "\n1 つだけ"),
        (2.7, r"イ：$\{\frac{1}{2}:\ |0\rangle,\ \frac{1}{2}:\ |1\rangle\}$"),
        (1.0, r"ウ：$\{\frac{1}{2}:\ |+\rangle,\ \frac{1}{2}:\ |-\rangle\}$"),
    ]
    for y, t in labels:
        _draw_box(ax, 0.2, y - 0.5, 4.2, 1.0, t, "#e8f1fa", C_A, fs=11.5)
    ax.text(2.3, 5.65, "アンサンブル（状態の作り方）", ha="center", fontsize=12, color=C_A)
    ax.text(9.1, 5.65, "密度行列（状態）", ha="center", fontsize=12, color=C_B)
    # 右：2 つの密度行列
    _draw_box(ax, 7.0, 3.55, 4.2, 1.7, "", "#e6f4e6", C_C)
    _draw_matrix_text(ax, 8.1, 4.4, [["1/2", "1/2"], ["1/2", "1/2"]], fs=13, dx=0.4, dy=0.36)
    ax.text(9.9, 4.55, "純粋状態\n階数 1", ha="center", va="center", fontsize=11)
    _draw_box(ax, 7.0, 0.4, 4.2, 2.3, "", "#fbe6e6", C_BAD)
    _draw_matrix_text(ax, 8.1, 1.55, [["1/2", "0"], ["0", "1/2"]], fs=13, dx=0.4, dy=0.36)
    ax.text(9.9, 1.7, "混合状態\n階数 2", ha="center", va="center", fontsize=11)
    ax.text(9.1, 0.65, "どの観測量でも、イ と ウ の期待値は同じ", ha="center", fontsize=9.5, color="#555555")
    ax.annotate("", xy=(6.95, 4.4), xytext=(4.5, 4.4), arrowprops=dict(arrowstyle="-|>", lw=2.0, color=C_C))
    ax.annotate("", xy=(6.95, 1.9), xytext=(4.5, 2.7), arrowprops=dict(arrowstyle="-|>", lw=2.0, color=C_BAD))
    ax.annotate("", xy=(6.95, 1.5), xytext=(4.5, 1.0), arrowprops=dict(arrowstyle="-|>", lw=2.0, color=C_BAD))
    ax.text(5.75, -0.15, "異なるアンサンブル イ、ウ が、同じ密度行列 $\\frac{1}{2}I$ を作る（多対一）", ha="center", fontsize=11, color=C_BAD)
    ax.set_title("同じ密度行列を作るアンサンブルは、複数ある", fontsize=12.5)
    fig.savefig(OUT / "mp14_ensemble_many_to_one.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp15〜mp17（付録A-5-3）


def _p0(eps, th):
    """誤差のある Z 測定の結果 0 の確率（付録A-5-3：P(0)=(1-ε)cos²(θ/2)+ε sin²(θ/2)）。"""
    K0, _ = mp.unsharp_measurement_kraus(eps)
    return np.array([np.linalg.norm(K0 @ np.array([np.cos(t / 2), np.sin(t / 2)])) ** 2 for t in np.atleast_1d(th)])


def mp15():
    th = np.linspace(0, np.pi, 401)
    eps_list = [0.0, 0.1, 0.3, 0.5]
    cols = [C_A, C_B, C_C, C_GRAY]
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.4))
    for eps, c in zip(eps_list, cols):
        p0 = _p0(eps, th)
        x = np.cos(th / 2) ** 2
        assert np.allclose(p0, (1 - eps) * np.cos(th / 2) ** 2 + eps * np.sin(th / 2) ** 2)  # P(0) の式
        assert np.allclose(p0, eps + (1 - 2 * eps) * x)  # cos² の1次式
        assert np.isclose(p0[0], 1 - eps) and np.isclose(p0[-1], eps)  # 両端：θ=0 で 1-ε、θ=π で ε
        assert p0.min() >= min(eps, 1 - eps) - 1e-12 and p0.max() <= max(eps, 1 - eps) + 1e-12  # 範囲
        lab = rf"$\epsilon={eps:g}$" + ("（通常の $Z$ 測定）" if eps == 0 else "")
        axs[0].plot(th, p0, color=c, lw=2, label=lab)
        axs[1].plot(x, p0, color=c, lw=2, label=lab)
        for ax, xe in ((axs[0], [0, np.pi]), (axs[1], [1, 0])):
            ax.plot(xe, [1 - eps, eps], "o", color=c, ms=6)
    # ε=0.1 の範囲を帯で示す
    for ax, xr in ((axs[0], (0, np.pi)), (axs[1], (0, 1))):
        ax.axhspan(0.1, 0.9, color=C_B, alpha=0.10)
        ax.set_ylim(-0.04, 1.04)
        ax.set_ylabel(r"結果 $0$ の確率 $P(0)$", fontsize=10)
        ax.axhline(0, color="k", lw=0.6)
        ax.axhline(1, color="k", lw=0.6)
    axs[0].set_xticks([0, np.pi / 2, np.pi])
    axs[0].set_xticklabels([r"$0$" + "\n" + r"($|0\rangle$)", r"$\pi/2$", r"$\pi$" + "\n" + r"($|1\rangle$)"])
    axs[0].set_xlabel(r"$\theta$（測定前の状態 $\cos\frac{\theta}{2}|0\rangle+\sin\frac{\theta}{2}|1\rangle$）", fontsize=10)
    axs[0].set_title(r"$\theta$ を横軸に：どの $\theta$ でも $P(0)$ は $\epsilon$ と $1-\epsilon$ の間（帯は $\epsilon=0.1$）", fontsize=10.5)
    axs[1].set_xticks([0, 0.5, 1])
    axs[1].set_xticklabels([r"$0$" + "\n" + r"($\theta=\pi$, $|1\rangle$)", r"$0.5$", r"$1$" + "\n" + r"($\theta=0$, $|0\rangle$)"])
    axs[1].set_xlabel(r"$\cos^2\frac{\theta}{2}$", fontsize=10)
    axs[1].set_title(r"$\cos^2\frac{\theta}{2}$ を横軸に：$P(0)=\epsilon+(1-2\epsilon)\cos^2\frac{\theta}{2}$ は直線", fontsize=10.5)
    axs[0].legend(fontsize=9, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / "mp15_unsharp_p0_range.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def mp16():
    ths = [0, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi]
    names = [r"$0$", r"$\pi/4$", r"$\pi/2$", r"$3\pi/4$", r"$\pi$"]
    cols = [C_A, C_C, C_B, "#9467bd", C_BAD]
    fig, axs = plt.subplots(1, 2, figsize=(11.0, 5.2))
    arc = np.linspace(0, np.pi / 2, 100)
    for ax, eps in zip(axs, [0.0, 0.1]):
        K0, _ = mp.unsharp_measurement_kraus(eps)
        ax.plot(np.cos(arc), np.sin(arc), color=C_GRAY, lw=0.8, ls=":")
        for t, nm, c in zip(ths, names, cols):
            phi = np.array([np.cos(t / 2), np.sin(t / 2)])
            ax.annotate("", xy=phi, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", lw=1.2, color=c, alpha=0.35, ls="--"))
            p0 = np.linalg.norm(K0 @ phi) ** 2
            if p0 < 1e-12:  # ε=0、θ=π：結果 0 は出ない
                assert eps == 0 and np.isclose(t, np.pi)
                ax.text(phi[0] + 0.03, phi[1] + 0.02, "結果 $0$ は出ない", color=c, fontsize=9)
                continue
            post = (K0 @ phi).real / np.sqrt(p0)
            assert np.isclose(np.linalg.norm(post), 1)
            assert np.allclose(post, np.array([np.sqrt(1 - eps) * np.cos(t / 2), np.sqrt(eps) * np.sin(t / 2)]) / np.sqrt(p0))
            if eps == 0:
                assert np.allclose(post, [1, 0])  # 通常の Z 測定：結果 0 のあとは |0>
            else:
                if np.isclose(t, 0):
                    assert np.allclose(post, [1, 0])
                elif np.isclose(t, np.pi):
                    assert np.allclose(post, [0, 1])  # θ=π：|1> のまま
                else:
                    assert post[0] > 0 and post[1] > 0  # 重ね合わせが残る
            if eps > 0:  # ε=0 では、どの θ でも |0> に重なるので、ループのあとに1本だけ描く
                ax.annotate("", xy=post, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", lw=2.2, color=c))
            ax.text(phi[0] * 1.08, phi[1] * 1.08, r"$\theta=$" + nm, color=c, fontsize=9.5, ha="center", va="center")
        if eps == 0:
            ax.annotate("", xy=(1, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", lw=2.6, color="k"))
            ax.text(0.5, 0.05, r"$\theta=0,\pi/4,\pi/2,3\pi/4$ のどれでも $|0\rangle$", ha="center", fontsize=9.5)
        ax.set_xlim(-0.08, 1.3)
        ax.set_ylim(-0.08, 1.2)
        ax.set_aspect("equal")
        ax.axhline(0, color="k", lw=0.6)
        ax.axvline(0, color="k", lw=0.6)
        ax.set_xlabel(r"$|0\rangle$ の係数", fontsize=10)
        ax.set_ylabel(r"$|1\rangle$ の係数", fontsize=10)
        ttl = (r"$\epsilon=0$（通常の $Z$ 測定）：結果 $0$ のあとの状態は $|0\rangle$" if eps == 0
               else r"$\epsilon=0.1$：$0<\theta<\pi$ では $|0\rangle$ の側に倒れ、" + "\n" + r"$|1\rangle$ の係数が残る")
        ax.set_title(ttl, fontsize=10.5)
    axs[0].plot([], [], color=C_GRAY, ls="--", label="測定前の状態")
    axs[0].plot([], [], color=C_GRAY, lw=2.2, label=r"結果 $0$ のあとの状態")
    axs[0].legend(fontsize=9, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / "mp16_unsharp_post_state.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def mp17():
    eps = 0.1
    rho = np.outer(KETP, KETP.conj())
    # 誤差のある Z 測定
    K0, _ = mp.unsharp_measurement_kraus(eps)
    E0_a = K0.conj().T @ K0
    p_a = np.trace(K0 @ rho @ K0.conj().T).real
    rho_a = K0 @ rho @ K0.conj().T / p_a
    # 読み出し誤差の模型
    Q0, Q1 = np.diag([1, 0]).astype(complex), np.diag([0, 1]).astype(complex)
    K01, K02 = np.sqrt(1 - eps) * Q0, np.sqrt(eps) * Q1
    E0_b = K01.conj().T @ K01 + K02.conj().T @ K02
    p_b = np.trace(K01 @ rho @ K01.conj().T + K02 @ rho @ K02.conj().T).real
    rho_b = (K01 @ rho @ K01.conj().T + K02 @ rho @ K02.conj().T) / p_b
    assert np.allclose(E0_a, E0_b) and np.allclose(E0_a, np.diag([0.9, 0.1]))  # 同じ E_0
    assert np.isclose(p_a, 0.5) and np.isclose(p_b, 0.5)  # 同じ確率
    assert np.allclose(rho_a, [[0.9, 0.3], [0.3, 0.1]]) and np.linalg.matrix_rank(rho_a) == 1  # 純粋状態
    assert np.allclose(rho_b, np.diag([0.9, 0.1])) and np.linalg.matrix_rank(rho_b) == 2  # 混合状態

    fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.9))
    mats = [(E0_a.real, r"$E_0$（2つの模型で同じ）" + "\n" + r"$P(0)=\langle+|E_0|+\rangle=0.5$", "#fff1d6"),
            (rho_a.real, "誤差のある $Z$ 測定：結果 $0$ のあとの状態\n純粋状態（階数 $1$）", "#e6f4e6"),
            (rho_b.real, "読み出し誤差の模型：結果 $0$ のあとの状態\n混合状態（階数 $2$）", "#e8f1fa")]
    for ax, (M, ttl, fc) in zip(axs, mats):
        ax.set_xlim(0, 2)
        ax.set_ylim(0, 2)
        ax.set_aspect("equal")
        ax.axis("off")
        for i in range(2):
            for j in range(2):
                v = M[i, j]
                ax.add_patch(Rectangle((j, 1 - i), 1, 1, fc=fc if abs(v) > 1e-12 else "white", ec="k", lw=1.0))
                ax.text(j + 0.5, 1.5 - i, f"{v:.1f}", ha="center", va="center", fontsize=16,
                        color=C_BAD if (i != j and abs(v) > 1e-12) else "k")
        ax.set_title(ttl, fontsize=10.5)
    fig.suptitle(r"測定前の状態 $|+\rangle$、$\epsilon=0.1$：同じ $E_0$・同じ確率でも、結果 $0$ のあとの状態が違う（赤は非対角成分）", fontsize=11)
    fig.tight_layout()
    fig.savefig(OUT / "mp17_readout_vs_unsharp.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp18, mp19
C_BLK = {(0, 0): C_A, (0, 1): C_B, (1, 0): C_C, (1, 1): "#9467bd"}


def _ptrace_panel(ax, d, r, cell_text, fs):
    """dr×dr 行列を、系の添字の組 (k,k') ごとの r×r ブロックに分けて描く。ブロックの対角成分（l=l'）を濃く塗る。"""
    N = d * r
    ax.set_xlim(-1.9, N + 0.1)
    ax.set_ylim(-0.1, N + 0.8)
    ax.set_aspect("equal")
    ax.axis("off")
    for i in range(N):
        for j in range(N):
            k, l = divmod(i, r)
            kp, lp = divmod(j, r)
            diag = l == lp
            ax.add_patch(Rectangle((j, N - 1 - i), 1, 1, fc=C_BLK[(k, kp)], alpha=0.55 if diag else 0.12, ec="none"))
            ax.add_patch(Rectangle((j, N - 1 - i), 1, 1, fc="none", ec="k" if diag else C_GRAY, lw=1.6 if diag else 0.5))
            ax.text(j + 0.5, N - 0.5 - i, cell_text(k, l, kp, lp), ha="center", va="center", fontsize=fs)
    for b in range(d + 1):  # ブロックの境界
        ax.plot([b * r, b * r], [0, N], color="k", lw=2.4)
        ax.plot([0, N], [b * r, b * r], color="k", lw=2.4)
    for i in range(N):
        k, l = divmod(i, r)
        ax.text(-0.15, N - 0.5 - i, f"$({k},{l})$", ha="right", va="center", fontsize=10)
        ax.text(i + 0.5, N + 0.15, f"$({k},{l})$", ha="center", va="bottom", fontsize=10, rotation=0)
    ax.text(-0.15, N + 0.15, r"$(k,l)\backslash(k',l')$", ha="right", va="bottom", fontsize=9.5, color=C_GRAY)
    hs = [Patch(fc=C_BLK[(k, kp)], alpha=0.55, ec="k", label=f"$R^{{({k},{kp})}}$") for k in range(d) for kp in range(d)]
    ax.legend(handles=hs, loc="upper center", bbox_to_anchor=((N / 2 + 1.9) / (N + 2.0), 0.0), ncol=4,
              fontsize=11, frameon=False, handlelength=1.2, columnspacing=1.2, title="ブロック（濃い色はブロックの対角成分 $l=l'$）",
              title_fontsize=10)


def _result_panel(ax, d, entry_text, fs):
    ax.set_xlim(-0.55, d + 0.1)
    ax.set_ylim(-0.1, d + 0.9)
    for k in range(d):
        ax.text(-0.06, d - 0.5 - k, f"$k={k}$", ha="right", va="center", fontsize=10)
    ax.set_aspect("equal")
    ax.axis("off")
    for k in range(d):
        for kp in range(d):
            ax.add_patch(Rectangle((kp, d - 1 - k), 1, 1, fc=C_BLK[(k, kp)], alpha=0.55, ec="k", lw=1.2))
            ax.text(kp + 0.5, d - 0.5 - k, entry_text(k, kp), ha="center", va="center", fontsize=fs)
    for kp in range(d):
        ax.text(kp + 0.5, d + 0.08, f"$k'={kp}$", ha="center", va="bottom", fontsize=10)


def _arrow(ax):
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.annotate("", xy=(0.95, 0.5), xytext=(0.05, 0.5), arrowprops=dict(arrowstyle="-|>", lw=2.2, color="k"))
    ax.text(0.5, 0.54, r"$\mathrm{Tr}_E$", ha="center", va="bottom", fontsize=15)


def mp18():
    d, r = 2, 3
    rng = np.random.default_rng(18)
    w = rng.normal(size=(d, r)) + 1j * rng.normal(size=(d, r))
    w /= np.linalg.norm(w)
    big = np.outer(w.reshape(-1), w.reshape(-1).conj())  # |Ω_m><Ω_m|、行・列の番号は k r + l
    trE = np.array([[np.trace(big[k * r:(k + 1) * r, kp * r:(kp + 1) * r]) for kp in range(d)] for k in range(d)])  # (A-61)
    assert np.allclose(trE, w @ w.conj().T)  # (A-60) の (ρ_m)_{k,k'} = Σ_l w_{k,l} w*_{k',l}

    fig, (ax1, axm, ax2) = plt.subplots(1, 3, figsize=(12.5, 6.2), gridspec_kw=dict(width_ratios=[8.0, 1.2, 2.4]))
    _ptrace_panel(ax1, d, r, lambda k, l, kp, lp: f"$w_{{{k},{l}}}w^*_{{{kp},{lp}}}$", 8.6)
    _result_panel(ax2, d, lambda k, kp: f"$\\mathrm{{tr}}\\,R^{{({k},{kp})}}$\n$=\\sum_l w_{{{k},l}}w^*_{{{kp},l}}$", 10.5)
    _arrow(axm)
    ax1.set_title(r"$|\Omega_m\rangle\langle\Omega_m|$（$d=2$、$r=3$ で $6\times6$）：太線で $3\times3$ のブロックに分ける", fontsize=11)
    ax2.set_title(r"$\mathrm{Tr}_E(|\Omega_m\rangle\langle\Omega_m|)$（$2\times2$）" + "\n成分は、同じ色のブロックの\n濃い成分の和", fontsize=11)
    fig.tight_layout()
    fig.savefig(OUT / "mp18_partial_trace_blocks.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def mp19():
    d = r = 2
    w = np.array([1, 1, 1, 0]) / np.sqrt(3)  # 本文の数値例：w_{0,0}=w_{0,1}=w_{1,0}=1/√3、w_{1,1}=0
    big = np.outer(w, w.conj())
    assert np.allclose(3 * big, [[1, 1, 1, 0], [1, 1, 1, 0], [1, 1, 1, 0], [0, 0, 0, 0]])  # 本文の 4×4 行列
    trE = np.array([[np.trace(big[k * r:(k + 1) * r, kp * r:(kp + 1) * r]) for kp in range(d)] for k in range(d)])  # (A-61)
    assert np.allclose(3 * trE, [[2, 1], [1, 1]])  # 本文の 2×2 行列
    W = w.reshape(d, r)
    assert np.allclose(trE, W @ W.conj().T)  # (A-60)
    A = np.diag([1, -1])
    assert np.isclose(w @ np.kron(A, np.eye(2)) @ w, 1 / 3) and np.isclose(np.trace(trE @ A), 1 / 3)  # 期待値 1/3

    frac = {0: "$0$", 1: r"$\frac{1}{3}$", 2: r"$\frac{2}{3}$"}
    sums = {(0, 0): r"$\frac{1}{3}+\frac{1}{3}$", (0, 1): r"$\frac{1}{3}+0$", (1, 0): r"$\frac{1}{3}+0$", (1, 1): r"$\frac{1}{3}+0$"}
    fig, (ax1, axm, ax2) = plt.subplots(1, 3, figsize=(10.5, 5.2), gridspec_kw=dict(width_ratios=[6.0, 1.2, 2.4]))
    _ptrace_panel(ax1, d, r, lambda k, l, kp, lp: frac[int(round(3 * big[k * r + l, kp * r + lp].real))], 15)
    _result_panel(ax2, d, lambda k, kp: sums[(k, kp)] + "\n" + "$=$" + frac[int(round(3 * trE[k, kp].real))], 13)
    _arrow(axm)
    ax1.set_title(r"数値例の $|\Omega_m\rangle\langle\Omega_m|$（$4\times4$）", fontsize=12)
    ax2.set_title(r"$\mathrm{Tr}_E(|\Omega_m\rangle\langle\Omega_m|)$（$2\times2$）", fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / "mp19_partial_trace_example.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp20
def mp20():
    ket0, ket1 = np.array([1.0, 0.0]), np.array([0.0, 1.0])
    s = ket0 + ket1  # |0>+|1> = (1,1)^T
    two0 = 2 * ket0  # 2|0> = (2,0)^T
    sn = s / np.linalg.norm(s)  # 規格化：(1/√2, 1/√2)^T
    nsq = lambda v: float(np.sum(np.abs(v) ** 2))  # ノルムの2乗＝成分の絶対値の2乗の和
    assert np.isclose(nsq(ket0), 1) and np.isclose(nsq(ket1), 1)  # |0>, |1> ∈ Q
    assert np.isclose(nsq(s), 2) and np.isclose(nsq(two0), 4)  # 本文：ノルムの2乗が 2 と 4（Q に属さない）
    assert np.isclose(nsq(sn), 1) and np.allclose(two0 / 2, ket0)  # 規格化すると Q に戻る
    assert np.isclose(nsq(np.zeros(2)), 0)  # 零ベクトルは Q に属さない

    fig, ax = plt.subplots(figsize=(7.4, 5.6))
    ax.set_xlim(-0.7, 2.6)
    ax.set_ylim(-0.7, 1.75)
    ax.set_aspect("equal")
    ax.set_facecolor("#f3f6fb")
    ax.axhline(0, color=C_GRAY, lw=0.8)
    ax.axvline(0, color=C_GRAY, lw=0.8)
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(th), np.sin(th), color=C_C, lw=2.2, label=r"$\mathcal{Q}$ のうち成分が実数の部分：半径 $1$ の円周")
    arrow = dict(arrowstyle="-|>", lw=1.6, mutation_scale=14)
    # 長い赤の矢印を先に描き、その上に青・緑の矢印を重ねる（同じ向きで重なるため）
    for v, c in [(s, C_BAD), (two0, C_BAD), (ket0, C_A), (ket1, C_A), (sn, C_C)]:
        ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrow, color=c))
    ax.plot([1, 1], [0, 1], [0, 1], [1, 1], color=C_GRAY, lw=0.9, ls=":")
    dash = dict(arrowstyle="-|>", lw=1.3, ls="--", color=C_C, mutation_scale=12)
    ax.annotate("", xy=sn + [0.07, -0.03], xytext=s + [0.05, -0.06], arrowprops=dict(dash, connectionstyle="arc3,rad=-0.6"))
    ax.annotate("", xy=ket0 + [0.06, 0.1], xytext=two0 + [-0.08, 0.1], arrowprops=dict(dash, connectionstyle="arc3,rad=0.35"))
    ax.plot(*np.zeros(2), "o", ms=7, mfc="white", mec="black", zorder=5)
    pts = [(ket0, C_A, r"$|0\rangle=(1,0)^T$", (0.06, -0.17)), (ket1, C_A, r"$|1\rangle=(0,1)^T$", (-0.62, 0.08)),
           (s, C_BAD, r"$|0\rangle+|1\rangle=(1,1)^T$" + "\n" + "ノルムの2乗 $2$", (0.06, 0.04)),
           (two0, C_BAD, r"$2|0\rangle=(2,0)^T$" + "\n" + "ノルムの2乗 $4$", (-0.35, -0.38)),
           (sn, C_C, r"$\frac{1}{\sqrt{2}}(|0\rangle+|1\rangle)$", (-0.62, 0.06))]
    for v, c, txt, off in pts:
        ax.plot(*v, "o", color=c, ms=7, zorder=5)
        ax.text(v[0] + off[0], v[1] + off[1], txt, color=c, fontsize=10.5)
    ax.text(0.04, -0.2, "零ベクトル\n（ノルムの2乗 $0$）", fontsize=9.5, ha="left", va="top")
    ax.text(1.12, 0.66, r"$\sqrt{2}$ で割る（規格化）", color=C_C, fontsize=10)
    ax.text(1.18, 0.38, "$2$ で割る（規格化）", color=C_C, fontsize=10)
    ax.text(2.55, 1.68, "平面全体：線形結合を作る場所" + "\n" + r"（$\mathbb{C}^2$ のうち成分が実数の部分）", fontsize=9.5, ha="right", va="top", color="#3b4a6b")
    ax.set_xlabel(r"第1成分（$|0\rangle$ の係数）")
    ax.set_ylabel(r"第2成分（$|1\rangle$ の係数）")
    ax.legend(loc="lower right", fontsize=9.5, framealpha=0.95)
    ax.set_title(r"$\mathcal{Q}$ の2つのベクトルの線形結合は、$\mathcal{Q}$ から外れることがある", fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / "mp20_state_vectors_not_subspace.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


# ------------------------------------------------------------------------------------- mp21
def mp21():
    # Part XV：連続な f≠0 なら <f,f> ≥ ℓc > 0
    f = lambda t: t - 0.2
    t0 = 0.8
    c = f(t0) ** 2 / 2  # 本文：c = f(t0)^2 / 2
    delta = 0.12
    a, b = max(-1, t0 - delta / 2), min(1, t0 + delta / 2)  # 本文：a=max(-1,t0-δ/2)、b=min(1,t0+δ/2)
    ell = b - a
    assert np.isclose(f(t0) ** 2, 0.36) and np.isclose(c, 0.18) and np.isclose(ell, 0.12)
    assert np.isclose(a, 0.74) and np.isclose(b, 0.86)
    td = np.linspace(t0 - delta, t0 + delta, 4001)[1:-1]
    assert np.all(np.abs(f(td) ** 2 - f(t0) ** 2) < c)  # 本文：|t-t0|<δ で |f(t)^2-f(t0)^2| < c
    assert np.isclose(f(t0 - delta) ** 2, 0.2304) and np.isclose(f(t0 + delta) ** 2, 0.5184)  # 本文：0.2304<f(t)^2<0.5184
    assert np.isclose(0.2304 - 0.36, -0.1296) and np.isclose(0.5184 - 0.36, 0.1584)  # 本文：差は -0.1296 と 0.1584 の間
    tt = np.linspace(a, b, 2001)
    assert np.all(f(tt) ** 2 > c)  # 本文：区間 [a,b] で f(t)^2 > c
    G = lambda x: (x - 0.2) ** 3 / 3  # (t-0.2)^2 の原始関数
    left, mid, right = G(a) - G(-1), G(b) - G(a), G(1) - G(b)
    assert np.isclose(left, 0.628488) and np.isclose(mid, 0.043344) and np.isclose(right, 0.074835, atol=1e-6)  # 本文の3つの値
    assert np.isclose(left + mid + right, 56 / 75)  # <f,f> = 56/75 ≈ 0.746667
    assert mid >= ell * c and np.isclose(ell * c, 0.0216)  # 真ん中の積分 ≥ ℓc

    t = np.linspace(-1, 1, 801)
    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    ax.fill_between(t, 0, f(t) ** 2, color=C_A, alpha=0.12, label=r"$\langle f,f\rangle$（$f(t)^2$ の下の面積の全体）")
    ax.plot(t, f(t) ** 2, color=C_A, lw=2.2, label=r"$f(t)^2=(t-0.2)^2$")
    ax.add_patch(Rectangle((a, 0), ell, c, facecolor="none", edgecolor=C_B, hatch="///", lw=1.6,
                           label=r"高さ $c$、幅 $\ell$ の長方形（面積 $\ell c$）"))
    ax.axhline(c, color=C_B, ls="--", lw=1.0)
    ax.text(-0.98, c + 0.03, r"$c=\frac{f(t_0)^2}{2}=0.18$", color=C_B, fontsize=10.5)
    ax.plot([t0], [f(t0) ** 2], "o", color=C_BAD, ms=7, zorder=5)
    ax.text(t0 - 0.02, f(t0) ** 2 + 0.06, r"$f(t_0)^2=0.36$", color=C_BAD, fontsize=10.5, ha="right")
    ax.plot([0.2], [0], "o", color=C_GRAY, ms=6, zorder=5)
    ax.annotate(r"$f(t)^2=0$ の点（$t=0.2$）" + "\n" + "外の部分は $0$ 以上", xy=(0.2, 0), xytext=(-0.35, 0.55),
                fontsize=10, color="#444444", arrowprops=dict(arrowstyle="->", color="#444444", lw=1))
    ax.annotate("", xy=(a, -0.07), xytext=(b, -0.07), arrowprops=dict(arrowstyle="<->", color=C_B, lw=1.3))
    ax.text((a + b) / 2, -0.15, r"$\ell=b-a=0.12$", color=C_B, ha="center", va="top", fontsize=10.5)
    for x, lab in [(a, r"$a$"), (b, r"$b$"), (t0, r"$t_0$")]:
        ax.axvline(x, color=C_GRAY, lw=0.7, ls=":")
    ax.set_xticks([-1, -0.5, 0, 0.2, 0.5, a, t0, b, 1])
    ax.set_xticklabels(["$-1$", "$-0.5$", "$0$", "$0.2$", "$0.5$", "$a$", "$t_0$", "$b$", "$1$"])
    ax.set_xlim(-1.05, 1.08)
    ax.set_ylim(-0.3, 1.6)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xlabel(r"$t$")
    ax.set_ylabel(r"$f(t)^2$")
    ax.legend(loc="upper center", fontsize=9.5, framealpha=0.95)
    ax.set_title(r"$f\neq0$ が連続なら $\langle f,f\rangle\geq\ell c>0$", fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / "mp21_continuous_norm_positive.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def mp22():
    # Part XV：χ_k(t)=t^k（k=0,1,2）のグラフ。各点 t に1つの値を対応させる
    chis = [(r"$\chi_0(t)=1$", lambda t: np.ones_like(t), C_A),
            (r"$\chi_1(t)=t$", lambda t: t, C_B),
            (r"$\chi_2(t)=t^2$", lambda t: t ** 2, C_C)]
    t0 = 0.5
    vals = [float(g(np.array(t0))) for _, g, _ in chis]
    assert np.allclose(vals, [1.0, 0.5, 0.25])  # 本文の図の説明：t=0.5 での値
    t = np.linspace(-1, 1, 801)
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    for lab, g, col in chis:
        ax.plot(t, g(t), color=col, lw=2.2, label=lab)
    ax.axvline(t0, color=C_GRAY, lw=0.9, ls=":")
    for (lab, g, col), v in zip(chis, vals):
        ax.plot([t0], [v], "o", color=col, ms=7, zorder=5)
        ax.text(t0 + 0.04, v - 0.02, f"${v:g}$", color=col, fontsize=11, va="top")
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlim(-1.05, 1.05)
    ax.set_ylim(-1.15, 1.3)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1])
    ax.set_xlabel(r"$t$")
    ax.set_ylabel("関数の値")
    ax.legend(loc="lower right", fontsize=10.5, framealpha=0.95)
    ax.set_title(r"$\chi_0,\chi_1,\chi_2$ のグラフ（点線は $t=0.5$）", fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / "mp22_power_functions.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def mp23():
    # Part XV：|t| を、χ_k(t)=t^k の直交化で作った e_k で展開した和 s_n=Σ_{k≤n}<e_k,f>e_k
    from numpy.polynomial import Polynomial as P
    from numpy.polynomial import legendre as L
    x1, w1 = L.leggauss(40)  # [-1,1] のガウス求積（40 点で 79 次までの多項式は厳密）
    xg, wg = (x1 + 1) / 2, w1 / 2  # [0,1] のガウス求積

    def ip(p, q):  # 本文の内積 <p,q>=∫_{-1}^1 p q dt（多項式どうし）
        return np.sum(w1 * p(x1) * q(x1))

    nmax = 10
    es = []  # 本文の直交化：y=χ_k-Σ_{i<k}<e_i,χ_k>e_i、e_k=y/√<y,y>
    for k in range(nmax + 1):
        chi = P([0] * k + [1])
        y = chi - sum((ip(ei, chi) * ei for ei in es), P([0]))
        es.append(y / np.sqrt(ip(y, y)))
    assert np.allclose(es[2].coef, np.sqrt(5 / 8) * np.array([-1, 0, 3]))  # 本文：e_2=√(5/8)(3t^2-1)

    def e(k, t):
        return es[k](t)

    # |t| は偶関数：<e_k,|t|> = 2∫_0^1 t e_k(t) dt（k が偶数）、0（k が奇数）
    c = [2 * np.sum(wg * xg * e(k, xg)) if k % 2 == 0 else 0.0 for k in range(nmax + 1)]
    assert np.allclose(c[:3], [1 / np.sqrt(2), 0.0, np.sqrt(10) / 8])  # 本文：<e_0,f>=1/√2、<e_2,f>=(1/2)√(5/8)

    def s(n, t):
        return sum(c[k] * e(k, t) for k in range(n + 1))

    tt = np.linspace(-1, 1, 7)
    assert np.allclose(s(0, tt), 0.5) and np.allclose(s(2, tt), 3 / 16 + 15 / 16 * tt ** 2)  # 本文：s_0、s_2
    err = {n: 2 * np.sum(wg * (xg - s(n, xg)) ** 2) for n in (0, 2, 4, 10)}
    assert np.allclose([err[0], err[2], err[4], err[10]], [1 / 6, 1 / 96, 1 / 384, 147 / 524288])  # 本文の表
    t = np.linspace(-1, 1, 801)
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    ax.plot(t, np.abs(t), color="black", lw=2.6, label=r"$f(t)=|t|$")
    for n, col, ls in [(0, C_GRAY, "--"), (2, C_A, "-"), (4, C_B, "-"), (10, C_C, "-")]:
        ax.plot(t, s(n, t), color=col, lw=1.8, ls=ls, label=rf"$s_{{{n}}}$")
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlim(-1.05, 1.05)
    ax.set_ylim(-0.1, 1.2)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1])
    ax.set_yticks([0, 0.5, 1])
    ax.set_xlabel(r"$t$")
    ax.set_ylabel("関数の値")
    ax.legend(loc="upper center", fontsize=10.5, framealpha=0.95, ncol=5)
    ax.set_title(r"$|t|$ と、$e_0,\dots,e_N$ の和 $s_N$（$N=0,2,4,10$）", fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / "mp23_abs_expansion.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def mp24():
    # Part XV：ワイエルシュトラスの近似定理の証明のバーンスタイン多項式。
    # f(t)=|t|、g(x)=f(2x-1)=|2x-1|、B_n(x)=Σ g(k/n) C(n,k) x^k (1-x)^(n-k)、p(t)=B_n((t+1)/2)
    from math import comb

    def p(n, t):
        x = (t + 1) / 2
        return sum(abs(2 * k / n - 1) * comb(n, k) * x ** k * (1 - x) ** (n - k) for k in range(n + 1))

    t = np.linspace(-1, 1, 2001)
    assert np.allclose(p(2, t), (1 + t ** 2) / 2)  # 本文：n=2 で p(t)=(1+t^2)/2
    for n in (2, 3, 8):  # 本文の (XV-13)・(XV-15)・(XV-16)（x を数点で）
        for x in (0.0, 0.3, 0.71, 1.0):
            b = np.array([comb(n, k) * x ** k * (1 - x) ** (n - k) for k in range(n + 1)])
            k = np.arange(n + 1)
            assert np.isclose(b.sum(), 1) and np.isclose((k * b).sum(), n * x)
            assert np.isclose((k * (k - 1) * b).sum(), n * (n - 1) * x ** 2)
            assert np.isclose(((k / n - x) ** 2 * b).sum(), x * (1 - x) / n)  # (XV-17) の前の等式
            assert ((k / n - x) ** 2 * b).sum() <= 1 / (4 * n) + 1e-12  # (XV-17)
    ns = (2, 8, 32, 128)
    gaps = {n: p(n, t) - np.abs(t) for n in ns}
    assert all(g.min() > -1e-12 for g in gaps.values())  # 差は 0 以上
    assert all(abs(t[g.argmax()]) < 1e-9 for g in gaps.values())  # 差の最大は t=0
    mx = [gaps[n].max() for n in ns]
    # (XV-19d) の厳密値を倍精度に丸め、原点を含む格子での最大値と比較。
    expected = [comb(2 * (n // 2), n // 2) / 4 ** (n // 2) for n in ns]
    np.testing.assert_allclose(mx, expected, rtol=1e-12, atol=0)
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    ax.plot(t, np.abs(t), color="black", lw=2.6, label=r"$f(t)=|t|$")
    for n, col in zip(ns, [C_GRAY, C_A, C_B, C_C]):
        ax.plot(t, p(n, t), color=col, lw=1.8, label=rf"$q={n}$")
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlim(-1.05, 1.05)
    ax.set_ylim(-0.1, 1.2)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1])
    ax.set_yticks([0, 0.5, 1])
    ax.set_xlabel(r"$t$")
    ax.set_ylabel("関数の値")
    ax.legend(loc="upper center", fontsize=10.5, framealpha=0.95, ncol=5)
    ax.set_title(r"$|t|$ と、バーンスタイン多項式から作った $w$（$q=2,8,32,128$）", fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / "mp24_bernstein_abs.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def mp25():
    # Part XV：係数の決め方（横）と組の作り方（縦）で並べた、主な展開の見取り図。
    # (XV-4) の直交展開に加え、(XV-8b)〜(XV-8d) の重み付き射影も太枠で示す。
    # 列：A 微分の値／B 正規直交な組との内積／C 連立方程式・最適化
    # 行：0 式で決まる／1 微分方程式の固有関数／2 データから作る
    # (番号, 名前, 1行目, 2行目, 列, 行, Part XV §3 で比較するか)
    items = [
        (1, "テイラー展開", r"係数 $f^{(k)}(a)/k!$", "点のまわりの近似", "A", 0, True),
        (2, "パデ近似", "有理関数（分数の形）", "微分の値から係数を解く", "A", 0, False),
        (3, "フーリエ級数", r"三角関数、$[-\pi,\pi]$", "熱伝導", "B", 0, True),
        (4, "ルジャンドル展開", r"$[-1,1]$、重み $1$", r"単項式を直交化した $e_k$", "B", 0, True),
        (5, "チェビシェフ展開", r"$[-1,1]$、重み $1/\sqrt{1-t^2}$", "数値計算の関数近似", "B", 0, True),
        (8, "離散フーリエ変換", "有限次元（複素指数）", "MRI の画像再構成", "B", 0, False),
        (9, "離散コサイン変換", r"有限次元、$8\times8$ ブロック", "JPEG", "B", 0, False),
        (10, "直交ウェーブレット", "局在する組（ドブシー）", "ノイズ除去", "B", 0, False),
        (6, "エルミート関数", r"$H_k(t)\,e^{-t^2/2}$、実数全体", "量子の調和振動子", "B", 1, False),
        (7, "球面調和関数", "球面", "水素原子の角度部分", "B", 1, False),
        (11, "主成分分析（PCA）", "共分散行列の固有ベクトル", "固有顔（顔画像）", "B", 2, False),
        (12, "線形最小二乗", "正規直交でない組", "正規方程式を解く", "C", 0, True),
        (13, "スプライン", "局在する区分多項式・有理関数", "CAD（NURBS）", "C", 0, False),
        (14, "辞書学習・圧縮センシング", r"過完備な辞書、$\ell^1$ 最小化", "MRI の高速撮像", "C", 2, False),
        (15, "ニューラルネット", "勾配法（パラメータに非線形）", "連続関数の近似", "C", 2, False),
    ]
    assert sorted(i[0] for i in items) == list(range(1, 16))  # 一覧の15個がすべて載っている
    assert {item[1] for item in items if item[6]} == {
        "テイラー展開", "フーリエ級数", "ルジャンドル展開", "チェビシェフ展開", "線形最小二乗",
    }
    cols = {"A": (0.0, 2.2, 1), "B": (2.4, 7.0, 2), "C": (7.2, 9.9, 1)}  # x0, x1, 横に並べる数
    rows = {0: (3.95, 7.9), 1: (2.55, 3.75), 2: (0.0, 2.35)}  # y0, y1
    face = {"A": "#fde9d9", "B": "#dbe9f6", "C": "#e3f1df"}
    edge = {"A": C_B, "B": C_A, "C": C_C}
    fig, ax = plt.subplots(figsize=(13, 8.4))
    ax.set_xlim(-1.75, 10.0)
    ax.set_ylim(-0.15, 8.8)
    ax.axis("off")
    heads = {"A": "A. 微分の値で決める", "B": "B. 正規直交な組との内積で決める", "C": "C. 連立方程式・最適化で決める"}
    for c, (x0, x1, _) in cols.items():
        ax.add_patch(Rectangle((x0, -0.1), x1 - x0, 8.1, facecolor=face[c], edgecolor="none", alpha=0.45, zorder=0))
        ax.text((x0 + x1) / 2, 8.35, heads[c], ha="center", va="center", fontsize=13, fontweight="bold", color=edge[c])
    ax.text(4.0, 8.72, "係数の決め方 →", ha="center", va="center", fontsize=11, color="#444")
    labels = {0: "組が式で\n決まる", 1: "微分方程式の\n固有関数", 2: "データから\n作る"}
    for r, (y0, y1) in rows.items():
        ax.text(-0.95, (y0 + y1) / 2, labels[r], ha="center", va="center", fontsize=11.5, color="#333")
        if r > 0:
            ax.plot([-1.7, 9.95], [y1 + 0.1, y1 + 0.1], color="#999", lw=0.8, ls=":")
    ax.text(-0.95, 8.35, "組の作り方 ↓", ha="center", va="center", fontsize=11, color="#444")
    cells = {}
    for it in items:
        cells.setdefault((it[4], it[5]), []).append(it)
    bh = 1.05
    for (c, r), its in cells.items():
        x0, x1, ncol = cols[c]
        y0, y1 = rows[r]
        w = (x1 - x0 - 0.15 * (ncol + 1)) / ncol
        nrow = -(-len(its) // ncol)
        gap = ((y1 - y0) - nrow * bh) / (nrow + 1)
        assert gap > 0  # 箱がセルに収まる
        for k, (_, name, l1, l2, _, _, used) in enumerate(its):
            i, j = k % ncol, k // ncol
            bx = x0 + 0.15 + i * (w + 0.15)
            by = y1 - gap - (j + 1) * bh - j * gap
            ax.add_patch(FancyBboxPatch((bx, by), w, bh, boxstyle="round,pad=0.02,rounding_size=0.08",
                                        facecolor="white", edgecolor=edge[c], lw=2.6 if used else 1.1, zorder=2))
            ax.text(bx + w / 2, by + bh * 0.74, name, ha="center", va="center", fontsize=11.5, fontweight="bold", zorder=3)
            ax.text(bx + w / 2, by + bh * 0.44, l1, ha="center", va="center", fontsize=9.5, zorder=3)
            ax.text(bx + w / 2, by + bh * 0.17, l2, ha="center", va="center", fontsize=9.5, color="#555", zorder=3)
    ax.text(9.9, -0.42, "太枠　この節で比べる五つの方法", ha="right", va="center", fontsize=9.5, color="#444")
    fig.savefig(OUT / "mp25_expansion_map.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def mp26():
    # Part XV：一様連続性の証明で、悪い区間 J=[τ1,τ2] を重なりのある J^-, J^+ に分ける。
    # J^-=[τ1, τ1+3ℓ/4]、J^+=[τ1+ℓ/4, τ2]。距離が ℓ/4 より小さい2点 τ≤τ' は、
    # τ'≤τ1+3ℓ/4 なら2点とも J^-、τ'>τ1+3ℓ/4 なら τ>τ'-ℓ/4>τ1+ℓ/2 で2点とも J^+ に入る。
    # 横軸は (τ-τ1)/ℓ（0〜1）で描き、目盛りに記号を付ける。
    from fractions import Fraction as Fr

    q1, q2, q3 = Fr(1, 4), Fr(1, 2), Fr(3, 4)
    jm, jp = (Fr(0), q3), (q1, Fr(1))
    assert jm[1] - jm[0] == q3 and jp[1] - jp[0] == q3  # 幅はどちらも 3ℓ/4
    assert (max(jm[0], jp[0]), min(jm[1], jp[1])) == (q1, q3)  # 重なりは [τ1+ℓ/4, τ1+3ℓ/4]
    cases = [  # (τ, τ', 入る区間)
        (Fr(40, 100), Fr(58, 100), "J-"),
        (Fr(70, 100), Fr(88, 100), "J+"),
    ]
    for a, b, which in cases:
        assert 0 <= a <= b <= 1 and b - a < q1  # 距離が ℓ/4 より小さい
        if b <= q3:
            assert which == "J-" and jm[0] <= a and b <= jm[1]
        else:
            assert which == "J+" and a > b - q1 > q2 and jp[0] <= a and b <= jp[1]
    ticks = [0, 0.25, 0.5, 0.75, 1]
    tlabels = [r"$\tau_1$", r"$\tau_1+\frac{1}{4}\ell$", r"$\tau_1+\frac{1}{2}\ell$",
               r"$\tau_1+\frac{3}{4}\ell$", r"$\tau_2$"]
    fig, axes = plt.subplots(3, 1, figsize=(9.0, 6.6), gridspec_kw=dict(height_ratios=[0.8, 1, 1]))
    titles = [r"区間の分け方：$J^-$ と $J^+$（緑の部分が重なり）",
              r"場合1：$\tau'\leq\tau_1+\frac{3}{4}\ell$ なら、2点とも $J^-$ に入る",
              r"場合2：$\tau'>\tau_1+\frac{3}{4}\ell$ なら、$\tau>\tau_1+\frac{1}{2}\ell$ で、2点とも $J^+$ に入る"]
    for k, ax in enumerate(axes):
        ax.set_xlim(-0.06, 1.06)
        ax.set_ylim(-0.5 if k == 0 else -0.95, 1.15)
        ax.axis("off")
        ax.plot([0, 1], [0, 0], color="black", lw=1.6)
        for x, lab in zip(ticks, tlabels):
            ax.plot([x, x], [-0.07, 0.07], color="black", lw=1.2)
            ax.text(x, -0.2, lab, ha="center", va="top", fontsize=10.5)
        ax.set_title(titles[k], fontsize=11.5, loc="left")
        hl = [None, "J-", "J+"][k]
        for (lo, hi), name, col, y in ((jm, r"$J^-$", C_A, 0.72), (jp, r"$J^+$", C_B, 0.38)):
            on = hl is None or (hl == "J-" and col == C_A) or (hl == "J+" and col == C_B)
            ax.add_patch(Rectangle((float(lo), y - 0.1), float(hi - lo), 0.2, color=col,
                                   alpha=0.85 if on else 0.18, lw=0))
            ax.text(float(lo) - 0.015, y, name, ha="right", va="center", fontsize=12,
                    color=col if on else C_GRAY)
        if k == 0:
            ax.add_patch(Rectangle((0.25, -0.04), 0.5, 0.08, color=C_C, alpha=0.9, lw=0))
            ax.text(0.5, 0.11, "重なり", ha="center", va="bottom", fontsize=10, color=C_C)
        else:
            a, b, _ = cases[k - 1]
            for x, lab in ((float(a), r"$\tau$"), (float(b), r"$\tau'$")):
                ax.plot([x], [0], "o", color=C_BAD, ms=8, zorder=5)
                ax.text(x, 0.12, lab, ha="center", va="bottom", fontsize=12, color=C_BAD)
            ax.annotate("", xy=(float(b), -0.62), xytext=(float(a), -0.62),
                        arrowprops=dict(arrowstyle="<->", color=C_BAD, lw=1.2))
            ax.text(float(a + b) / 2, -0.67, r"距離 $<\frac{1}{4}\ell$", ha="center", va="top",
                    fontsize=10, color=C_BAD)
            mark = 0.75 if k == 1 else 0.5
            ax.plot([mark, mark], [-0.08, 0.95], color=C_GRAY, ls="--", lw=1)
    fig.tight_layout()
    fig.savefig(OUT / "mp26_overlap_intervals.png", dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)

def _square_partition():
    """Part XVI §1-d。幅を足す順だけを変えたときの二つの有限和を照合する。"""
    from fractions import Fraction as Fr

    edges = [Fr(j, 4) for j in range(-4, 5)]
    heights = [t**2 for t in edges[4:]]
    # リーマン和。連続な放物線の各小区間で、原点に近い方の端点を選ぶ。
    sample = [min((a, b), key=abs) for a, b in zip(edges, edges[1:])]
    areas = [(b - a) * x**2 for a, b, x in zip(edges, edges[1:], sample)]
    # 値の帯を左閉右開とし、最後の帯だけは値 1 を含める。
    # (XVI-0g) の単関数の積分を、帯の端点から独立に計算する。
    lengths = [2 * (b - a) for a, b in zip(edges[4:], edges[5:])]
    grouped = [low * width for low, width in zip(heights, lengths)]
    assert sum(lengths) == 2
    assert areas[1] == areas[6] == Fr(1, 16)
    assert areas[1] + areas[6] == grouped[2] == Fr(1, 8)
    assert sum(areas) == sum(grouped) == Fr(7, 16) < Fr(2, 3)
    for t in edges + [(a + b) / 2 for a, b in zip(edges, edges[1:])]:
        bands = [i for i, (a, b) in enumerate(zip(heights, heights[1:]))
                 if a <= t**2 < b or (i == 3 and t**2 == 1)]
        assert len(bands) == 1
        assert (bands == [2]) == (-Fr(3, 4) < t <= -Fr(1, 2) or Fr(1, 2) <= t < Fr(3, 4))
    return np.array(edges, float), np.array(sample, float), np.array(heights, float)


def _square_figure(*, by_value):
    """Part XVI §1-d。同じ座標・曲線で、区間を選ぶ操作と値から戻る操作を比べる。"""
    edges, sample, levels = _square_partition()
    jp = _jp_font()
    ink, axis, guide = "#152C46", "#50687D", "#9FAFBD"
    blue, orange, green = "#245FAD", "#B65115", "#007369"
    with plt.rc_context({"font.family": jp, "mathtext.fontset": "stix", "text.color": ink,
                         "xtick.color": ink, "ytick.color": ink, "axes.edgecolor": axis}):
        fig = plt.figure(figsize=(10.8, 5.1), facecolor="white")
        ax = fig.add_axes([.078, .175, .590, .678])
        ax.set(xlim=(-1.065, 1.065), ylim=(-.018, 1.054))
        ax.spines[["right", "top"]].set_visible(False)
        ax.spines["bottom"].set_position(("data", 0))
        ax.spines["left"].set_bounds(0, 1)
        ax.set_xticks(edges, [r"$-1$", r"$-\frac{3}{4}$", r"$-\frac{1}{2}$", r"$-\frac{1}{4}$",
                              r"$0$", r"$\frac{1}{4}$", r"$\frac{1}{2}$", r"$\frac{3}{4}$", r"$1$"])
        ax.set_yticks(levels[1:], [r"$\frac{1}{16}$", r"$\frac{1}{4}$", r"$\frac{9}{16}$", r"$1$"])
        ax.tick_params(length=3, color=axis, pad=6, labelsize=15)
        ax.text(1.085, 0, "$t$", fontsize=15, ha="left", va="center")
        ax.text(0, .818, r"$f(t)=t^2$", ha="center", fontsize=18)
        t = np.linspace(-1, 1, 801)
        ax.plot(t, t**2, color=ink, lw=2.1, zorder=4)
        # 2枚目は横の帯が隠れないよう、選んだ二つの長方形だけを描く。
        for i, (a, b, x) in enumerate(zip(edges, edges[1:], sample)):
            if by_value and i not in (1, 6):
                continue
            color, fill = "#829AAF", "#E2EAF2"
            if i in (1, 6):
                color, fill = (green, "#9ADCD0") if by_value else (
                    (blue, "#B3D1F6") if i == 1 else (orange, "#FFD3A9"))
            ax.add_patch(Rectangle((a, 0), b - a, x**2, fc=fill, ec=color, lw=1.25, zorder=2))
            if not by_value:
                ax.plot(x, x**2, marker="o", ms=6, mec="white", mfc=color, mew=.9, zorder=6)
                if i in (1, 6):
                    ax.text((a + b) / 2, .118, "$A$" if i == 1 else "$B$", ha="center", va="center",
                            fontsize=16, color=color, zorder=5)
        # 図の右は強調した部分だけの計算。全体の近似値との混同を避ける。
        fig.add_artist(plt.Line2D([.703, .703], [.16, .855], color="#D5DFE6", lw=1.0))

        def caption(y, text, size=12, color=ink, bold=False):
            fig.text(.738, y, text, ha="left", va="center", fontsize=size, color=color,
                     weight="bold" if bold else "normal")

        if by_value:
            title = "ルベーグ積分の近似　値の範囲を四つに分ける"
            for h in levels[1:]:
                ax.hlines(h, -1.065, 1.065, color=green if h in levels[2:4] else guide,
                          ls=(0, (4, 3)), lw=1.05, zorder=1)
            ax.axhspan(levels[2], levels[3], color="#E0F3F0", zorder=0)
            for sign in (-1, 1):
                u = sign * np.linspace(edges[6], edges[7], 121)
                ax.plot(u, u**2, lw=4.1, color=green, zorder=5)
                ax.plot(u, np.zeros_like(u), color=green, lw=4.1, zorder=5)
                for x, center in [(u[0], green), (u[-1], "white")]:
                    ax.plot([x, x], [0, x**2], color=green, ls=":", lw=1.3, zorder=3)
                    ax.plot([x, x], [0, x**2], "o", mfc=center, mec=green, mew=1.5, ms=6,
                            clip_on=False, zorder=6)
            caption(.80, "色の帯に入る条件", 12, green, True)
            caption(.69, r"$\frac{1}{4}\ \leq\ t^2\ <\ \frac{9}{16}$", 20)
            caption(.54, "横軸上の長さの合計", 11, axis)
            caption(.44, r"$\frac{1}{4}+\frac{1}{4}=\frac{1}{2}$", 19)
            caption(.30, "帯の下端の値 × 長さ", 11, green, True)
            caption(.19, r"$\frac{1}{4}\times\frac{1}{2}=\frac{1}{8}$", 21, green)
            key = "●  端を含む　　○  端を含まない　　横軸上の太線が選ばれた範囲"
            name = "mp28_lebesgue_bands.png"
        else:
            title = "リーマン和　横軸の区間を八つに分ける"
            for x in edges:
                ax.vlines(x, 0, 1, color=guide, ls=(0, (3, 4)), lw=.92, zorder=1)
            for i, color in [(1, blue), (6, orange)]:
                ax.hlines(levels[2], edges[i], edges[i + 1], color=color, lw=2, zorder=4)
            caption(.80, "左の長方形 A", 12, blue, True)
            caption(.69, r"$\frac{1}{4}\times\frac{1}{4}=\frac{1}{16}$", 19)
            caption(.54, "右の長方形 B", 12, orange, True)
            caption(.44, r"$\frac{1}{4}\times\frac{1}{4}=\frac{1}{16}$", 19)
            caption(.30, "二つの面積の和", 11, ink, True)
            caption(.19, r"$\frac{1}{16}+\frac{1}{16}=\frac{1}{8}$", 21)
            key = "●  各小区間で選んだ点　　原点に近い端で長方形の高さを決める"
            name = "mp27_riemann_sum.png"

        fig.text(.052, .935, title, ha="left", va="center", fontsize=15, weight="bold")
        fig.text(.372, .048, key, ha="center", va="center", fontsize=10.5, color=axis)
        fig.savefig(OUT / name, dpi=160)
        plt.close(fig)


def mp27():
    _square_figure(by_value=False)


def mp28():
    _square_figure(by_value=True)


# mp29〜35 は横幅をそろえ、白黒でも値・線種・端点で区別できるようにする。
INK, MUTED, RULE = "#142E43", "#4D6372", "#C8D5DD"
TEAL, BLUE, AMBER = "#006E64", "#195DA2", "#AC490F"
MINT, PALE, FOG = "#E2F4EE", "#DDEBFA", "#EEF4F8"


def _panel(name, height, draw):
    with plt.rc_context({"font.family": _jp_font(), "mathtext.fontset": "stix", "text.color": INK,
                         "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": MUTED}):
        fig = plt.figure(figsize=(10.8, height), facecolor="white")
        draw(fig)
        fig.savefig(OUT / name, dpi=200)
        plt.close(fig)


def _label(fig, x, y, text, size=14, color=INK, *, bold=False, center=False):
    fig.text(x, y, text, fontsize=size, ha="center" if center else "left", va="center",
             color=color, weight="bold" if bold else "normal")


def _cell(fig, x, y, w, h, text, bg, color=INK, size=16):
    fig.add_artist(Rectangle((x-w/2, y-h/2), w, h, transform=fig.transFigure,
                             facecolor=bg, edgecolor="white", lw=1.55))
    _label(fig, x, y, text, size, color, center=True)


def mp29():
    """(IX-4), (IX-5)。行全体と一つの列に制限した場合とで分母を比較する。"""
    psi = mp.psi_state(F_EX, 2, 1)
    joint = abs(psi.reshape(4, 2))**2
    assert np.array_equal(4*joint, [[1, 0], [1, 0], [1, 0], [0, 1]])
    assert joint.sum() == 1 and joint[3].sum() == joint[:, 1].sum() == 1/4
    assert joint[3, 1] / joint[:, 1].sum() == 1

    def draw(fig):
        for i, title in enumerate(("$X$", "$Y=0$", "$Y=1$", "行の和")):
            _cell(fig, .081+.106*i, .862, .106, .128, title, FOG, size=14)
        for i, row in enumerate(joint):
            y = .734-.128*i
            bg = MINT if i == 3 else "white"
            _cell(fig, .081, y, .106, .128, "$"+f"{i:02b}$", bg)
            _cell(fig, .187, y, .106, .128, "$1/4$" if row[0] else "$0$", bg)
            _cell(fig, .293, y, .106, .128, "$1/4$" if row[1] else "$0$",
                  TEAL if row[1] else PALE, "white" if row[1] else INK)
            _cell(fig, .399, y, .106, .128, "$1/4$", bg, TEAL if i == 3 else INK)
        for i, val in enumerate(("列の和", "$3/4$", "$1/4$", "$1$")):
            _cell(fig, .081+.106*i, .222, .106, .128, val, PALE if i == 2 else FOG,
                  BLUE if i == 2 else INK, 14 if i == 0 else 16)
        _label(fig, .51, .84, "全試行で、入力が 11 になる確率", 14, TEAL, bold=True)
        _label(fig, .51, .693, r"$P(X=11)=0+1/4=1/4$", 19)
        _label(fig, .51, .46, r"$Y=1$ の試行で、入力が 11 になる確率", 14, BLUE, bold=True)
        _label(fig, .51, .27, r"$P(X=11\mid Y=1)=\dfrac{1/4}{1/4}=1$", 19)
        _label(fig, .50, .068, "表の内側は同時確率です。条件を付けると、分母は青い列の和に変わります。",
               12, MUTED, center=True)

    _panel("mp29_joint_condition.png", 4.4, draw)


def mp30():
    """(XI-3), (XI-9)。同じ関数値を持つ入力間の非対角成分。"""
    rho = mp.reduced_input_state(mp.psi_state(F_EX, 2, 1), 4, 2)
    assert np.array_equal(4*rho, [[1, 1, 1, 0], [1, 1, 1, 0], [1, 1, 1, 0], [0, 0, 0, 1]])
    a = np.ones(4)/2
    assert np.trace(rho) == 1 and a @ rho @ a == 5/8
    assert np.isclose(mp.prob_all_zero_after_hadamard(rho, 2), 5/8)

    def draw(fig):
        _label(fig, .068, .865, r"$\rho_A$", 20, center=True)
        for i in range(4):
            _label(fig, .157+.083*i, .865, "$"+f"{i:02b}$", 15, center=True)
            _label(fig, .068, .724-.166*i, "$"+f"{i:02b}$", 15, center=True)
            for j in range(4):
                bg = TEAL if i == j else MINT if rho[i, j] else FOG
                col = "white" if i == j else TEAL if rho[i, j] else MUTED
                _cell(fig, .157+.083*j, .724-.166*i, .083, .166, "$1/4$" if rho[i, j] else "$0$", bg, col)
        _label(fig, .515, .838, "計算基底では対角成分を読む", 15, TEAL, bold=True)
        _label(fig, .515, .654, r"$P(X=x)=(\rho_A)_{x,x}=1/4$", 19)
        _label(fig, .515, .458, "準備した方向では全成分を足す", 15, BLUE, bold=True)
        _label(fig, .515, .276, r"$\langle a|\rho_A|a\rangle=\dfrac{1}{4}\times(4+6)\times\dfrac{1}{4}=\dfrac{5}{8}$", 19)
        _label(fig, .5, .061, "色の濃い対角の 4 成分に、淡い緑の 6 成分が加わります。灰色の成分は零です。",
               12, MUTED, center=True)

    _panel("mp30_reduced_input.png", 4.45, draw)


def mp31():
    """(XV-26)〜(XV-28)。原点での値と、原点へ近づく極限を分ける。"""
    from fractions import Fraction

    def draw(fig):
        ax, err = [fig.add_axes([x, .238, .397, .573]) for x in (.066, .565)]
        for a in (ax, err):
            a.spines[["top", "right"]].set_visible(False)
            a.tick_params(labelsize=14, width=.8, length=3)
            a.axvline(0, color=RULE, lw=.9, zorder=0)
            a.set_xlabel("$t$", loc="right", fontsize=15, labelpad=-14)
        _label(fig, .265, .922, r"連続な $f_2$ と符号関数", 15, bold=True, center=True)
        _label(fig, .758, .922, r"差の二乗　$(f_j-\mathrm{sgn})^2$", 15, bold=True, center=True)
        ax.set(xlim=(-1.10, 1.15), ylim=(-1.18, 1.18), yticks=[-1, 0, 1])
        ax.set_xticks([-1, -.5, 0, .5, 1], ["$-1$", "$-1/2$", "$0$", "$1/2$", "$1$"])
        ax.axhline(0, color=RULE, lw=.9)
        ax.plot([-1, -.5, .5, 1], [-1, -1, 1, 1], color=TEAL, lw=2.7)
        for sign in (-1, 1):
            ax.plot([0, sign], [sign, sign], ls=(0, (4, 2.5)), lw=2, color=AMBER)
            ax.plot(0, sign, "o", ms=7, mfc="white", mec=AMBER, mew=1.5)
        ax.plot(0, 0, "o", color=INK, ms=6)
        _label(fig, .095, .092, r"実線　$f_2$", 13, TEAL)
        _label(fig, .265, .092, "破線　符号関数", 13, AMBER)
        err.set(xlim=(-.56, .58), ylim=(0, 1.12), yticks=[0, .5, 1])
        err.set_xticks([-.5, -.125, 0, .125, .5], ["$-1/2$", "$-1/8$", "$0$", "$1/8$", "$1/2$"])
        for j, col, fill, denom in [(2, TEAL, MINT, 3), (8, BLUE, PALE, 12)]:
            assert Fraction(2, 3*j) == Fraction(1, denom)
            # (1 - j|t|)^2 の原点は穴。左右の極限から各片を描く。
            u = np.linspace(0, 1/j, 401)
            v = (1-j*u)**2
            assert v[0] == 1 and v[-1] == 0
            assert np.isclose(2*np.trapezoid(v, u), 1/denom, rtol=4e-6)
            for sign in (-1, 1):
                err.fill_between(sign*u, 0, v, color=fill)
                err.plot(sign*u, v, color=col, lw=2.2)
            loc = (-.33, .622) if j == 2 else (.301, .747)
            err.annotate(f"$j={j}$\n面積 $1/{denom}$", xy=((-.5 if j == 2 else .5)/j, .25),
                         xytext=loc, color=col, fontsize=13, ha="center",
                         arrowprops={"arrowstyle": "-", "color": col, "lw": 1.1})
        err.plot(0, 1, "o", mfc="white", mec=INK, mew=1.25, ms=7)
        err.plot(0, 0, "o", color=INK, ms=6, clip_on=False, zorder=4)
        _label(fig, .762, .092, r"原点では $0$、両側からの極限は $1$", 13, MUTED, center=True)

    _panel("mp31_squared_error.png", 4.45, draw)


def mp32():
    """(XVI-20), (XVI-21)。係数の絶対値の二乗と、区間への積分。"""
    import sympy as sp

    t = sp.Symbol("t", real=True)
    f = sp.sqrt(sp.Rational(3, 8)) * (1+sp.I*t)
    basis = (1/sp.sqrt(2), sp.sqrt(sp.Rational(3, 2))*t)
    coeffs = [sp.integrate(u*f, (t, -1, 1)) for u in basis]
    assert sp.expand(sum(c*u for c, u in zip(coeffs, basis)) - f) == 0
    p = [sp.Abs(c)**2 for c in coeffs]
    loc = [sp.integrate(sp.expand(f*sp.conjugate(f)), (t, l, r)) for l, r in ((-1, 0), (0, 1))]
    assert p == [sp.Rational(3, 4), sp.Rational(1, 4)] and loc == [sp.S.Half]*2

    def draw(fig):
        _label(fig, .04, .89, r"同じ状態　$f(t)=\sqrt{3/8}\,(1+it)$", 16, bold=True)
        for y, vals, title, expr, labels, col, shade in [
            (.615, p, "基底への射影", r"$|\langle e_k,f\rangle|^2$", ["k=0", "k=1"], TEAL, MINT),
            (.298, loc, "位置の区間", r"$\int_A |f|^2\,d\lambda$", ["[-1,0)", "[0,1]"], BLUE, PALE),
        ]:
            _label(fig, .04, y+.048, title, 14, col, bold=True)
            _label(fig, .04, y-.064, expr, 16)
            left = .268
            for i, v in enumerate(vals):
                w = .70*float(v)
                _cell(fig, left+w/2, y, w, .207, "$"+labels[i]+r"\quad "+f"{v}$",
                      col if i == 0 else shade, "white" if i == 0 else col, 16)
                left += w
            assert np.isclose(left, .968)
        _label(fig, .268, .078, r"どちらの行も確率の和は $1$。上の行で $k\geq 2$ の確率は零です。", 12, MUTED)

    _panel("mp32_basis_position.png", 3.75, draw)


def mp33():
    """Part XVI §3-b。先頭 N 個の和集合を 1/10 の近くで拡大。"""
    from fractions import Fraction

    a, b = Fraction(1, 10), Fraction(1, 11)
    for n in (9, 10):
        left = min(Fraction(1, k+1) for k in range(2, n+1))
        assert (left < a) == (n == 10)
        assert left == (a if n == 9 else b)

    def draw(fig):
        ax = fig.add_axes([.16, .20, .797, .655])
        ax.set(xlim=(.082, .114), ylim=(0, 1))
        ax.axis("off")
        for x in (a, b):
            ax.axvline(float(x), ls="--", color=RULE, lw=1.1)
            ax.text(float(x), 1.02, "$1/"+str(x.denominator)+"$", fontsize=16, ha="center")
        for n, y, start in [(9, .77, a), (10, .34, b)]:
            ax.text(.0815, y-.066, f"$N={n}$", fontsize=18, va="center", ha="right")
            for x, v, end, col in [(a, y, .0825, TEAL), (start, y-.132, .1136, BLUE)]:
                ax.annotate("", (end, v), (float(x), v),
                            arrowprops={"arrowstyle": "->", "color": col, "lw": 1.9})
                ax.plot(float(x), v, "o", mfc="white", mec=col, mew=1.5, ms=9, zorder=3)
            ax.text(.084, y+.047, "最初の区間", fontsize=12.5, color=TEAL)
            ax.text(.112, y-.24, f"第 {n} 区間", ha="right", fontsize=12.5, color=BLUE)
        ax.add_patch(Rectangle((.0991, .58), .0018, .247, fill=False, color=AMBER, lw=1))
        ax.text(.1017, .702, "抜ける", fontsize=13, color=AMBER, weight="bold")
        ax.plot(float(a), .208, "o", ms=8, color=BLUE)
        ax.text(.09895, .078, "含まれる", ha="right", fontsize=13, weight="bold", color=BLUE)
        _label(fig, .5, .094, r"白丸は端点を含まない印。第 10 区間の左端は $1/11$ なので、$1/10$ は区間の中に入ります。",
               12, MUTED, center=True)

    _panel("mp33_open_cover.png", 3.75, draw)


def mp34():
    """Part XVI §7-b。単調増加列が cs に等しくなった点も A_n に含める。"""
    from fractions import Fraction

    c = Fraction(3, 4)
    n = np.arange(1, 7)
    h = [1-Fraction(1, int(k)) for k in n]
    assert all(0 <= x < 1 for x in h) and h[3] == c
    assert all((x >= c) == (k >= 4) for k, x in enumerate(h, 1))

    def draw(fig):
        ax = fig.add_axes([.135, .225, .54, .683])
        ax.set(xlim=(.45, 6.5), ylim=(0, 1.085), xticks=n)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(labelsize=14, length=3)
        ax.set_yticks([0, .75, 1], ["$0$", "$cs=3/4$", "$s=1$"])
        ax.axhline(1, ls="--", lw=1.45, color=AMBER)
        ax.axhline(float(c), lw=1.35, color=TEAL)
        for k, val in zip(n, h):
            color = TEAL if val >= c else MUTED
            ax.vlines(k, 0, float(val), color=color, lw=1.3, alpha=.65)
            ax.plot(k, float(val), "o", ms=7, color=color, clip_on=False, zorder=4)
        ax.plot(4, .75, "o", ms=14, mfc="none", mec=TEAL)
        ax.set_xlabel("$n$", fontsize=16, loc="right", labelpad=-16)
        _label(fig, .714, .85, r"常に $h_n<s$", 15, AMBER, bold=True)
        _label(fig, .714, .694, r"$n\geq 4$ で $h_n\geq cs$", 15, TEAL, bold=True)
        for k in [3, 4, 5]:
            _label(fig, .744, .505-.112*(k-3), f"$h_{k}={h[k-1]}$", 16, TEAL if k == 4 else INK)
        _label(fig, .5, .064, r"$s=h=1$ と $h_n=1-1/n$ の例。$n=4$ で高さが等しくなり、このときから区間全体が入ります。",
               12, MUTED, center=True)

    _panel("mp34_monotone_threshold.png", 4.0, draw)


def mp35():
    """(XIII-3) と付録A-5-3-3。行 α、列 α' に環境の内積 〈r_{α'}|r_α〉を置く。"""
    records = [np.eye(2), np.array([[1, 1], [0, 0]])]
    factors = [(r.conj().T @ r).T for r in records]
    assert np.array_equal(factors[0], np.eye(2)) and np.array_equal(factors[1], np.ones((2, 2)))
    # 環境ベクトルを各列とし、複素振幅を含む例で部分トレースからも比較。
    c = np.array([1, 1j])/np.sqrt(2)
    for r, inner in zip(records, factors):
        coeffs = np.diag(c) @ r.T
        assert np.allclose(coeffs @ coeffs.conj().T, np.outer(c, c.conj())*inner)

    def draw(fig):
        for x, matrix, color, title, subtitle in [
            (.251, factors[0], TEAL, "直交する記録", "交差項に 0 が掛かる"),
            (.749, factors[1], BLUE, "同じ記録", "交差項にも 1 が掛かる"),
        ]:
            _label(fig, x, .88, title, 16, color, bold=True, center=True)
            for i, row in enumerate(matrix):
                _label(fig, x-.027+.117*i, .712, rf"$\alpha'={i}$", 15, center=True)
                _label(fig, x-.16, .548-.206*i, rf"$\alpha={i}$", 15, center=True)
                for j, elem in enumerate(row):
                    _cell(fig, x-.027+.117*j, .548-.206*i, .117, .206,
                          "$1$" if elem else "$0$", color if i == j else FOG,
                          "white" if i == j else color, 21)
            _label(fig, x, .112, subtitle, 14, color, center=True)

    _panel("mp35_record_overlap.png", 3.45, draw)


FIGS = dict(mp01=mp01, mp02=mp02, mp03=mp03, mp04=mp04, mp05=mp05, mp06=mp06, mp07=mp07, mp08=mp08, mp09=mp09, mp10=mp10, mp11=mp11, mp12=mp12, mp13=mp13, mp14=mp14, mp15=mp15, mp16=mp16, mp17=mp17, mp18=mp18, mp19=mp19, mp20=mp20, mp21=mp21, mp22=mp22, mp23=mp23, mp24=mp24, mp25=mp25, mp26=mp26, mp27=mp27, mp28=mp28, mp29=mp29, mp30=mp30, mp31=mp31, mp32=mp32, mp33=mp33, mp34=mp34, mp35=mp35)

if __name__ == "__main__":
    names = sys.argv[1:] or list(FIGS)
    for n in names:
        FIGS[n]()
        print("saved", n)
