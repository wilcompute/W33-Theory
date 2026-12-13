"""Pass 12967 (Claude track).
(1) Two-loop gauge running (SM below M_SS = mu0 = 4.86e10, MSSM above, tan beta = 1 top Yukawa held at a supplied constant), with the
    parallel E6 vacuum's light (8,1)_0 + (1,3)_0 chiral superfields: SUSY B_ij = -6 C(G_i)^2 delta + 2 C(G_i) S_i delta + 4 S_i C_j
    (reproduces MSSM B_33 = 14); octet adds Delta b3 = 3, Delta B33 = 54; triplet Delta b2 = 2, Delta B22 = 24.
(2) Flavon-texture fair null for the one-bundle flag families (SU(3) family triplet): Y^{ij} = Sym_{ijk}(T^{ijl} A^k_l) h_k with T in the
    10bar (symmetric rank 3), A in the 8 (traceless), random complex vevs; up/down differ by Higgs family directions h_u, h_d.
(4) Top Yukawa: whole 27^3 coupling ~ c <S21><S31>/M^2; FI-induced eps = <S>/M in [0.1, 0.3] -> y_t ~ c eps^2."""
import json, math, os, itertools
import numpy as np
from scipy.integrate import solve_ivp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
MZ, MSS = 91.1876, 4.86e10
ai0 = np.array([59.0, 29.57, 8.47])
bSM = np.array([41 / 10, -19 / 6, -7]); BSM = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])
bM = np.array([33 / 5, 1, -3]); BM = np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]])
ytSM, ytM = 0.6, 0.75  # supplied representative top Yukawas (SM above m_t; MSSM tan beta = 1)
cSM, cM = np.array([17 / 10, 3 / 2, 2]), np.array([26 / 5, 6, 4])
def flow(a, b, B, c, yt, loops):
    al = 1 / a
    return -(b + (((B @ al) / (4 * math.pi) - c * yt ** 2 / (8 * math.pi ** 2)) if loops == 2 else 0)) / (2 * math.pi)
def rk(a, T, b, B, c, yt, loops, h=0.02):
    n = max(1, int(abs(T) / h)); dt = T / n
    for _ in range(n):
        k1 = flow(a, b, B, c, yt, loops); k2 = flow(a + dt / 2 * k1, b, B, c, yt, loops)
        k3 = flow(a + dt / 2 * k2, b, B, c, yt, loops); k4 = flow(a + dt * k3, b, B, c, yt, loops)
        a = a + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return a
def two_loop(M8, M3, loops=2):
    a = rk(ai0, math.log(MSS / MZ), bSM, BSM, cSM, ytSM, loops)
    b, B, mu = bM.copy(), BM.copy(), MSS
    for M, kind in sorted([(M8, "8"), (M3, "3")]):
        if M > 1e19: continue
        if M > mu: a = rk(a, math.log(M / mu), b, B, cM, ytM, loops); mu = M
        if kind == "8": b = b + np.array([0, 0, 3]); B = B + np.diag([0, 0, 54])
        else: b = b + np.array([0, 2, 0]); B = B + np.diag([0, 24, 0])
    h = 0.02; t = 0.0
    while mu * math.exp(t) < 1e19:
        if a[1] - a[2] <= 0: break
        a_new = rk(a, h, b, B, cM, ytM, loops, h=h)
        if (a_new[1] - a_new[2]) <= 0:
            f = (a[1] - a[2]) / ((a[1] - a[2]) - (a_new[1] - a_new[2])); aG = a + f * (a_new - a); t += f * h
            return dict(M23=float(mu * math.exp(t)), mismatch=float(aG[0] - aG[1]), alpha_inv=float(aG[1]))
        a = a_new; t += h
    return None
res["two_loop_baseline"] = two_loop(1e30, 1e30)
res["one_loop_baseline_check"] = two_loop(1e30, 1e30, loops=1)
best = None
for M8 in np.logspace(math.log10(MSS), 16, 24):
    for M3 in np.logspace(math.log10(MSS), 16, 12):
        r = two_loop(M8, M3)
        if r and r["M23"] >= 1e16 and (best is None or abs(r["mismatch"]) < abs(best[2]["mismatch"])): best = (float(M8), float(M3), r)
res["two_loop_octet_triplet_best_MGUT_ge_1e16"] = best
print("baseline 2L", res["two_loop_baseline"], "1L", res["one_loop_baseline_check"]); print("best", best)
# (2) flavon texture fair null
rng = np.random.default_rng(12967)
OBS = np.log10([1 / 290, 1 / 600, 1 / 50, 1 / 20, .225, .042, .0037])
def c3(): return rng.normal(size=3) + 1j * rng.normal(size=3)
def texture(T, A, h):
    Y = np.zeros((3, 3), complex)
    for i, j, k in itertools.product(range(3), repeat=3):
        lam = 0
        for perm in set(itertools.permutations((i, j, k))):
            a, b_, c_ = perm
            lam += sum(T[a, b_, l] * A[c_, l] for l in range(3))
        Y[i, j] += lam / len(set(itertools.permutations((i, j, k)))) * h[k]
    return Y
def symT():
    T = rng.normal(size=(3, 3, 3)) + 1j * rng.normal(size=(3, 3, 3))
    return sum(np.transpose(T, p) for p in itertools.permutations(range(3))) / 6
def trlessA():
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); return A - np.trace(A) / 3 * np.eye(3)
hits = 0; N = 4000; miss = []
for _ in range(N):
    T, A = symT(), trlessA()
    Yu, Yd = texture(T, A, c3()), texture(T, A, c3())
    U, s, _ = np.linalg.svd(Yu); D, t, _ = np.linalg.svd(Yd); K = np.abs((U.conj().T @ D)[::-1, ::-1])
    p = np.log10(np.maximum([s[1] / s[0], s[2] / s[1], t[1] / t[0], t[2] / t[1], K[0, 1], K[1, 2], K[0, 2]], 1e-30))
    m = np.abs(p - OBS); hits += np.all(m < 0.5); miss.append(m.max())
res["flavon_texture_P_all7"] = hits / N; res["flavon_texture_median_max_miss_dex"] = float(np.median(miss))
print("flavon texture P", hits / N, "median max miss", np.median(miss))
# (4)
res["top_yukawa_estimate"] = {f"eps={e}": dict(y_t_c1=e ** 2, y_t_c3=3 * e ** 2) for e in (0.1, 0.2, 0.3)}
res["top_yukawa_needed_closure"] = 0.75
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12967_round.json"), "w"), indent=1)
