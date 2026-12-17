"""射影演算子による測定確率のノートの検算（本編、付録A〜G）。"""

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import measurement_projection as mp  # noqa: E402

rng = np.random.default_rng(0)


def rand_c(*shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def rand_state(d):
    v = rand_c(d)
    return v / np.linalg.norm(v)


F_EXAMPLE = lambda x: 1 if x == 3 else 0  # ⑧：f(x)=1 ⇔ x=11


# ------------------------------------------------------------- 本編
def test_mixed_product_rule_3_1():
    """(III-1) (A⊗B)(u⊗v) = Au⊗Bv"""
    for m, n in [(2, 2), (2, 4), (4, 2), (3, 5)]:
        A, B = rand_c(m, m), rand_c(n, n)
        u, v = rand_c(m), rand_c(n)
        assert np.allclose(np.kron(A, B) @ np.kron(u, v), np.kron(A @ u, B @ v))


def test_kron_components_and_labels():
    k0, k1 = mp.ket(0, 2), mp.ket(1, 2)
    assert np.allclose(np.kron(k0, k0), [1, 0, 0, 0]) and np.allclose(np.kron(k1, k0), [0, 0, 1, 0])
    a, b, c, d = 0.3, 0.4j, 0.5, 0.6
    assert np.allclose(np.kron([a, b], [c, d]), [a * c, a * d, b * c, b * d])


def test_projector_properties():
    P = mp.proj(3, 4)
    assert np.allclose(P @ P, P) and np.allclose(P.conj().T, P)
    for i in range(4):
        assert np.allclose(P @ mp.ket(i, 4), (1 if i == 3 else 0) * mp.ket(3, 4))


def test_identity_commutes_with_other_register_operator():
    """③-2-6-7：(A⊗I_n)(I_m⊗B) = A⊗B = (I_m⊗B)(A⊗I_n)、一方 X⊗I ≠ I⊗X"""
    for m, n in [(2, 2), (2, 4), (4, 2), (3, 5)]:
        A, B = rand_c(m, m), rand_c(n, n)
        L = np.kron(A, np.eye(n)) @ np.kron(np.eye(m), B)
        R = np.kron(np.eye(m), B) @ np.kron(A, np.eye(n))
        assert np.allclose(L, np.kron(A, B)) and np.allclose(R, np.kron(A, B))
    assert not np.allclose(np.kron(mp.X, mp.I2), np.kron(mp.I2, mp.X))
    assert np.allclose(np.kron(mp.X, mp.I2) @ mp.ket(0, 4), mp.ket(2, 4))  # |00⟩ → |10⟩
    assert np.allclose(np.kron(mp.I2, mp.X) @ mp.ket(0, 4), mp.ket(1, 4))  # |00⟩ → |01⟩
    # A⊗I_m は m² 次元（ここで考える複合系 mn 次元と合わない）
    A = rand_c(2, 2)
    assert np.kron(A, np.eye(2)).shape == (4, 4) and np.kron(A, np.eye(4)).shape == (8, 8)


def test_entangled_state_is_not_product():
    """③-2-6-5：|Φ+⟩ は積状態でない。積状態の判定 w00 w11 = w01 w10"""
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    assert not np.isclose(bell[0] * bell[3], bell[1] * bell[2])
    for _ in range(20):
        w = np.kron(rand_c(2), rand_c(2))
        assert np.isclose(w[0] * w[3], w[1] * w[2])


def test_cnot_is_not_a_tensor_product():
    """③-2-7-2：CNOT = B1⊗B2 と書けない（階数1の分解がない）"""
    # 再配置（Van Loan）：B1⊗B2 の再配置行列は階数 1。CNOT のそれは階数 2。
    def rearranged_rank(B):
        R = B.reshape(2, 2, 2, 2).transpose(0, 2, 1, 3).reshape(4, 4)
        return np.linalg.matrix_rank(R)

    assert rearranged_rank(np.kron(rand_c(2, 2), rand_c(2, 2))) == 1
    assert rearranged_rank(mp.CNOT) == 2
    # 判定の議論そのもの：左上ブロックから B2 ∝ I、右下ブロックから X ∝ I となって矛盾
    assert not np.allclose(mp.X, mp.X[0, 0] * np.eye(2))


def test_mixed_product_of_tensor_products_and_cnot_squared():
    U1, U2, V1, V2 = (rand_c(2, 2) for _ in range(4))
    assert np.allclose(np.kron(U1, U2) @ np.kron(V1, V2), np.kron(U1 @ V1, U2 @ V2))
    assert np.allclose(mp.CNOT @ mp.CNOT, np.eye(4)) and np.allclose(np.kron(mp.I2, mp.I2), np.eye(4))
    assert np.allclose(np.kron(mp.X, mp.I2) @ np.kron(mp.I2, mp.Z), np.kron(mp.X, mp.Z))  # (X⊗I)(I⊗Z)=X⊗Z
    # 付録A-1 の例：CNOT = P0⊗I + P1⊗X（ブロック [[I,0],[0,X]]）、X^2 = I、P0P1 = 0
    P0, P1 = np.diag([1.0, 0.0]).astype(complex), np.diag([0.0, 1.0]).astype(complex)
    assert np.allclose(mp.CNOT, np.kron(P0, mp.I2) + np.kron(P1, mp.X))
    assert np.allclose(mp.CNOT, np.block([[mp.I2, np.zeros((2, 2))], [np.zeros((2, 2)), mp.X]]))
    assert np.allclose(mp.X @ mp.X, mp.I2) and np.allclose(P0 @ P1, 0) and np.allclose(P0 + P1, mp.I2)
    assert np.allclose(np.kron(P0, mp.I2) @ np.kron(P1, mp.X), 0)  # 交差項は 0


def test_born_rule_and_projector_agree_for_random_states():
    """④-7：P(x) = Σ_y |c_xy|² = ‖(P_x⊗I)Φ‖² = ⟨Φ|P_x⊗I|Φ⟩"""
    for N, M in [(4, 2), (2, 4), (4, 4), (3, 5)]:
        phi = rand_state(N * M)
        for x in range(N):
            p1 = mp.prob_input(phi, x, N, M)
            assert np.isclose(p1, mp.prob_input_born(phi, x, N, M))
            assert np.isclose(p1, np.vdot(phi, mp.M_op(x, N, M) @ phi).real)
            Mx = mp.M_op(x, N, M)
            assert np.allclose(Mx.conj().T @ Mx, Mx)  # (P⊗I)†(P⊗I) = P⊗I


def test_inner_product_of_tensor_products_4_2():
    a, b, c, d = (rand_c(3) for _ in range(4))
    assert np.isclose(np.vdot(np.kron(a, b), np.kron(c, d)), np.vdot(a, c) * np.vdot(b, d))


@pytest.mark.parametrize("n_in,n_out", [(2, 1), (3, 2), (1, 1)])
def test_uniform_superposition_gives_one_over_N(n_in, n_out):
    N, M = 2**n_in, 2**n_out
    f = lambda x: (x * 5 + 1) % M  # 任意の関数
    psi = mp.psi_state(f, n_in, n_out)
    for x in range(N):
        assert np.isclose(mp.prob_input(psi, x, N, M), 1 / N)
        v = mp.M_op(x, N, M) @ psi
        assert np.allclose(v, 1 / np.sqrt(N) * np.kron(mp.ket(x, N), mp.ket(f(x), M)))  # ⑤


def test_general_amplitudes_give_alpha_squared():
    """⑦：P(x*) = |α_x*|²（U_f は振幅を変えない）"""
    alpha = rand_c(4)
    alpha /= np.linalg.norm(alpha)
    psi = mp.psi_state(F_EXAMPLE, 2, 1, alpha)
    for x in range(4):
        assert np.isclose(mp.prob_input(psi, x, 4, 2), abs(alpha[x]) ** 2)


def test_example_8():
    """⑧：|Ψ⟩ の成分、M_11 の対角、M_11|Ψ⟩ = ½|111⟩、確率"""
    psi = mp.psi_state(F_EXAMPLE, 2, 1)
    assert np.allclose(psi, 0.5 * np.array([1, 0, 1, 0, 1, 0, 0, 1]))
    M11 = mp.M_op(3, 4, 2)
    assert np.allclose(np.diag(M11), [0, 0, 0, 0, 0, 0, 1, 1]) and np.allclose(M11, np.diag(np.diag(M11)))
    assert np.allclose(M11 @ psi, 0.5 * mp.ket(7, 8))
    assert np.allclose(mp.proj(3, 4), np.diag([0, 0, 0, 1]))
    assert np.allclose([mp.prob_input(psi, x, 4, 2) for x in range(4)], 0.25)


# ------------------------------------------------------------- 付録A
@pytest.mark.parametrize("N,M", [(4, 2), (3, 5)])
def test_projective_measurement_is_complete(N, M):
    ops = [mp.M_op(x, N, M) for x in range(N)]
    assert np.allclose(sum(ops), np.eye(N * M))  # ΣM_x = I
    for x in range(N):
        for xp in range(N):
            assert np.allclose(ops[x] @ ops[xp], (ops[x] if x == xp else 0 * ops[x]))
    phi = rand_state(N * M)
    assert np.isclose(sum(mp.prob_input(phi, x, N, M) for x in range(N)), 1.0)


def test_post_measurement_state_and_repeatability():
    N, M = 4, 2
    phi = rand_state(N * M)
    for x in range(N):
        post, p = mp.post_measurement_state(phi, x, N, M)
        assert np.isclose(np.linalg.norm(post), 1.0)
        post2, p2 = mp.post_measurement_state(post, x, N, M)  # 同じ測定をもう一度：確率 1
        assert np.isclose(p2, 1.0) and np.allclose(post2, post)
        assert all(np.isclose(mp.prob_input(post, xp, N, M), 0) for xp in range(N) if xp != x)


def test_post_measurement_of_example_is_a_product_state():
    psi = mp.psi_state(F_EXAMPLE, 2, 1)
    post, p = mp.post_measurement_state(psi, 3, 4, 2)
    assert np.isclose(p, 0.25) and np.allclose(post, mp.ket(7, 8))  # |11⟩|1⟩
    post0, p0 = mp.post_measurement_state(psi, 0, 4, 2)
    assert np.allclose(post0, mp.ket(0, 8))  # |00⟩|0⟩


def test_general_measurement_kraus_completeness():
    for eps in (0.0, 0.1, 0.3, 0.5):
        K0, K1 = mp.unsharp_measurement_kraus(eps)
        assert np.allclose(K0.conj().T @ K0 + K1.conj().T @ K1, np.eye(2))
        E0 = K0.conj().T @ K0
        assert np.allclose(E0, np.diag([1 - eps, eps]))
        psi = rand_state(2)
        p0 = np.linalg.norm(K0 @ psi) ** 2
        assert np.isclose(p0, (1 - eps) * abs(psi[0]) ** 2 + eps * abs(psi[1]) ** 2)
        assert np.isclose(p0 + np.linalg.norm(K1 @ psi) ** 2, 1.0)
    # ε=0 なら射影測定
    K0, K1 = mp.unsharp_measurement_kraus(0.0)
    assert np.allclose(K0, mp.proj(0, 2)) and np.allclose(K1, mp.proj(1, 2))
    # 射影測定 ≠ 一般の測定：K_0 は ε>0 で射影演算子でない
    K0, _ = mp.unsharp_measurement_kraus(0.1)
    assert not np.allclose(K0 @ K0, K0)


def test_sum_of_kraus_then_product_is_not_identity():
    """ΣK†K = I だが、(ΣK†)(ΣK) = I + 2√(p(1-p)) X"""
    for p in (0.1, 0.3):
        K0, K1 = mp.bit_flip_kraus(p)
        assert np.allclose(K0.conj().T @ K0 + K1.conj().T @ K1, np.eye(2))
        S = K0 + K1
        assert np.allclose(S.conj().T @ S, np.eye(2) + 2 * np.sqrt(p * (1 - p)) * mp.X)
    for gamma in (0.2, 0.7):
        K0, K1 = mp.amplitude_damping_kraus(gamma)
        assert np.allclose(K0.conj().T @ K0 + K1.conj().T @ K1, np.eye(2))
        assert np.allclose(K1.conj().T @ K1, gamma * mp.proj(1, 2))  # γ|1⟩⟨1|


def test_stinespring_form_of_kraus():
    """K_m = ⟨m_E|U|0_E⟩ から ΣK†K = I（U がユニタリなら）"""
    from scipy.stats import unitary_group

    U = unitary_group.rvs(4, random_state=1)  # 系(2) ⊗ 環境(2)
    K = [U.reshape(2, 2, 2, 2)[:, m, :, 0] for m in range(2)]  # 行(系,環境m), 列(系, 環境0)
    assert np.allclose(sum(k.conj().T @ k for k in K), np.eye(2))


# ------------------------------------------------------------- 付録B
def test_result_register_collapse_for_example():
    psi = mp.psi_state(F_EXAMPLE, 2, 1)
    s0, p0 = mp.result_register_collapse(psi, 0, 4, 2)
    s1, p1 = mp.result_register_collapse(psi, 1, 4, 2)
    assert np.isclose(p0, 0.75) and np.isclose(p1, 0.25)
    assert np.allclose(s0, np.array([1, 0, 1, 0, 1, 0, 0, 0]) / np.sqrt(3))  # (|00⟩+|01⟩+|10⟩)|0⟩/√3
    assert np.allclose(s1, mp.ket(7, 8))  # |11⟩|1⟩


def test_result_register_collapse_is_uniform_on_preimage():
    n_in, n_out = 3, 2
    N, M = 2**n_in, 2**n_out
    f = lambda x: (x * x + 1) % M
    alpha = rand_c(N)
    alpha /= np.linalg.norm(alpha)
    psi = mp.psi_state(f, n_in, n_out, alpha)
    for y in range(M):
        pre = [x for x in range(N) if f(x) == y]
        p_expected = sum(abs(alpha[x]) ** 2 for x in pre)
        if p_expected < 1e-12:
            continue
        s, p = mp.result_register_collapse(psi, y, N, M)
        assert np.isclose(p, p_expected)
        expected = np.zeros(N, dtype=complex)
        for x in pre:
            expected[x] = alpha[x]
        assert np.allclose(s, np.kron(expected / np.sqrt(p_expected), mp.ket(y, M)))


def test_rank_of_coefficient_matrix_decides_product_form():
    N = 4
    for name, f, n_out, rank in [("constant", lambda x: 0, 1, 1), ("example", F_EXAMPLE, 1, 2), ("injective", lambda x: x, 2, 4)]:
        M = 2**n_out
        psi = mp.psi_state(f, 2, n_out)
        C = mp.coefficient_matrix(psi, N, M)
        assert np.linalg.matrix_rank(C) == rank, name
    # 階数 1 ⇔ 積状態
    C = np.outer(rand_c(4), rand_c(2))
    psi = C.reshape(-1)
    assert np.linalg.matrix_rank(C) == 1  # 外積は階数 1
    assert np.allclose(psi, np.kron(C[:, 0] / C[0, 0], C[0, :]))  # C = u v^T と書ける
    # 逆向き：積状態 kron(u, v) の係数行列（reshape）は階数 1、ベル状態は階数 2
    u, v = rand_c(4), rand_c(2)
    assert np.linalg.matrix_rank(np.kron(u, v).reshape(4, 2)) == 1
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    assert np.linalg.matrix_rank(bell.reshape(2, 2)) == 2 and abs(np.linalg.det(bell.reshape(2, 2))) > 0.4


def test_schmidt_numbers_of_example_and_entropy():
    psi = mp.psi_state(F_EXAMPLE, 2, 1)
    p = mp.schmidt_probabilities(psi, 4, 2)
    assert np.allclose(sorted(p), [0.25, 0.75])
    assert np.isclose(mp.entropy_bits(p), -(0.75 * np.log2(0.75) + 0.25 * np.log2(0.25)))
    assert np.isclose(mp.entropy_bits(p), 0.8113, atol=1e-4)
    # 定数関数：エントロピー 0、1対1：log2 N = 2 bit（均等な重ね合わせ）
    assert np.isclose(mp.entropy_bits(mp.schmidt_probabilities(mp.psi_state(lambda x: 0, 2, 1), 4, 2)), 0.0)
    assert np.isclose(mp.entropy_bits(mp.schmidt_probabilities(mp.psi_state(lambda x: x, 2, 2), 4, 4)), 2.0)


def test_reduced_state_diagonal_is_input_probability():
    for N, M in [(4, 2), (2, 4)]:
        phi = rand_state(N * M)
        rho = mp.reduced_input_state(phi, N, M)
        assert np.isclose(np.trace(rho), 1.0)
        assert np.allclose(np.diag(rho).real, [mp.prob_input(phi, x, N, M) for x in range(N)])


# ------------------------------------------------------------- 付録C
def test_tensor_product_invariants():
    A, B = rand_c(2, 2), rand_c(3, 3)
    K = np.kron(A, B)
    assert np.isclose(np.trace(K), np.trace(A) * np.trace(B))
    assert np.allclose(K.conj().T, np.kron(A.conj().T, B.conj().T))
    assert np.allclose(K.T, np.kron(A.T, B.T))
    assert np.isclose(np.linalg.det(K), np.linalg.det(A) ** 3 * np.linalg.det(B) ** 2)  # det(A⊗B)=det(A)^n det(B)^m
    ev = sorted(np.linalg.eigvals(K), key=lambda z: (z.real, z.imag))
    ev2 = sorted([a * b for a in np.linalg.eigvals(A) for b in np.linalg.eigvals(B)], key=lambda z: (z.real, z.imag))
    assert np.allclose(ev, ev2)
    from scipy.stats import unitary_group

    U1, U2 = unitary_group.rvs(2, random_state=2), unitary_group.rvs(3, random_state=3)
    W = np.kron(U1, U2)
    assert np.allclose(W.conj().T @ W, np.eye(6))


def test_swap_permutation_turns_a_kron_i_into_i_kron_a():
    """付録A-1 補題7：Π(A⊗I_n)Π^{-1} = I_n⊗A、(A⊗B)(A'⊗B') = AA'⊗BB'（大きさが違う組）、A⊗B の対角化"""
    m, n = 2, 3
    A, B = rand_c(m, m), rand_c(n, n)
    Ap, Bp = rand_c(m, m), rand_c(n, n)
    assert np.allclose(np.kron(A, B) @ np.kron(Ap, Bp), np.kron(A @ Ap, B @ Bp))
    # Π：|k>|l> -> |l>|k>（番号 k*n+l -> l*m+k）
    Pi = np.zeros((m * n, m * n))
    for k in range(m):
        for l in range(n):
            Pi[l * m + k, k * n + l] = 1.0
    assert np.allclose(Pi @ np.kron(A, np.eye(n)) @ np.linalg.inv(Pi), np.kron(np.eye(n), A))
    # det(A⊗I_n) = det(A)^n、det(I_m⊗B) = det(B)^m
    assert np.isclose(np.linalg.det(np.kron(A, np.eye(n))), np.linalg.det(A) ** n)
    assert np.isclose(np.linalg.det(np.kron(np.eye(m), B)), np.linalg.det(B) ** m)
    # 補題6：A=SΛS^{-1}、B=TΘT^{-1} なら A⊗B=(S⊗T)(Λ⊗Θ)(S⊗T)^{-1}
    la, S = np.linalg.eig(A)
    mu, T = np.linalg.eig(B)
    ST = np.kron(S, T)
    assert np.allclose(ST @ np.kron(np.diag(la), np.diag(mu)) @ np.linalg.inv(ST), np.kron(A, B))
    # 補題6（3個）：Au=λu、Bv=μv、Cw=φw なら (A⊗B⊗C)(u⊗v⊗w)=λμφ(u⊗v⊗w)
    Cm = rand_c(2, 2)
    (la3, U3), (mu3, V3), (ph3, W3) = np.linalg.eig(A), np.linalg.eig(B), np.linalg.eig(Cm)
    u3, v3, w3 = U3[:, 0], V3[:, 1], W3[:, 1]
    x3 = np.kron(np.kron(u3, v3), w3)
    assert np.allclose(np.kron(np.kron(A, B), Cm) @ x3, la3[0] * mu3[1] * ph3[1] * x3)
    # 補題2：成分 δδ から I_m⊗I_n = I_mn
    assert np.allclose(np.kron(np.eye(m), np.eye(n)), np.eye(m * n))


def test_result_projectors_and_schmidt_expansion_components():
    """付録B：M'_y の直交・完全性、M_x M'_y = P_x⊗P_y = M'_y M_x、M_x M'_y Φ = c_xy |x>|y>、SVD の成分式とシュミット基底の正規直交性"""
    N, Mdim = 4, 3
    rng = np.random.default_rng(7)
    C = rng.normal(size=(N, Mdim)) + 1j * rng.normal(size=(N, Mdim))
    C /= np.linalg.norm(C)
    Phi = C.reshape(-1)  # 成分 (x, y) の番号は x*Mdim + y
    Px = [np.outer(np.eye(N)[x], np.eye(N)[x]) for x in range(N)]
    Py = [np.outer(np.eye(Mdim)[y], np.eye(Mdim)[y]) for y in range(Mdim)]
    Mp = [np.kron(np.eye(N), q) for q in Py]
    assert np.allclose(sum(Mp), np.eye(N * Mdim))
    for y in range(Mdim):
        for y2 in range(Mdim):
            assert np.allclose(Mp[y] @ Mp[y2], (y == y2) * Mp[y])
        for x in range(N):
            Mx = np.kron(Px[x], np.eye(Mdim))
            assert np.allclose(Mx @ Mp[y], np.kron(Px[x], Py[y]))
            assert np.allclose(Mp[y] @ Mx, np.kron(Px[x], Py[y]))
            ket_xy = np.kron(np.eye(N)[x], np.eye(Mdim)[y])
            assert np.allclose(Mx @ Mp[y] @ Phi, C[x, y] * ket_xy)
    U, s, Vh = np.linalg.svd(C)
    V = Vh.conj().T
    k = len(s)
    recon = sum(s[i] * np.outer(U[:, i], V[:, i].conj()) for i in range(k))
    assert np.allclose(recon, C)  # c_xy = sum_k U_xk s_k conj(V_yk)
    assert np.allclose(U.conj().T @ U, np.eye(N))
    assert np.allclose(V.conj().T @ V, np.eye(Mdim))
    assert np.isclose(np.sum(s**2), 1.0)


def test_partial_trace_note_derivation_steps():
    """部分トレースのノート：Part II の行列単位、ベル状態、基底によらない、Part III の SVD と階数、(III-4)、Part V の |s>、Part VI の K_m"""
    from scipy.stats import unitary_group

    # Part II §1：|x><x'|⊗|y><y'| は、((x,y),(x',y')) 成分だけが 1 の行列（番号は x*n+y）
    m, n = 2, 3
    for x in range(m):
        for xp in range(m):
            for y in range(n):
                for yp in range(n):
                    E = np.outer(np.eye(m)[x], np.eye(m)[xp])
                    F = np.outer(np.eye(n)[y], np.eye(n)[yp])
                    unit = np.zeros((m * n, m * n))
                    unit[x * n + y, xp * n + yp] = 1.0
                    assert np.allclose(np.kron(E, F), unit)
    # Part II §1：ベル状態の部分トレースは I/2
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    assert np.allclose(mp.partial_trace(np.outer(bell, bell.conj()), 2, 2), np.eye(2) / 2)
    # Part II §2 性質2：B の基底を unitary V で取り替えても、トレースは同じ
    Z = rand_c(3, 3)
    V = unitary_group.rvs(3, random_state=5)
    cols = [V[:, k] for k in range(3)]
    assert np.isclose(sum(c.conj() @ Z @ c for c in cols), np.trace(Z))
    # Part III §1、§3：ρ_A = U (S S^T) U†、ρ_B = conj(V)(S^T S)V^T = (C†C)^T、純度の下限（階数 r）
    mm, nn = 4, 3
    C = rand_c(mm, nn)
    C /= np.linalg.norm(C)
    rho = np.outer(C.reshape(-1), C.reshape(-1).conj())
    rho_a = mp.partial_trace(rho, mm, nn, keep="A")
    rho_b = mp.partial_trace(rho, mm, nn, keep="B")
    U, s, Vh = np.linalg.svd(C)
    S = np.zeros((mm, nn))
    S[: len(s), : len(s)] = np.diag(s)
    Vm = Vh.conj().T
    assert np.allclose(rho_a, C @ C.conj().T)
    assert np.allclose(rho_a, U @ (S @ S.T) @ U.conj().T)
    assert np.allclose(rho_b, C.T @ C.conj()) and np.allclose(rho_b, (C.conj().T @ C).T)
    assert np.allclose(rho_b, Vm.conj() @ (S.T @ S) @ Vm.T)
    p = s**2
    r = int(np.sum(p > 1e-12))
    assert np.isclose(np.trace(rho_a @ rho_a).real, np.sum(p**2))
    assert np.sum(p**2) >= 1 / r - 1e-12 and r <= min(mm, nn)
    # Part III §4：ρ_A = Σ_y P(y)|φ_y><φ_y|
    py = np.sum(np.abs(C) ** 2, axis=0)
    mix = sum(py[y] * np.outer(C[:, y] / np.sqrt(py[y]), (C[:, y] / np.sqrt(py[y])).conj()) for y in range(nn))
    assert np.allclose(mix, rho_a)
    # Part V §1：H^{⊗q}|0...0> = |s> = (1/√m)Σ|x>、p_0 = <s|ρ_A|s> = (1/m)Σρ_A
    q = 2
    Hq = mp.hadamard_all(q)
    s_vec = np.ones(2**q) / np.sqrt(2**q)
    assert np.allclose(Hq[:, 0], s_vec)
    phi = rand_state(4 * 2)
    rho_phi = np.outer(phi, phi.conj())
    ra = mp.partial_trace(rho_phi, 4, 2)
    p0_direct = np.vdot(phi, np.kron(np.outer(s_vec, s_vec.conj()), np.eye(2)) @ phi).real
    assert np.isclose(p0_direct, (s_vec.conj() @ ra @ s_vec).real)
    assert np.isclose(p0_direct, np.sum(ra).real / 4)
    # Part VI：K_m = (I⊗<m|) U (I⊗|0>)、ρ⊗|0><0| = (I⊗|0>)ρ(I⊗<0|)、ΣK†K = I
    d, rr = 2, 3
    Uu = unitary_group.rvs(d * rr, random_state=11)
    psi_s = rand_state(d)
    rho_s = np.outer(psi_s, psi_s.conj())
    ket0 = np.eye(rr)[0]
    I_ket0 = np.kron(np.eye(d), ket0.reshape(rr, 1))  # (d*rr) x d
    assert np.allclose(np.kron(rho_s, np.outer(ket0, ket0)), I_ket0 @ rho_s @ I_ket0.conj().T)
    Ks = [np.kron(np.eye(d), np.eye(rr)[k].reshape(1, rr)) @ Uu @ I_ket0 for k in range(rr)]
    assert np.allclose(sum(K.conj().T @ K for K in Ks), np.eye(d))
    full = Uu @ np.kron(rho_s, np.outer(ket0, ket0)) @ Uu.conj().T
    assert np.allclose(mp.partial_trace(full, d, rr, keep="A"), sum(K @ rho_s @ K.conj().T for K in Ks))


def test_trace_of_kraus_form_is_the_outcome_probability():
    """付録A-5-1：tr(|a><b|)=<b|a>、tr(KρK†)=‖KΦ‖²（純粋状態）、混合状態では確率の平均、巡回性、Σ_m tr(K_m ρ K_m†)=1"""
    d = 3
    a, b = rand_c(d), rand_c(d)
    assert np.isclose(np.trace(np.outer(a, b.conj())), np.vdot(b, a))
    # 測定演算子の組：Σ K†K = I（ランダムな等長写像を d×d に分割して作る）
    from scipy.stats import unitary_group

    W = unitary_group.rvs(2 * d, random_state=13)[:, :d]  # (2d)×d、W†W = I
    Ks = [W[:d, :], W[d:, :]]
    assert np.allclose(sum(K.conj().T @ K for K in Ks), np.eye(d))
    # 純粋状態
    phi = rand_state(d)
    rho = np.outer(phi, phi.conj())
    for K in Ks:
        assert np.isclose(np.trace(K @ rho @ K.conj().T).real, np.linalg.norm(K @ phi) ** 2)
        assert np.isclose(np.trace(K @ rho @ K.conj().T), np.trace(K.conj().T @ K @ rho))  # 巡回性
    # 混合状態：確率の平均
    psis = [rand_state(d) for _ in range(3)]
    ps = np.array([0.5, 0.3, 0.2])
    rho_mix = sum(p * np.outer(v, v.conj()) for p, v in zip(ps, psis))
    for K in Ks:
        avg = sum(p * np.linalg.norm(K @ v) ** 2 for p, v in zip(ps, psis))
        assert np.isclose(np.trace(K @ rho_mix @ K.conj().T).real, avg)
    # 確率の和と、平均した状態のトレース
    assert np.isclose(sum(np.trace(K @ rho_mix @ K.conj().T) for K in Ks).real, 1.0)
    assert np.isclose(np.trace(sum(K @ rho_mix @ K.conj().T for K in Ks)).real, 1.0)


def test_numeric_examples_added_to_the_main_note():
    """本編：(III-1) の数値例、(IV-2) の複素ベクトルの例、補題6・7 の例、CNOT の積状態になる入力、B-3 の特異値の関係"""
    X = np.array([[0, 1], [1, 0]])
    Z = np.diag([1, -1])
    u, v = np.array([1, 2]), np.array([3, 4])
    assert np.array_equal(np.kron(u, v), [3, 4, 6, 8])
    assert np.array_equal(np.kron(X, Z) @ np.kron(u, v), [6, -8, 3, -4])
    assert np.array_equal(np.kron(X @ u, Z @ v), [6, -8, 3, -4])
    # (IV-2)
    a, b, c, d = np.array([1, 1j]), np.array([1, 1]), np.array([1, 1]), np.array([2, 1])
    assert np.isclose(np.vdot(a, c) * np.vdot(b, d), 3 - 3j)
    assert np.isclose(np.vdot(np.kron(a, b), np.kron(c, d)), 3 - 3j)
    # 補題6：X の固有ベクトル (1,-1)（固有値 -1）と Z の固有ベクトル (0,1)（固有値 -1）
    u6, v6 = np.array([1, -1]), np.array([0, 1])
    assert np.array_equal(X @ u6, -u6) and np.array_equal(Z @ v6, -v6)
    assert np.array_equal(np.kron(X, Z) @ np.kron(u6, v6), (+1) * np.kron(u6, v6))
    # 補題7
    A, B = np.diag([1, 2]), np.diag([1, 2, 3])
    assert np.array_equal(np.diag(np.kron(A, B)), [1, 2, 3, 2, 4, 6])
    assert np.isclose(np.linalg.det(np.kron(A, B)), 288) and 2**3 * 6**2 == 288
    # CNOT：|0>|0> は積状態のまま、|+>|0> はベル状態になる
    assert np.allclose(mp.CNOT @ np.kron([1, 0], [1, 0]), [1, 0, 0, 0])
    plus = np.array([1, 1]) / np.sqrt(2)
    assert np.allclose(mp.CNOT @ np.kron(plus, [1, 0]), np.array([1, 0, 0, 1]) / np.sqrt(2))
    # B-3：s_k^2 は C†C の固有値、Σ s_k^2 = tr(C†C) = ΣΣ|c|^2、階数 = ゼロでない特異値の個数
    C = rand_c(4, 3)
    C /= np.linalg.norm(C)
    s = np.linalg.svd(C, compute_uv=False)
    assert np.allclose(np.sort(np.linalg.eigvalsh(C.conj().T @ C))[::-1], s**2)
    assert np.isclose(np.sum(s**2), np.trace(C.conj().T @ C).real) and np.isclose(np.sum(s**2), 1.0)
    assert np.linalg.matrix_rank(C) == int(np.sum(s > 1e-12))
    # 零ベクトルの外積は零行列（階数 0）
    assert np.linalg.matrix_rank(np.outer(np.zeros(2), np.zeros(2))) == 0
    # B-3 の表のエントロピー
    H = lambda p: -sum(x * np.log2(x) for x in p if x > 0)
    assert np.isclose(H([0.9, 0.1]), 0.469, atol=1e-3) and np.isclose(H([0.4, 0.3, 0.2, 0.1]), 1.8464, atol=1e-4)
    assert np.isclose(H([0.999, 0.0005, 0.0005]), 0.0124, atol=1e-4) and np.isclose(H([0.5, 0.5]), 1.0)


def test_numeric_examples_added_to_the_partial_trace_note():
    """部分トレース：Part I の数値例、Part III §4 のベル状態の2つの分解、Part IV・V の手計算、Part VI の K_m の例"""
    plus = np.array([1, 1]) / np.sqrt(2)
    minus = np.array([1, -1]) / np.sqrt(2)
    # Part I：|+> の密度行列と tr(ρZ) = <+|Z|+> = 0
    rho = np.outer(plus, plus)
    Z = np.diag([1, -1])
    assert np.isclose(np.trace(rho @ Z), 0) and np.isclose(plus @ Z @ plus, 0) and np.isclose(np.trace(rho), 1)
    # Part III §4：ベル状態の縮約は、Z 基底でも X 基底でも ½I
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    assert np.allclose(mp.partial_trace(np.outer(bell, bell), 2, 2), np.eye(2) / 2)
    assert np.allclose(np.kron(plus, plus) + np.kron(minus, minus), [1, 0, 0, 1])
    assert np.allclose(np.outer(plus, plus) + np.outer(minus, minus), np.eye(2))
    # Part V §2：例の p_0 の手計算 3/4·3/4 + 1/4·1/4 = 5/8
    s = np.ones(4) / 2
    phi0, phi1 = np.array([1, 1, 1, 0]) / np.sqrt(3), np.array([0, 0, 0, 1])
    assert np.isclose(3 / 4 * (s @ phi0) ** 2 + 1 / 4 * (s @ phi1) ** 2, 5 / 8)
    # Part V §3：f(x1 x0) = x0 のとき ρ_A = |+><+|⊗½I、固有値 ½,½,0,0
    psi = mp.psi_state(lambda x: x & 1, 2, 1)
    rho_a = mp.partial_trace(np.outer(psi, psi.conj()), 4, 2)
    assert np.allclose(rho_a, np.kron(np.outer(plus, plus), np.eye(2) / 2))
    assert np.allclose(np.sort(np.linalg.eigvalsh(rho_a))[::-1], [0.5, 0.5, 0, 0])
    # Part VI：U = P0⊗V0 + P1⊗V1、K_m = diag(<m|e0>, <m|e1>)、(ρ')_{01} = ½<e1|e0>、直交なら ρ' = ½I
    th = 0.7
    e0, e1 = np.array([1.0, 0.0]), np.array([np.cos(th), np.sin(th)])

    def rot(e):
        return np.array([[e[0], -e[1]], [e[1], e[0]]])

    P0, P1 = np.diag([1.0, 0.0]), np.diag([0.0, 1.0])
    U = np.kron(P0, rot(e0)) + np.kron(P1, rot(e1))
    Ks = [np.kron(np.eye(2), np.eye(2)[m].reshape(1, 2)) @ U @ np.kron(np.eye(2), np.array([[1.0], [0.0]])) for m in range(2)]
    for m in range(2):
        assert np.allclose(Ks[m], np.diag([e0[m], e1[m]]))
    assert np.allclose(sum(K.T @ K for K in Ks), np.eye(2))
    out = sum(K @ rho @ K.T for K in Ks)
    assert np.isclose(out[0, 1], 0.5 * (e1 @ e0)) and np.allclose(np.diag(out), 0.5)
    e1o = np.array([0.0, 1.0])
    Uo = np.kron(P0, rot(e0)) + np.kron(P1, rot(e1o))
    Ko = [np.kron(np.eye(2), np.eye(2)[m].reshape(1, 2)) @ Uo @ np.kron(np.eye(2), np.array([[1.0], [0.0]])) for m in range(2)]
    assert np.allclose(Ko[0], P0) and np.allclose(Ko[1], P1)
    assert np.allclose(sum(K @ rho @ K.T for K in Ko), np.eye(2) / 2)
    # 純度の上限：Σp² ≤ max p ≤ 1
    p = np.array([0.5, 0.3, 0.2])
    assert np.sum(p**2) <= p.max() <= 1


def test_qiskit_ordering_matches_the_note():
    qc, sv = mp.qiskit_example()
    psi = mp.psi_state(F_EXAMPLE, 2, 1)
    assert np.allclose(sv.data, psi)  # 教科書の「第1」を番号の大きい量子ビットに対応させると、同じベクトル
    # 入力レジスタ（q2, q1）の確率
    probs = sv.probabilities([2, 1])  # 戻り値の添字は q2 + 2*q1（qargs の先頭 q2 が最下位ビット）。一様なので、並び順にはよらない
    assert np.allclose(probs, 0.25)
    # 量子ビット 0 に X → ラベル '01'、ベクトル (0,1,0,0)
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Operator, Statevector

    q = QuantumCircuit(2)
    q.x(0)
    assert np.allclose(Statevector(q).data, [0, 1, 0, 0])
    cx01, cx10 = QuantumCircuit(2), QuantumCircuit(2)
    cx01.cx(0, 1)
    cx10.cx(1, 0)
    assert np.allclose(Operator(cx10).data, mp.CNOT)  # 教科書の CNOT（制御が左）は cx(1, 0)
    assert not np.allclose(Operator(cx01).data, mp.CNOT)
    # M_11 = P_11⊗I_2 を Qiskit の状態に作用させても同じ
    assert np.allclose(mp.M_op(3, 4, 2) @ sv.data, 0.5 * mp.ket(7, 8))


def test_qiskit_single_qubit_gate_positions():
    """付録C-1：q0 に X は I⊗X、q1 に X は X⊗I（教科書の第1 = q1）"""
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Operator, Statevector

    a, b = QuantumCircuit(2), QuantumCircuit(2)
    a.x(0)
    b.x(1)
    assert np.allclose(Operator(a).data, np.kron(mp.I2, mp.X))
    assert np.allclose(Operator(b).data, np.kron(mp.X, mp.I2))
    assert np.allclose(Statevector(b).data, [0, 0, 1, 0])  # |10⟩


# ------------------------------------------------------------- 部分トレース（別ノート）
def test_partial_trace_definition_on_product_operators():
    """Tr_B(X⊗Y) = X tr(Y)、Tr_A(X⊗Y) = tr(X) Y"""
    X_, Y_ = rand_c(3, 3), rand_c(2, 2)
    rho = np.kron(X_, Y_)
    assert np.allclose(mp.partial_trace(rho, 3, 2, "A"), X_ * np.trace(Y_))
    assert np.allclose(mp.partial_trace(rho, 3, 2, "B"), np.trace(X_) * Y_)


def test_expectation_value_needs_only_the_reduced_state():
    """tr[(A⊗I)ρ] = tr[A Tr_B ρ]"""
    for N, M in [(4, 2), (2, 4), (3, 3)]:
        phi = rand_state(N * M)
        rho = mp.density(phi)
        A = rand_c(N, N)
        assert np.isclose(np.trace(np.kron(A, np.eye(M)) @ rho), np.trace(A @ mp.partial_trace(rho, N, M, "A")))


def test_reduced_state_is_C_Cdagger_and_CTCbar():
    for N, M in [(4, 2), (2, 4), (3, 5)]:
        phi = rand_state(N * M)
        C = mp.coefficient_matrix(phi, N, M)
        rho = mp.density(phi)
        assert np.allclose(mp.partial_trace(rho, N, M, "A"), C @ C.conj().T)
        assert np.allclose(mp.partial_trace(rho, N, M, "B"), C.T @ C.conj())
        # 固有値は、Σ s_k²（シュミット係数の2乗）
        ev = np.sort(np.linalg.eigvalsh(C @ C.conj().T))[::-1][: min(N, M)]
        assert np.allclose(ev, np.sort(np.linalg.svd(C, compute_uv=False) ** 2)[::-1])
        assert np.isclose(np.trace(C @ C.conj().T), 1.0)


def test_reduced_state_of_the_example():
    psi = mp.psi_state(F_EXAMPLE, 2, 1)
    rho_a = mp.partial_trace(mp.density(psi), 4, 2, "A")
    expect = 0.25 * np.array([[1, 1, 1, 0], [1, 1, 1, 0], [1, 1, 1, 0], [0, 0, 0, 1]])
    assert np.allclose(rho_a, expect)
    assert np.allclose(np.sort(np.linalg.eigvalsh(rho_a)), [0, 0, 0.25, 0.75])
    rho_b = mp.partial_trace(mp.density(psi), 4, 2, "B")
    assert np.allclose(rho_b, np.diag([0.75, 0.25]))
    # 固有ベクトル：(|00⟩+|01⟩+|10⟩)/√3（固有値 3/4）と |11⟩（固有値 1/4）。付録B-2 の測定後の入力の状態
    s = np.array([1, 1, 1, 0]) / np.sqrt(3)
    assert np.allclose(rho_a @ s, 0.75 * s) and np.allclose(rho_a @ mp.ket(3, 4), 0.25 * mp.ket(3, 4))
    # ρ_A = Σ_y P(y) |φ_y⟩⟨φ_y|
    mix = sum(p * np.outer(v, v.conj()) for v, p in [(s, 0.75), (mp.ket(3, 4), 0.25)])
    assert np.allclose(rho_a, mix)


def test_constant_and_injective_functions():
    rho_const = mp.partial_trace(mp.density(mp.psi_state(lambda x: 0, 2, 1)), 4, 2, "A")
    assert np.allclose(rho_const, np.full((4, 4), 0.25))  # 純粋状態（一様）
    assert np.isclose(np.trace(rho_const @ rho_const), 1.0)
    rho_inj = mp.partial_trace(mp.density(mp.psi_state(lambda x: x, 2, 2)), 4, 4, "A")
    assert np.allclose(rho_inj, np.eye(4) / 4)  # 最大混合状態
    assert np.isclose(np.trace(rho_inj @ rho_inj), 0.25)


def test_interference_after_hadamard_depends_on_the_result_register():
    """入力に H^{⊗2} をかけて 00 が出る確率：定数 1、例 5/8、1対1 1/4"""
    for f, n_out, expect in [(lambda x: 0, 1, 1.0), (F_EXAMPLE, 1, 5 / 8), (lambda x: x, 2, 0.25)]:
        psi = mp.psi_state(f, 2, n_out)
        rho_a = mp.partial_trace(mp.density(psi), 4, 2**n_out, "A")
        p = mp.prob_all_zero_after_hadamard(rho_a, 2)
        assert np.isclose(p, expect)
        assert np.isclose(p, rho_a.sum().real / 4)  # (1/N) Σ ρ_{xx'}
        # 全体の状態に H⊗H⊗I をかけて、入力が 00 になる確率と一致
        H2 = np.kron(mp.hadamard_all(2), np.eye(2**n_out))
        out = H2 @ psi
        assert np.isclose(p, mp.prob_input(out, 0, 4, 2**n_out))


def test_visibility_and_environment_overlap():
    for theta in (0.0, 0.4, 1.0, np.pi / 2, 2.5, np.pi):
        phi = mp.two_qubit_state(theta)
        rho_a = mp.partial_trace(mp.density(phi), 2, 2, "A")
        assert np.isclose(abs(rho_a[0, 1]), abs(np.cos(theta)) / 2)  # コヒーレンス = |⟨e0|e1⟩|/2
        H = mp.hadamard_all(1)
        p0 = (H @ rho_a @ H.conj().T)[0, 0].real
        assert np.isclose(p0, (1 + np.cos(theta)) / 2)
    # θ=π/2：環境が直交 → ρ_A = I/2（ベル状態）
    bell = mp.two_qubit_state(np.pi / 2)
    assert np.allclose(mp.partial_trace(mp.density(bell), 2, 2, "A"), np.eye(2) / 2)


def test_environment_picture_gives_kraus_sum():
    """Tr_E[U(ρ⊗|0⟩⟨0|)U†] = Σ_m K_m ρ K_m†、K_m = ⟨m_E|U|0_E⟩"""
    from scipy.stats import unitary_group

    U = unitary_group.rvs(4, random_state=11)
    K = [U.reshape(2, 2, 2, 2)[:, m, :, 0] for m in range(2)]  # (系, 環境m; 系, 環境0)
    rho = mp.density(rand_state(2))
    big = U @ np.kron(rho, mp.proj(0, 2)) @ U.conj().T
    assert np.allclose(mp.partial_trace(big, 2, 2, "A"), sum(k @ rho @ k.conj().T for k in K))


def test_unsharp_measurement_differs_from_readout_error_after_the_measurement():
    """付録A-5：弱い測定 K_0 と、射影測定＋ラベルの取り違え（確率 ε）は、結果の確率は同じだが、測定後の状態が違う"""
    eps = 0.1
    plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
    K0, _ = mp.unsharp_measurement_kraus(eps)
    v = K0 @ plus
    p0 = float(np.vdot(v, v).real)
    post_weak = np.outer(v, v.conj()) / p0
    # ラベル取り違えの模型：結果ラベル 0 の条件付き状態は (1-ε)|0⟩⟨0| + ε|1⟩⟨1|（|+⟩ では確率 1/2 ずつ）
    P0, P1 = mp.proj(0, 2), mp.proj(1, 2)
    p0_mis = (1 - eps) * np.vdot(plus, P0 @ plus).real + eps * np.vdot(plus, P1 @ plus).real
    post_mis = ((1 - eps) * P0 @ np.outer(plus, plus.conj()) @ P0 + eps * P1 @ np.outer(plus, plus.conj()) @ P1) / p0_mis
    assert np.isclose(p0, p0_mis)
    assert np.allclose(post_mis, np.diag([1 - eps, eps]))
    assert abs(post_weak[0, 1]) > 0.1 and abs(post_mis[0, 1]) < 1e-12  # 弱い測定にはコヒーレンスが残る
    assert np.isclose(abs(post_weak[0, 1]), np.sqrt(eps * (1 - eps)))


def test_rank_is_not_a_measure_of_entanglement():
    """付録B-3：階数は積状態の判定。振幅が偏ると 1対1 でも階数・エントロピーは下がり、階数が大きくてもエントロピーは小さくなりうる"""
    alpha = np.array([np.sqrt(0.9), np.sqrt(0.1), 0, 0], dtype=complex)
    psi = mp.psi_state(lambda x: x, 2, 2, alpha)
    C = mp.coefficient_matrix(psi, 4, 4)
    assert np.linalg.matrix_rank(C) == 2
    assert np.isclose(mp.entropy_bits(mp.schmidt_probabilities(psi, 4, 4)), 0.469, atol=1e-3)
    assert mp.entropy_bits([0.999, 0.0005, 0.0005]) < mp.entropy_bits([0.5, 0.5])


def test_injective_function_rank_counts_nonzero_amplitudes():
    """付録B-3：1対1では階数 = 振幅がゼロでない入力の個数。偏りだけならエントロピーが下がる"""
    alpha = np.sqrt(np.array([0.4, 0.3, 0.2, 0.1]), dtype=complex)
    psi = mp.psi_state(lambda x: x, 2, 2, alpha)
    assert np.linalg.matrix_rank(mp.coefficient_matrix(psi, 4, 4)) == 4
    assert mp.entropy_bits(mp.schmidt_probabilities(psi, 4, 4)) < 2.0
    # 入力が |0⟩ だけなら、非定数の f でも積状態（階数 1）
    psi0 = mp.psi_state(F_EXAMPLE, 2, 1, np.array([1, 0, 0, 0], dtype=complex))
    assert np.linalg.matrix_rank(mp.coefficient_matrix(psi0, 4, 2)) == 1


# ------------------------------------------------------------- Web 版 Codex のレビュー（10/17）の反映
def test_interference_survives_between_inputs_with_the_same_result():
    """f(x1 x0) = x0：結果レジスタとエンタングルしたままでも、上位ビットの干渉は残る"""
    psi = mp.psi_state(lambda x: x & 1, 2, 1)
    out = np.kron(mp.hadamard_all(2), np.eye(2)) @ psi
    assert np.allclose([mp.prob_input(out, x, 4, 2) for x in range(4)], [0.5, 0.5, 0, 0])
    rho_a = mp.partial_trace(mp.density(psi), 4, 2)
    assert np.allclose(np.sort(np.linalg.eigvalsh(rho_a))[::-1][:2], [0.5, 0.5]) and np.linalg.matrix_rank(mp.coefficient_matrix(psi, 4, 2)) == 2
    # |Ψ⟩ = |+⟩_{x1} ⊗ (|00⟩+|11⟩)/√2_{x0 B}
    expected = np.kron(np.array([1, 1]) / np.sqrt(2), np.array([1, 0, 0, 1]) / np.sqrt(2))
    assert np.allclose(psi, expected)


def test_purity_lower_bound_depends_on_the_environment_dimension():
    """純粋状態の縮約：tr ρ_A² ≥ 1/min(N, M)。N=4, M=2 なら下限は 1/2"""
    local = np.random.default_rng(3)
    for N, M in [(4, 2), (2, 4), (4, 4), (3, 5)]:
        low = 10.0
        for _ in range(500):
            v = local.normal(size=N * M) + 1j * local.normal(size=N * M)
            v /= np.linalg.norm(v)
            r = mp.partial_trace(mp.density(v), N, M)
            low = min(low, np.trace(r @ r).real)
            assert np.trace(r @ r).real >= 1 / min(N, M) - 1e-12
        assert low < 1 / min(N, M) + 0.1  # 下限に近い値まで実際に下がる
    # 1対1 の関数（M=4）では、下限 1/N = 1/4 に届く
    r = mp.partial_trace(mp.density(mp.psi_state(lambda x: x, 2, 2)), 4, 4)
    assert np.isclose(np.trace(r @ r).real, 0.25)


def test_readout_error_needs_several_operators_per_outcome():
    """結果 0 に2つの演算子（√(1-ε) P0, √ε P1）：条件付き状態は diag(1-ε, ε)（階数 2）"""
    eps = 0.1
    P0, P1 = mp.proj(0, 2), mp.proj(1, 2)
    ops = {0: [np.sqrt(1 - eps) * P0, np.sqrt(eps) * P1], 1: [np.sqrt(1 - eps) * P1, np.sqrt(eps) * P0]}
    assert np.allclose(sum(k.conj().T @ k for m in ops for k in ops[m]), np.eye(2))
    plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
    rho = np.outer(plus, plus.conj())
    unnorm = sum(k @ rho @ k.conj().T for k in ops[0])
    p0 = np.trace(unnorm).real
    assert np.isclose(p0, 0.5) and np.allclose(unnorm / p0, np.diag([1 - eps, eps]))
    assert np.linalg.matrix_rank(unnorm / p0) == 2  # 単一の K0|+⟩ では表せない
    E0 = sum(k.conj().T @ k for k in ops[0])
    assert np.allclose(E0, np.diag([1 - eps, eps]))


def test_relative_phase_is_not_readable_from_the_environment_alone():
    for phi in (0.0, 0.7, 2.0):
        e0 = np.array([1, 0], dtype=complex)
        e1 = np.array([np.cos(0.9), np.sin(0.9)], dtype=complex)
        v = (np.kron(mp.ket(0, 2), e0) + np.exp(1j * phi) * np.kron(mp.ket(1, 2), e1)) / np.sqrt(2)
        rho_b = mp.partial_trace(mp.density(v), 2, 2, "B")
        assert np.allclose(rho_b, 0.5 * (np.outer(e0, e0.conj()) + np.outer(e1, e1.conj())))


def test_relative_phase_stays_in_the_system_coherence():
    """(ρ_A)_{01} = ½ e^{-iφ} ⟨e1|e0⟩：位相は系の非対角成分に残り、大きさが |⟨e1|e0⟩| 倍になる"""
    e0 = np.array([1, 0], dtype=complex)
    e1 = np.array([np.cos(0.9), np.sin(0.9)], dtype=complex)
    for phi in (0.0, 0.7, 2.0):
        v = (np.kron(mp.ket(0, 2), e0) + np.exp(1j * phi) * np.kron(mp.ket(1, 2), e1)) / np.sqrt(2)
        ra = mp.partial_trace(mp.density(v), 2, 2)
        assert np.isclose(ra[0, 1], 0.5 * np.exp(-1j * phi) * np.vdot(e1, e0))


def test_part8_column_vector_walkthrough():
    """Part VIII §2〜§6：基底の番号 4a+2b+c+1、各項の列ベクトル、M_x の対角、M_x|Ψ⟩ とノルムの2乗"""
    # 番号：|abc⟩ は上から 4a+2b+c+1 番目（0 始まりなら 4a+2b+c）
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                v = np.kron(np.kron(mp.ket(a, 2), mp.ket(b, 2)), mp.ket(c, 2))
                assert np.argmax(v) + 1 == 4 * a + 2 * b + c + 1
    # 4つの項の列ベクトルと、足した結果
    terms = [np.kron(mp.ket(x, 4), mp.ket(1 if x == 3 else 0, 2)) for x in range(4)]
    assert [int(np.argmax(v)) + 1 for v in terms] == [1, 3, 5, 8]
    assert np.allclose(sum(terms) / 2, 0.5 * np.array([1, 0, 1, 0, 1, 0, 0, 1]))
    psi = mp.psi_state(F_EXAMPLE, 2, 1)
    # §4：M_11 の対角と、成分ごとの積
    M11 = mp.M_op(3, 4, 2)
    assert np.allclose(np.diag(M11), [0, 0, 0, 0, 0, 0, 1, 1])
    assert np.allclose(np.diag(M11).real * psi, [0, 0, 0, 0, 0, 0, 0, 0.5])
    # §6：入力 x の項だけを残す M_x と、入力ごとのペア（2個ずつ）の成分
    for x, pos in zip(range(4), [1, 3, 5, 8]):
        v = mp.M_op(x, 4, 2) @ psi
        assert np.allclose(v, 0.5 * mp.ket(pos - 1, 8)) and np.isclose(np.vdot(v, v).real, 0.25)
        pair = psi[2 * x: 2 * x + 2]
        assert np.isclose(np.sum(np.abs(pair) ** 2), 0.25)


@pytest.mark.parametrize("collapse", [mp.post_measurement_state, mp.result_register_collapse])
def test_conditioning_requires_positive_probability(collapse):
    with np.errstate(divide="raise", invalid="raise"):
        with pytest.raises(ValueError, match="確率 0"):
            collapse(mp.ket(0, 4), 1, 2, 2)
        # 小さくても正の確率を許す。位相も含めて全体系の状態を確認する。
        psi = mp.ket(0, 4) + 1e-12j * mp.ket(3, 4)
        state, p = collapse(psi, 1, 2, 2)
        assert np.isclose(p, 1e-24, atol=0)
        np.testing.assert_allclose(state, 1j * mp.ket(3, 4))
        with pytest.raises(FloatingPointError, match="表現範囲"):
            collapse(mp.ket(0, 4) + 1e-200 * mp.ket(3, 4), 1, 2, 2)


def test_candidates_support_and_commuting_registers():
    from itertools import product

    from qiskit.quantum_info import Statevector, partial_trace

    # 候補 00, 01, 11 のうち 01 の振幅は零。10 は候補外。
    alpha = np.array([1, 0, 0, 1j]) / np.sqrt(2)
    for labels in product(range(2), repeat=4):
        psi = mp.psi_state(labels.__getitem__, 2, 1, alpha)
        C = mp.coefficient_matrix(psi, 4, 2)
        assert np.linalg.matrix_rank(C) == len({labels[0], labels[3]})
        sv = Statevector(psi)
        np.testing.assert_allclose(sv.probabilities([1, 2]), [0.5, 0, 0, 0.5])
        reduced = partial_trace(sv, [0]).data
        np.testing.assert_allclose(reduced, mp.reduced_input_state(psi, 4, 2))
        for x, y in product(range(4), range(2)):
            left = mp.M_op(x, 4, 2)
            right = np.kron(np.eye(4), mp.proj(y, 2))
            np.testing.assert_array_equal(left @ right, right @ left)
            joint = abs(alpha[x]) ** 2 if labels[x] == y else 0
            assert np.isclose(np.linalg.norm(left @ right @ psi) ** 2, joint)
            if np.any(right @ psi):
                state, p = mp.result_register_collapse(psi, y, 4, 2)
                assert np.isclose(p * mp.prob_input(state, x, 4, 2), joint)


def test_phase_and_discarded_record_exact():
    from sympy import I, Matrix, Rational, eye, sqrt

    psi = Matrix([1, I]) / sqrt(2)
    rho = psi * psi.H
    P = [Matrix.diag(1, 0), Matrix.diag(0, 1)]
    discarded = sum((q * rho * q for q in P), Matrix.zeros(2))
    assert rho[0, 1] == -I / 2
    assert discarded == eye(2) / 2
    for phase, expected in [(1, Rational(1, 2)), (I, 1), (-I, 0)]:
        detector = Matrix([1, phase]) / sqrt(2)
        assert (detector.H * rho * detector)[0].expand() == expected
        assert (detector.H * discarded * detector)[0].expand() == Rational(1, 2)


def test_same_effects_different_updates_and_dilation():
    from qiskit.quantum_info import Statevector, partial_trace

    ket0 = mp.ket(0, 2)
    plus = mp.hadamard_all(1) @ ket0
    P = [mp.proj(k, 2) for k in range(2)]
    # 系が上位、環境が下位。制御反転後に系だけを反転した装置とも比べる。
    for gate, flip in [(mp.I2, 0), (mp.X, 1)]:
        U = np.kron(gate, mp.I2) @ mp.CNOT
        V = U[:, ::2]
        np.testing.assert_allclose(V.conj().T @ V, mp.I2)
        omega = Statevector(V @ plus)
        np.testing.assert_allclose(omega.probabilities([0]), [0.5, 0.5])
        np.testing.assert_allclose(partial_trace(omega, [0]).data, mp.I2 / 2)
        for m in range(2):
            K = V[m::2, :]
            np.testing.assert_allclose(K.conj().T @ K, P[m])
            state, p = mp.result_register_collapse(omega.data, m, 2, 2)
            assert np.isclose(p, 0.5)
            np.testing.assert_allclose(state, np.kron(mp.ket(m ^ flip, 2), mp.ket(m, 2)))


def test_projection_and_norm_examples_exact():
    import sympy as sp

    t = sp.Symbol("t", real=True)
    f = 1 + sp.I * t
    norm2 = lambda g: sp.integrate(sp.expand(sp.conjugate(g) * g), (t, -1, 1))
    coeffs = []
    residual = f
    for k in range(4):
        e = sp.sqrt(sp.Rational(2 * k + 1, 2)) * sp.legendre(k, t)
        c = sp.integrate(e * f, (t, -1, 1))
        coeffs.append(c)
        residual -= c * e
        assert norm2(residual) == norm2(f) - sum(abs(a) ** 2 for a in coeffs)
    assert sp.simplify(residual) == 0
    assert [abs(a) ** 2 / norm2(f) for a in coeffs] == [sp.Rational(3, 4), sp.Rational(1, 4), 0, 0]
    j = sp.Symbol("j", integer=True, positive=True)
    assert 2 * sp.integrate((1 - j * t) ** 2, (t, 0, 1 / j)) == 2 / (3 * j)
    assert sp.integrate(j, (t, 0, 1 / j)) == 1


def test_subnormal_probability_does_not_set_state_norm():
    # 4e-324 は最小の正の倍精度数に丸められる。√p で割るとノルムが約 0.90。
    psi = mp.ket(0, 4) + 2e-162j * mp.ket(3, 4)
    smallest = np.finfo(float).smallest_subnormal
    for collapse in (mp.post_measurement_state, mp.result_register_collapse):
        state, p = collapse(psi, 1, 2, 2)
        assert p == smallest
        np.testing.assert_allclose(state, 1j * mp.ket(3, 4))
    # 二つの成分の二乗が別々に零に丸まるケースも、和を先に評価できる。
    psi = mp.ket(0, 4) + 1.5e-162 * (mp.ket(2, 4) + 1j * mp.ket(3, 4))
    state, p = mp.post_measurement_state(psi, 1, 2, 2)
    assert p == mp.prob_input(psi, 1, 2, 2) == mp.prob_input_born(psi, 1, 2, 2) == smallest
    np.testing.assert_allclose(state, (mp.ket(2, 4) + 1j * mp.ket(3, 4)) / np.sqrt(2))
    for probability in (mp.prob_input, mp.prob_input_born):
        assert probability(mp.ket(0, 4), 1, 2, 2) == 0
        with pytest.raises(FloatingPointError, match="表現範囲"):
            probability(mp.ket(0, 4) + 1e-200 * mp.ket(3, 4), 1, 2, 2)


def test_repeatable_instruments_on_rank_two_projectors_exact():
    """Part XII。一つの結果に複数の行列が対応する場合も、像と効果を確かめる。"""
    import sympy as sp

    I = sp.eye(2)
    Z = sp.diag(1, -1)
    P = [sp.diag(1, 0), sp.diag(0, 1)]
    tensor = sp.kronecker_product
    # 行列要素は互いに独立な記号。物理的な入力への制限より強い線形写像の等式を検査。
    rho = sp.Matrix(4, 4, sp.symbols("r:16"))
    for x in range(2):
        M = tensor(P[x], I)
        S = rho[2 * x : 2 * x + 2, 2 * x : 2 * x + 2]
        for operators, expected in [
            ([M], S),
            ([tensor(P[x], Z)], Z * S * Z),
            ([tensor(P[x], q) for q in P], sp.diag(S[0, 0], S[1, 1])),
        ]:
            assert sum((k.H * k for k in operators), sp.zeros(4)) == M
            assert all(M * k == k for k in operators)
            output = sum((k * rho * k.H for k in operators), sp.zeros(4))
            assert output == tensor(P[x], expected)
            assert sp.trace(output) == sp.trace(rho * M)
            assert sp.trace(output * (sp.eye(4) - M)) == 0

        # (XII-5) の反転を A に掛けると効果だけが一致し、再現性が失われる。
        flipped = tensor(sp.Matrix([[0, 1], [1, 0]]), I) * M
        assert flipped.H * flipped == M
        assert M * flipped == sp.zeros(4) and flipped != sp.zeros(4)


def test_repeatable_instruments_with_record_qubits():
    """上位から A,B,記録 x,記録 y。x だけで条件付けて、記録を部分トレースする。"""
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector, partial_trace

    plus, minus = mp.hadamard_all(1).T
    for operation, state_b, p_plus in [
        ("keep", mp.density(plus), 1),
        ("phase", mp.density(minus), 0),
        ("record", mp.I2 / 2, 0.5),
    ]:
        circuit = QuantumCircuit(4)
        circuit.h([3, 2])
        circuit.cx(3, 1)
        if operation == "phase":
            circuit.z(2)
        if operation == "record":
            circuit.cx(2, 0)
        omega = Statevector.from_instruction(circuit)
        for x in range(2):
            # x 以外を射影で落とし、y への条件付けは行わない。
            selected = omega.data.reshape(4, 2, 2)[:, x, :].reshape(-1)
            p = np.vdot(selected, selected).real
            assert np.isclose(p, 0.5)
            rho_ab = partial_trace(Statevector(selected / np.sqrt(p)), [0])
            np.testing.assert_allclose(rho_ab.data, np.kron(mp.proj(x, 2), state_b), atol=1e-14)
            np.testing.assert_allclose(rho_ab.probabilities([1]), mp.ket(x, 2), atol=1e-14)
            # B の |+⟩ への射影を、基底を回して計算基底確率として読む。
            readout = QuantumCircuit(2)
            readout.h(0)
            assert np.isclose(rho_ab.evolve(readout).probabilities([0])[0], p_plus, atol=1e-14)


def test_pairwise_probabilities_determine_hermitian_entries():
    """(X-5) の符号を一般の二行二列のブロックで確認。対角和を 1 としない。"""
    import sympy as sp

    a, b, u, v = sp.symbols("a b u v", real=True)
    block = sp.Matrix([[a, u + sp.I * v], [u - sp.I * v, b]])
    for phase, expected in [(1, u), (sp.I, -v)]:
        ket = sp.Matrix([1, phase]) / sp.sqrt(2)
        p = (ket.H * block * ket)[0]
        assert sp.expand(p - (a + b) / 2) == expected
    # (X-6) の二つの準備。
    plus, minus = (sp.Matrix([1, k]) / sp.sqrt(2) for k in (1, -1))
    assert (plus * plus.H + minus * minus.H) / 2 == sp.eye(2) / 2


def test_nested_indicator_tails_exact():
    """Part XVI §11。原点を除き、何個の区間に入るかで積分を分けて照合する。"""
    import sympy as sp

    q = sp.Rational(1, 4)
    for j in range(1, 6):
        for m in range(j, j + 6):
            # 最も小さい区間 [0, a_m] では m-j+1 項がすべて 1。
            layers = sum((k - j + 1) ** 2 * (1 - q) * q ** (k + 1) for k in range(j, m))
            layers += (m - j + 1) ** 2 * q ** (m + 1)
            # 二乗を展開した各積分は、二つの区間の共通部分の長さ。
            overlaps = sum(q ** (max(k, l) + 1) for k in range(j, m + 1) for l in range(j, m + 1))
            assert layers == overlaps < q**j
    # 各点での項数が有限な層の和。原点は測度零で寄与しない。
    n = sp.Symbol("n", integer=True, nonnegative=True)
    factor = sp.summation((n + 1) ** 2 * (1 - q) * q ** (n + 1), (n, 0, sp.oo))
    assert factor == sp.Rational(5, 9)
    assert factor * q == sp.Rational(5, 36)


def test_continuous_ramp_error_exact():
    """Part XVI §12。段差の両側を別々に積分し、原点の値も確認する。"""
    import sympy as sp

    delta = sp.Symbol("delta", positive=True)
    t = sp.Symbol("t", real=True)
    ramp = (t + delta) / (2 * delta)
    assert [ramp.subs(t, s) for s in (-delta, 0, delta)] == [0, sp.Rational(1, 2), 1]
    left = sp.integrate(ramp**2, (t, -delta, 0))
    right = sp.integrate((1 - ramp) ** 2, (t, 0, delta))
    assert left == right == delta / 12
    assert left + right == delta / 6
    # 複素関数 i を実数値の連続関数だけで近似することはできない。
    h = sp.Symbol("h", real=True)
    assert sp.expand((sp.I - h) * sp.conjugate(sp.I - h)) == 1 + h**2


def test_legendre_rodrigues_and_gram_schmidt_exact():
    """Part XVI §16。微分と単項式の内積から独立に構成し、次数 0〜8 を比較。"""
    import sympy as sp

    t = sp.Symbol("t", real=True)

    def inner(f, g):
        # ∫_{-1}^1 t^n dt は奇数次で零、偶数次で 2/(n+1)。
        terms = sp.Poly(f * g, t).terms()
        return sum(c * sp.Rational(2, n + 1) for (n,), c in terms if n % 2 == 0)

    basis = []
    for k in range(9):
        w = (t**2 - 1) ** k
        p = sp.expand(sp.diff(w, t, k) / (2**k * sp.factorial(k)))
        assert p == sp.legendre(k, t) and p.subs(t, 1) == 1
        assert sp.Poly(p, t).LC() == sp.binomial(2 * k, k) / 2**k
        assert sp.diff((1 - t**2) * sp.diff(p, t), t).expand() == -k * (k + 1) * p
        assert all(inner(p, t**j) == 0 for j in range(k))
        assert inner(p, p) == sp.Rational(2, 2 * k + 1)

        # Mathlib の shiftedLegendre は定数項が 1。変数の向きも含めて照合する。
        x = sp.Symbol("x", real=True)
        shifted = sum((-1)**r * sp.binomial(k, r) * sp.binomial(k + r, r) * x**r for r in range(k + 1))
        assert sp.expand(p.subs(t, 1 - 2 * x) - shifted) == 0

        residual = t**k - sum(inner(v, t**k) * v for v in basis)
        e = sp.expand(residual / sp.sqrt(inner(residual, residual)))
        assert sp.expand(e - sp.sqrt(sp.Rational(2 * k + 1, 2)) * p) == 0
        basis.append(e)


def test_entropy_keeps_small_positive_schmidt_probabilities():
    import math
    import sympy as sp

    # 二進数で正確に表せる確率。差が 10^-14 bit 程度なので絶対許容誤差は使わない。
    q = sp.Rational(1, 2**50)
    exact = -(1 - q) * sp.log(1 - q, 2) + 50 * q
    p = [float(1 - q), float(q), 0.0]
    assert math.isclose(mp.entropy_bits(p), float(exact.evalf(50)), rel_tol=1e-14, abs_tol=0)
    assert mp.entropy_bits([1, 0]) == 0
    for invalid in (-1e-16, math.nan, math.inf):
        with pytest.raises(ValueError):
            mp.entropy_bits([1, invalid])


def test_uniform_candidates_and_schmidt_weights_by_result():
    """候補外でだけ値が違う場合と、複数の逆像を使う場合を比較。"""
    from qiskit.quantum_info import Statevector, partial_trace

    for labels, amplitudes, expected in [
        ([1, 1, 0, 1], [1, 1, 0, 1], [0, 1]),
        ([1, 1, 0, 1], [1, 1, 1, 1], [1 / 4, 3 / 4]),
        ([2, 1, 2, 3, 0, 2, 1, 3], [1j, 2, -1, 1, 0, 1, 2j, -1j], [0, 8 / 13, 3 / 13, 2 / 13]),
    ]:
        m, n = len(labels), len(expected)
        alpha = np.asarray(amplitudes) / np.linalg.norm(amplitudes)
        psi = mp.psi_state(labels.__getitem__, m.bit_length() - 1, n.bit_length() - 1, alpha)
        sv = Statevector(psi)
        b = list(range(n.bit_length() - 1))  # B は下位の量子ビット
        np.testing.assert_allclose(sv.probabilities(b), expected, atol=1e-14)
        np.testing.assert_allclose(mp.schmidt_probabilities(psi, m, n), sorted(expected, reverse=True), atol=1e-14)

        vectors = []
        reconstructed = np.zeros_like(psi)
        reduced = np.zeros((m, m), dtype=complex)
        for y, p in enumerate(expected):
            if not p:
                with pytest.raises(ValueError, match="確率 0"):
                    mp.result_register_collapse(psi, y, m, n)
                continue
            u = np.where(np.asarray(labels) == y, alpha, 0) / np.sqrt(p)
            vectors.append(u)
            conditional, prob = mp.result_register_collapse(psi, y, m, n)
            np.testing.assert_allclose(conditional, np.kron(u, mp.ket(y, n)), atol=1e-14)
            assert np.isclose(p, prob)
            reconstructed += np.sqrt(p) * np.kron(u, mp.ket(y, n))
            reduced += p * mp.density(u)
        U = np.column_stack(vectors)
        np.testing.assert_allclose(U.conj().T @ U, np.eye(len(vectors)), atol=1e-14)
        np.testing.assert_allclose(reconstructed, psi, atol=1e-14)
        np.testing.assert_allclose(reduced, partial_trace(sv, b).data, atol=1e-14)
        # 入力の準備方向を直接射影し、ラベルの確率の二乗和と比較する。
        projected = np.kron(mp.density(alpha), np.eye(n)) @ psi
        return_probability = np.vdot(projected, projected).real
        assert np.isclose(return_probability, sum(p**2 for p in expected))
        assert np.isclose(return_probability, np.trace(reduced @ reduced).real)


def test_hermitian_maximum_and_singular_directions_exact():
    """付録A・B。固有値の符号・縮退・零、長方形行列の特異方向と共役。"""
    import sympy as sp

    v = sp.Matrix([1, sp.I]) / sp.sqrt(2)
    w = v.conjugate()
    Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    A = sp.diag(Y, -1, 0)
    B = sp.diag(sp.Matrix.hstack(v, w), 1, 1)
    assert B.H * B == sp.eye(4)
    assert B.H * A * B == sp.diag(1, -1, -1, 0)
    # まだ固有ベクトルでない入力。残差方向の一階の変化を調べる。
    x = sp.Matrix([1, 0, 1, 1]) / sp.sqrt(3)
    lam = (x.H * A * x)[0]
    r = A * x - lam * x
    t = sp.Symbol("t", real=True)
    z = x + t * r
    difference = (z.H * (A - lam * sp.eye(4)) * z)[0]
    assert lam == -sp.Rational(1, 3)
    assert sp.Poly(difference, t).degree() == 2
    assert sp.expand(difference - 2 * t * r.dot(r, hermitian=True)
                     - t**2 * (r.H * (A - lam * sp.eye(4)) * r)[0]) == 0

    # 係数行列の右特異ベクトルは、結果レジスタのケットに移すときに成分を共役にする。
    C = sp.Matrix([[1, sp.I], [0, 0]]) / sp.sqrt(2)
    rho_b = C.T * C.conjugate()
    assert rho_b == v * v.H
    assert (v.H * rho_b * v)[0] == 1
    assert (v.H * C.H * C * v)[0] == 0
    # 正の固有値が二重で、零固有値もある。共役転置して縦長にした場合も調べる。
    V = sp.diag(sp.Matrix.hstack(v, w), 1)
    C = sp.Matrix([[1, 0, 0], [0, 0, 1]]) * V.H / sp.sqrt(2)
    for matrix, basis in [(C, V[:, [0, 2, 1]]), (C.H, sp.eye(2))]:
        singular = sp.sqrt(2) / 2
        gram = matrix.H * matrix
        positive = basis[:, :2]
        assert gram * positive == singular**2 * positive
        left = matrix * positive / singular
        assert left.H * left == sp.eye(2)
        assert singular * left * positive.H == matrix
        if basis.cols > 2:
            assert matrix * basis[:, 2] == sp.zeros(matrix.rows, 1)


def test_binomial_weights_and_bernstein_abs_exact():
    """(XV-10)〜(XV-17)、(XV-19a)〜(XV-19d)。小次数の全展開と原点での厳密値。"""
    from collections import Counter
    from fractions import Fraction
    from itertools import product
    from math import comb

    import sympy as sp

    x = sp.Symbol("x", real=True)
    for q in range(9):
        # 各因子から x と 1-x のどちらを取るか列挙。空積、端点も含む。
        counts = Counter(map(sum, product((0, 1), repeat=q)))
        assert [counts[k] for k in range(q + 1)] == [comb(q, k) for k in range(q + 1)]
        b = [counts[k] * x**k * (1 - x)**(q - k) for k in range(q + 1)]
        assert sp.expand(sum(b)) == 1
        assert [p.subs(x, 0) for p in b] == [1] + [0] * q
        assert [p.subs(x, 1) for p in b] == [0] * q + [1]
        if q < 2:
            continue
        assert sp.expand(sum(k * p for k, p in enumerate(b))) == q * x
        second = sum(k * (k - 1) * p for k, p in enumerate(b))
        assert sp.expand(second - q * (q - 1) * x**2) == 0
        variance = sum((sp.Rational(k, q) - x)**2 * p for k, p in enumerate(b))
        assert sp.expand(variance - x * (1 - x) / q) == 0
        approx = sum(abs(sp.Rational(2 * k, q) - 1) * p for k, p in enumerate(b))
        assert sp.expand(approx - approx.subs(x, 1 - x)) == 0
        right = sum(2 * (1 - sp.Rational(2 * k, q)) * b[k] for k in range((q + 1) // 2))
        assert sp.expand(approx - (2 * x - 1) - right) == 0
        if q == 2:
            assert sp.expand(approx - (1 + (2 * x - 1)**2) / 2) == 0

    # 原点で標本値を重み付けした和と、隣り合う二項係数の差から得た式を比較。
    previous = None
    for q in range(2, 130):
        exact = Fraction(sum(abs(2 * k - q) * comb(q, k) for k in range(q + 1)), q * 2**q)
        r = q // 2
        assert exact == Fraction(comb(2 * r, r), 4**r)
        if q % 2 == 1:
            assert exact == previous
        elif q > 2:
            assert exact == previous * Fraction(2 * r - 1, 2 * r)
            assert exact < previous
        previous = exact


def test_weighted_projection_chebyshev_and_conjugates():
    """同じ関数を同じ部分空間に射影。重みで最良の定数が変わる。"""
    import sympy as sp

    t, theta, c = sp.symbols("t theta c", real=True)
    residual = (t**2 - c)**2
    unweighted = sp.integrate(residual, (t, -1, 1))
    weighted = sp.integrate(sp.expand(residual.subs(t, sp.cos(theta))), (theta, 0, sp.pi))
    assert sp.expand(unweighted - (2 * (c - sp.Rational(1, 3))**2 + sp.Rational(8, 45))) == 0
    assert sp.expand(weighted - sp.pi * ((c - sp.Rational(1, 2))**2 + sp.Rational(1, 8))) == 0

    # 元の変数で両端を広義積分にし、余弦に移した計算を照合。
    for k, expected in [(0, sp.pi), (1, 0), (2, sp.pi / 2), (4, 3 * sp.pi / 8)]:
        assert sp.integrate(t**k / sp.sqrt(1 - t**2), (t, -1, 1)) == expected
    for j in range(5):
        for k in range(j + 1):
            prod = sp.cos(j * theta) * sp.cos(k * theta)
            norm2 = sp.pi if j == 0 else sp.pi / 2
            assert sp.integrate(prod, (theta, 0, sp.pi)) == (norm2 if j == k else 0)

    # 重みが片側で零なら、非零の連続関数を区別できない場合がある。
    weight = sp.Max(t, 0)
    invisible = sp.Max(-t, 0)
    assert invisible.subs(t, -1) == 1
    assert sp.integrate(weight * invisible**2, (t, -1, 1)) == 0
    # 位相を変えた基底では共役を付ける引数を替えると射影が変わってしまう。
    basis = sp.I / sp.sqrt(2)
    coeff = sp.integrate(sp.conjugate(basis), (t, -1, 1))
    assert coeff * basis == 1
    assert sp.conjugate(coeff) * basis == -1


def test_interval_measurement_and_discarded_subdivision():
    """(XVI-21a)〜(XVI-21e)。積分で出した重みを規格化した2方向に限って回路と照合。"""
    import sympy as sp
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector, partial_trace

    t = sp.Symbol("t", real=True)
    f = sp.sqrt(sp.Rational(3, 8)) * (1 + sp.I * t)

    def inner(u, v, a, b):
        return sp.integrate(sp.expand(sp.conjugate(u) * v), (t, a, b))

    half = sp.Rational(1, 2)
    assert inner(f, f, -1, 1) == 1
    p = inner(f, f, 0, 1)
    assert p == half
    u = f / sp.sqrt(p)  # 区間 A の内側だけで積分する。
    assert inner(u, u, 0, 1) == 1
    pieces = [(0, half), (half, 1)]
    weights = [inner(f, f, a, b) for a, b in pieces]
    assert weights == [sp.Rational(13, 64), sp.Rational(19, 64)]
    assert sum(weights) == p
    # 次に右側区間を測る確率と、元の条件付き方向を測る確率を区別する。
    assert inner(u, u, half, 1) == sp.Rational(19, 32)
    after = 0
    for (a, b), prob in zip(pieces, weights):
        v = f / sp.sqrt(prob)
        amp = inner(u, v, a, b)
        assert sp.simplify(amp**2 - prob / p) == 0
        after += prob / p * abs(amp)**2
    assert sp.simplify(after) == sp.Rational(265, 512)

    # 既に A を得た試行だけを考え、q0 を区間内の2方向、q1 を記録にする。
    theta = 2 * np.arctan2(np.sqrt(19), np.sqrt(13))
    for record, expected in [(False, 1), (True, 265 / 512)]:
        circuit = QuantumCircuit(2)
        circuit.ry(theta, 0)
        if record:
            circuit.cx(0, 1)
        before = partial_trace(Statevector.from_instruction(circuit), [1])
        np.testing.assert_allclose(before.probabilities(), [13 / 32, 19 / 32], atol=1e-14)
        circuit.ry(-theta, 0)
        result = Statevector.from_instruction(circuit).probabilities([0])
        np.testing.assert_allclose(result, [expected, 1 - expected], atol=1e-14, rtol=0)


def test_narrowing_intervals_do_not_define_a_normalized_point():
    """(XVI-21f)。正規化前は零に近づき、正規化後は隣り合う項の距離が 1。"""
    import sympy as sp

    k = sp.Symbol("k", integer=True, nonnegative=True)
    width = 4**(-k)
    norm2 = width / 2
    assert sp.limit(norm2, k, sp.oo) == 0
    height = 2**k
    assert sp.simplify(height**2 * width) == 1
    # 交わりでの内積と、二つの区間の差を分けた積分を独立に計算。
    overlap = height * (2 * height) * (width / 4)
    squared_distance = (height - 2 * height)**2 * width / 4 + height**2 * (width - width / 4)
    assert sp.simplify(overlap) == sp.Rational(1, 2)
    assert sp.simplify(squared_distance) == 1
    assert sp.simplify(squared_distance - (2 - 2 * overlap)) == 0


def test_construct_effects_by_completing_the_square():
    """(XII-2a)〜(XII-2d)。半正定値の特異な場合に零で割らない。"""
    import sympy as sp

    def triangular(effect):
        """試験用の厳密な行列に対して右下の小行列へ繰り返す。"""
        a = effect[0, 0]
        if effect.rows == 1:
            return sp.Matrix([[sp.sqrt(a)]])
        b = effect[1:, 0]
        block = effect[1:, 1:]
        if a == 0:
            assert b.is_zero_matrix
            return sp.diag(0, triangular(block))
        assert a.is_positive
        row = sp.Matrix([[sp.sqrt(a)]]).row_join(b.H / sp.sqrt(a))
        rest = triangular(sp.simplify(block - b * b.H / a))
        return row.col_join(sp.zeros(rest.rows, 1).row_join(rest))

    # 先頭と途中の対角が零、複素数、重複する列、1次元。
    for matrix in [sp.zeros(1), sp.zeros(3), sp.Matrix([[0, 1, sp.I], [0, 0, 1]]),
                   sp.Matrix([[1, 2, sp.I], [0, 0, 1]])]:
        effect = matrix.H * matrix
        k = triangular(effect)
        assert k.is_upper
        assert k.H * k == effect

    # 両端を含む二つの効果。一般式の積も記号のまま照合。
    eta, s = sp.symbols("eta s", real=True)
    effects = []
    for sign in (-1, 1):
        e = sp.Matrix([[1, -sign * sp.I * eta], [sign * sp.I * eta, 1]]) / 2
        k = sp.Matrix([[1, -sign * sp.I * eta], [0, s]]) / sp.sqrt(2)
        assert (k.H * k).subs(s**2, 1 - eta**2) == e
        for strength in [0, sp.Rational(3, 5), 1]:
            target = e.subs(eta, strength)
            out = triangular(target)
            assert out.H * out == target
            assert out == k.subs({eta: strength, s: sp.sqrt(1 - strength**2)})
        effects.append(e)
    assert sum(effects, sp.zeros(2)) == sp.eye(2)
    # 対角成分が非負でも、先頭の対角が零で非対角が残る行列は効果ではない。
    bad = sp.Matrix([[0, -sp.I], [sp.I, 1]])
    v = sp.Matrix([sp.I, 1])
    assert (v.H * bad * v)[0] == -1


def test_repeatability_for_effects_with_and_without_hidden_records():
    """有限次元で、表示の再現性と効果の射影性がどこで分かれるかを検算。"""
    import sympy as sp

    # 同じ射影の上三角因子と半正定値平方根。入力 0 と、表示後の同一結果を照合。
    zero = sp.eye(2)[:, 0]
    for sign in (-1, 1):
        v = sp.Matrix([1, sign * sp.I]) / sp.sqrt(2)
        e = v * v.H
        for op, repeated in [(e, 1), (zero * v.H, sp.Rational(1, 2))]:
            assert op.H * op == e
            output = op * zero
            assert (output.H * output)[0] == sp.Rational(1, 2)
            assert 2 * (output.H * e * output)[0] == repeated

    # 三次元の効果 E_m。測定演算子を二つ使うと、非射影でも表示を再現する。
    u, v, w = [sp.eye(3)[:, i] for i in range(3)]
    for p in [0, sp.Rational(2, 5), sp.Rational(1, 2), 1]:
        instrument = []
        for state, prob in [(u, p), (v, 1 - p)]:
            e = state * state.H + prob * w * w.H
            ops = (state * state.H, sp.sqrt(prob) * state * w.H)
            root = state * state.H + sp.sqrt(prob) * w * w.H
            assert sum((k.H * k for k in ops), sp.zeros(3)) == root.H * root == e
            assert all(e * k == k for k in ops)
            assert (e**2 == e) == (prob in (0, 1))
            assert (e * root == root) == (prob in (0, 1))
            # 入力 w で同じ表示が連続する同時確率。確率 0 の枝で割らない。
            recorded = sum((w.H * k.H * e * k * w)[0] for k in ops)
            direct = (w.H * root.H * e * root * w)[0]
            assert recorded == prob
            assert direct == prob**2
            instrument.append((e, ops))
        assert instrument[0][0] + instrument[1][0] == sp.eye(3)
        for i, (_, ops) in enumerate(instrument):
            others = instrument[1 - i][1]
            assert all(n * k == sp.zeros(3) for k in ops for n in others)

    # 一つの表示に行列一つの場合に使うトレース恒等式。再現性を仮定する前の形。
    k = sp.Matrix(2, 2, sp.symbols("a:4", complex=True))
    e, f = k.H * k, k * k.H
    lhs = sp.trace((e - f)**2) + 2 * sp.trace(k * (sp.eye(2) - e) * k.H)
    rhs = 2 * sp.trace(k.H * (sp.eye(2) - e) * k)
    assert sp.expand(lhs - rhs) == 0


def test_repeat_or_prepare_independently():
    """付録F。入力を測り直す場合と、独立な複数の入力を測る場合の全履歴を比べる。"""
    from itertools import product
    from fractions import Fraction

    # 候補外の基底、N=1、r=1 も含める。正解は常に 11。
    for candidates in [(3,), (1, 3), (0, 1, 3), (0, 1, 2, 3)]:
        n = len(candidates)
        alpha = [int(x in candidates) / np.sqrt(n) for x in range(4)]
        psi = mp.psi_state(F_EXAMPLE, 2, 1, alpha=alpha)
        for r in (1, 2, 3):
            success_same = success_fresh = 0
            for path in product(range(4), repeat=r):
                state = psi
                fresh = 1
                for x in path:
                    # 規格化前の枝を掛けていくと、零確率でも割り算が要らない。
                    state = mp.M_op(x, 4, 2) @ state
                    fresh *= mp.prob_input_born(psi, x, 4, 2)
                same = np.vdot(state, state).real
                if len(set(path)) > 1:
                    assert same == 0
                if 3 in path:
                    success_same += same
                    success_fresh += fresh
            assert success_same == pytest.approx(1 / n)
            assert success_fresh == pytest.approx(float(1 - Fraction(n - 1, n)**r))
            if (n, r) == (4, 2):
                assert (success_same, success_fresh) == (1/4, 7/16)


def test_two_projections_in_both_orders():
    """付録G。両方が「はい」の確率。非可換でも順序差が現れない状態も調べる。"""
    import sympy as sp

    psi = sp.Matrix([1, 0, 1, 0, 1, 0, 0, 1]) / 2
    m = sp.kronecker_product(sp.diag(0, 0, 0, 1), sp.eye(2))
    q = sp.kronecker_product(sp.ones(4) / 4, sp.eye(2))
    assert m * q != q * m
    assert m * q * m == m / 4 and q * m * q == q / 4
    for a, b, expected in [(m, q, sp.Rational(1, 16)), (q, m, sp.Rational(5, 32))]:
        assert a**2 == a == a.H
        both = b * a * psi
        assert (both.H * both)[0] == expected
        # 規格化して条件付き確率を掛ける経路でも同じ値。
        first = a * psi
        p = (first.H * first)[0]
        cond = b * first / sp.sqrt(p)
        assert (cond.H * cond)[0] == sp.Rational(1, 4) == expected / p
        # 初めに入力の計算基底で測って記録を捨てると、入力は I_4/4。
        dephased = sp.diag(*[abs(x)**2 for x in psi])
        assert sp.trace(b * a * dephased * a * b) == sp.Rational(1, 16)


def test_two_projection_records_in_qiskit():
    """付録G。各射影の真偽を別の量子ビットに写し、全4通りの確率を照合。"""
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector

    psi = mp.psi_state(F_EXAMPLE, 2, 1)
    ops = {"M": mp.M_op(3, 4, 2), "Q": np.kron(np.ones((4, 4)) / 4, np.eye(2))}
    for order, joint in [("MQ", 1/16), ("QM", 5/32)]:
        qc = QuantumCircuit(5)  # |2回目, 1回目, 入力上位, 入力下位, 結果>
        qc.h([2, 1])
        qc.ccx(2, 1, 0)
        for name, flag in zip(order, (3, 4)):
            if name == "Q":  # |++> を |11> に移して判定し、基底を戻す。
                qc.h([2, 1])
                qc.x([2, 1])
            qc.ccx(2, 1, flag)
            if name == "Q":
                qc.x([2, 1])
                qc.h([2, 1])
        actual = Statevector.from_instruction(qc).probabilities([3, 4])
        first, second = [ops[k] for k in order]
        predicted = [np.linalg.norm(b @ a @ psi)**2
                     for b in (np.eye(8) - second, second)
                     for a in (np.eye(8) - first, first)]
        np.testing.assert_allclose(actual, predicted, atol=2e-15, rtol=0)
        assert actual[3] == pytest.approx(joint)


# -------------------------------------------- 第1巻、本文で追う短い導出
def test_abs_projection_by_moments():
    """Part XV §3。偶数次だけで解き、奇数次も含む全残差と二乗積分を別に確かめる。"""
    import sympy as sp

    t = sp.Symbol("t", real=True)
    for m, nums, denom, error in (
        (2, (15, 210, -105), 128, sp.Rational(1, 384)),
        (5, (14553, 945945, -3153150, 6432426, -6235515, 2263261),
         262144, sp.Rational(147, 524288)),
    ):
        g = sp.Matrix(m + 1, m + 1, lambda i, j: sp.Rational(2, 2*i + 2*j + 1))
        b = sp.Matrix([sp.Rational(1, i + 1) for i in range(m + 1)])
        a = g.LUsolve(b)
        assert a == sp.Matrix(nums) / denom
        p = sum(c * t**(2*j) for j, c in enumerate(a))
        residual = sp.Abs(t) - p
        for k in range(2*m + 1):
            assert sp.integrate(residual * t**k, (t, -1, 1)) == 0
        assert sp.integrate(residual**2, (t, -1, 1)) == sp.Rational(2, 3) - b.dot(a) == error


def test_abs_projection_on_three_trigonometric_functions():
    """Part XV §3。定数・余弦・正弦の規格化と、絶対値関数の射影。"""
    import sympy as sp

    t = sp.Symbol("t", real=True)
    basis = sp.Matrix([1 / sp.sqrt(2 * sp.pi), sp.cos(t) / sp.sqrt(sp.pi),
                       sp.sin(t) / sp.sqrt(sp.pi)])
    interval = (t, -sp.pi, sp.pi)
    assert sp.integrate(basis * basis.T, interval) == sp.eye(3)
    coefficients = sp.integrate(sp.Abs(t) * basis, interval)
    assert basis.dot(coefficients) == sp.pi / 2 - 4 * sp.cos(t) / sp.pi


def test_legendre_polar_coordinate_change():
    """Part XVI §16-c。任意の二階微分可能な関数に対する変数変換と端点以外での方程式。"""
    import sympy as sp

    theta, t = sp.symbols("theta t", real=True)
    p = sp.Function("p")(t)
    angle = p.subs(t, sp.cos(theta))
    lhs = sp.diff(sp.sin(theta) * sp.diff(angle, theta), theta) / sp.sin(theta)
    rhs = sp.diff((1 - t**2) * sp.diff(p, t), t).subs(t, sp.cos(theta))
    assert sp.trigsimp(sp.factor(lhs - rhs)) == 0
    for k in range(5):
        y = sp.legendre(k, sp.cos(theta))
        assert sp.trigsimp(sp.diff(sp.sin(theta) * sp.diff(y, theta), theta)
                           + sp.sin(theta) * k * (k + 1) * y) == 0


def test_two_eigenvalues_and_expectation():
    """付録A。測定値 1 と 3 の平均が 2 でも、2 は固有値ではない。"""
    import sympy as sp

    a = sp.Matrix([[2, 1], [1, 2]])
    state = sp.Matrix([1, 0])
    assert a.eigenvals() == {1: 1, 3: 1}
    mean = 0
    for value, sign in ((3, 1), (1, -1)):
        v = sp.Matrix([1, sign]) / sp.sqrt(2)
        assert a * v == value * v
        projected = v * v.H * state
        prob = projected.dot(projected)
        assert prob == sp.Rational(1, 2)
        mean += value * prob
    assert mean == (state.H * a * state)[0] == 2


def test_relaxation_channel_on_excited_state():
    """付録A。振幅減衰、0≦γ≦1。平方根を明示的に実数として扱う。"""
    import sympy as sp

    gamma = sp.Symbol("gamma", nonnegative=True)
    k0 = sp.diag(1, sp.sqrt(1 - gamma))
    k1 = sp.Matrix([[0, sp.sqrt(gamma)], [0, 0]])
    # 領域内で行列は実。端点も含めて転置が随伴になる。
    assert k0.T * k0 + k1.T * k1 == sp.eye(2)
    excited = sp.diag(0, 1)
    out = k0 * excited * k0.T + k1 * excited * k1.T
    assert out == sp.diag(gamma, 1 - gamma)
    assert out.subs(gamma, 0) == excited
    assert out.subs(gamma, 1) == sp.diag(1, 0)


def test_hadamard_interference_from_equal_labels():
    """付録B。結果を三通りに取り、二つの入力に対する全ラベルの組を確かめる。"""
    import sympy as sp

    h = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
    for first in range(3):
        for second in range(3):
            # 入力を行、結果を列とする振幅行列。
            c = sp.Matrix.vstack(sp.eye(3).row(first), sp.eye(3).row(second)) / sp.sqrt(2)
            assert (c * c.H).diagonal() == sp.Matrix([[sp.S.Half, sp.S.Half]])
            after = h * c
            assert (after * after.H)[0, 0] == (1 + int(first == second)) * sp.S.Half
