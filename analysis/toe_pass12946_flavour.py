"""Pass 12946 (Claude track): flavour fair-null, part 2.
 (1) Lepton sector: the parallel texture n = [[4,4,5],[4,4,5],[5,5,6]] is additive and symmetric, n_ij = L_i + L_j with L = (2,2,3) - a
     Froggatt-Nielsen structure with lepton-doublet charges (0,0,1) up to a shift. Same L in Y_e ~ eps^(L_i + e_j). Observables (within 0.5 dex unless
     noted): m_e/m_mu 1/207, m_mu/m_tau 1/16.8, m2/m3 = sqrt(dm21/dm31) 0.17 (m1 ~ 0), |U_e3| 0.149; large angles sin^2 th12 in [0.2, 0.45],
     sin^2 th23 in [0.35, 0.65]. Scan e charges and eps; compare L = (0,0,1) [parallel], (0,0,0) [anarchy], (2,1,0) [hierarchical].
 (4) SU(5): 10 = (Q, u^c, e^c) charges T, 5bar = (d^c, L) charges F; Y_u ~ eps^(T_i+T_j), Y_d ~ eps^(T_i+F_j), Y_e ~ eps^(F_i+T_j);
     9 observables (4 quark ratios, 3 CKM, 2 charged-lepton ratios). Best T, F overall; best with T1 = T2 (parallel symmetry on the 10) and with F1 = F2 (on the 5bar).
 (3) Corpus formula sin th_C = 3/sqrt(178) vs |V_us| = 0.22431 +- 0.00085 (PDG 2024): numerology null over a/sqrt(b), a <= 10, b <= 300.
 (5) Robustness of the Pass 12945 verdicts over tolerance 0.3/0.5/0.7 dex and coefficient spread 0.3/0.5/0.8.
usage: py -3 analysis/toe_pass12946_flavour.py   (~5 min)"""
import itertools, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
rng = np.random.default_rng(9); N = 1500
def coeffs(sig, sym=False):
    C = np.exp(rng.normal(0, sig, (N, 3, 3))) * np.exp(1j * rng.uniform(0, 2 * np.pi, (N, 3, 3)))
    return (C + np.transpose(C, (0, 2, 1))) / 2 if sym else C
def within(x, t, tol): return np.abs(np.log10(x / t)) < tol

# ---- (1) leptons
Cn, Ce = coeffs(0.5, sym=True), coeffs(0.5)
def lep(L, e, eps):
    L, e = np.array(L, float), np.array(e, float)
    Mn = Cn * eps ** (L[:, None] + L[None, :]); Ye = Ce * eps ** (L[:, None] + e[None, :])
    Un, sn, _ = np.linalg.svd(Mn); Ue, se, _ = np.linalg.svd(Ye)
    U = np.abs(np.einsum("nji,njk->nik", Ue.conj(), Un))  # rows: charged lepton (tau, mu, e), cols: nu (3, 2, 1)
    s12 = U[:, 2, 1] ** 2 / (U[:, 2, 1] ** 2 + U[:, 2, 2] ** 2 + 1e-30); s23 = U[:, 1, 0] ** 2 / (U[:, 1, 0] ** 2 + U[:, 0, 0] ** 2 + 1e-30)
    ok = within(se[:, 2] / se[:, 1], 1 / 207, 0.5) & within(se[:, 1] / se[:, 0], 1 / 16.8, 0.5) & within(sn[:, 1] / sn[:, 0], 0.17, 0.5)
    ok &= within(U[:, 2, 0], 0.149, 0.5) & (s12 > 0.2) & (s12 < 0.45) & (s23 > 0.35) & (s23 < 0.65)
    return ok.mean()
lres = {}
for lab, L in (("parallel L = (0,0,1)", (0, 0, 1)), ("anarchy L = (0,0,0)", (0, 0, 0)), ("hierarchical L = (2,1,0)", (2, 1, 0))):
    best = (0, None)
    for eps in (0.1, 0.15, 0.2, 0.25):
        for e in itertools.product(range(0, 7), repeat=3):
            if not (e[0] >= e[1] >= e[2] == 0): continue
            p = lep(L, e, eps)
            if p > best[0]: best = (p, dict(eps=eps, e=e))
    lres[lab] = dict(P=best[0], **(best[1] or {}))
    print(f"(1) {lab}: best P(all lepton observables) = {best[0]:.4f} at {best[1]}")
res["leptons"] = lres

# ---- (4) SU(5)
C1, C2, C3 = coeffs(0.5), coeffs(0.5), coeffs(0.5)
def su5(T, F, eps, tol=0.5):
    T, F = np.array(T, float), np.array(F, float)
    Yu = C1 * eps ** (T[:, None] + T[None, :]); Yd = C2 * eps ** (T[:, None] + F[None, :]); Ye = C3 * eps ** (F[:, None] + T[None, :])
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd); se = np.linalg.svd(Ye, compute_uv=False)
    V = np.abs(np.einsum("nji,njk->nik", Uu.conj(), Ud))
    ok = within(su[:, 1] / su[:, 0], 1 / 290, tol) & within(su[:, 2] / su[:, 1], 1 / 600, tol) & within(sd[:, 1] / sd[:, 0], 1 / 50, tol)
    ok &= within(sd[:, 2] / sd[:, 1], 1 / 20, tol) & within(V[:, 2, 1], 0.225, tol) & within(V[:, 1, 0], 0.042, tol) & within(V[:, 2, 0], 0.0037, tol)
    ok &= within(se[:, 1] / se[:, 0], 1 / 16.8, tol) & within(se[:, 2] / se[:, 1], 1 / 207, tol)
    return ok.mean()
cats = {"any": (0, None), "T1 = T2 (10 symmetric)": (0, None), "F1 = F2 (5bar symmetric)": (0, None)}
for eps in (0.15, 0.2, 0.25):
    for T in itertools.product(range(0, 5), repeat=3):
        if not (T[0] >= T[1] >= T[2] == 0): continue
        for F in itertools.product(range(0, 4), repeat=3):
            if not (F[0] >= F[1] >= F[2] == 0): continue
            p = su5(T, F, eps); cfg = dict(eps=eps, T=T, F=F)
            if p > cats["any"][0]: cats["any"] = (p, cfg)
            if T[0] == T[1] and p > cats["T1 = T2 (10 symmetric)"][0]: cats["T1 = T2 (10 symmetric)"] = (p, cfg)
            if F[0] == F[1] and p > cats["F1 = F2 (5bar symmetric)"][0]: cats["F1 = F2 (5bar symmetric)"] = (p, cfg)
res["su5"] = {k: dict(P=v[0], **(v[1] or {})) for k, v in cats.items()}
for k, v in cats.items():
    print(f"(4) SU(5) {k}: best P(9 observables) = {v[0]:.4f} at {v[1]}")

# ---- (3) Cabibbo numerology null
target, sig = 0.22431, 0.00085
claim = 3 / math.sqrt(178)
vals = set()
for a in range(1, 11):
    for b in range(a * a + 1, 301):
        vals.add(round(a / math.sqrt(b), 9))
hits = [v for v in vals if abs(v - target) <= abs(claim - target)]
dens = len([v for v in vals if 0.2 <= v <= 0.25]) / 0.05
res["cabibbo"] = dict(claim=claim, pull=(claim - target) / sig, n_grammar=len(vals), n_as_close_or_closer=len(hits),
                      expected_hits=dens * 2 * abs(claim - target))
print(f"(3) sin th_C = 3/sqrt178 = {claim:.5f} ({(claim - target) / sig:+.2f} sigma); {len(hits)} expressions a/sqrt(b) (a<=10, b<=300) are as close or closer "
      f"(density predicts {dens * 2 * abs(claim - target):.1f}) -> no evidence beyond the grammar")

# ---- (5) robustness of Pass 12945 verdicts (quark sector, 7 observables)
T7 = dict(r_ct=1 / 290, r_uc=1 / 600, r_sb=1 / 50, r_ds=1 / 20, Vus=0.225, Vcb=0.042, Vub=0.0037)
def q7(Q, u, d, eps, sig, tol):
    global rng
    A, B = coeffs(sig), coeffs(sig)
    Q, u, d = map(lambda x: np.array(x, float), (Q, u, d))
    Yu = A * eps ** (Q[:, None] + u[None, :]); Yd = B * eps ** (Q[:, None] + d[None, :])
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd)
    V = np.abs(np.einsum("nji,njk->nik", Uu.conj(), Ud))
    obs = [su[:, 1] / su[:, 0], su[:, 2] / su[:, 1], sd[:, 1] / sd[:, 0], sd[:, 2] / sd[:, 1], V[:, 2, 1], V[:, 1, 0], V[:, 2, 0]]
    ok = np.ones(N, bool)
    for o, t in zip(obs, T7.values()): ok &= within(o, t, tol)
    return ok.mean()
rob = {}
for sig in (0.3, 0.5, 0.8):
    for tol in (0.3, 0.5, 0.7):
        fn = q7((3, 2, 0), (5, 2, 0), (1, 0, 0), 0.2, sig, tol)
        sym = max(q7((a, a, 0), (b, b, 0), (c, c, 0), e, sig, tol) for a in range(0, 5) for b in range(0, 7) for c in range(0, 4) for e in (0.15, 0.2, 0.25))
        rob[f"sigma {sig}, tol {tol}"] = dict(FN=fn, best_12_symmetric=sym)
        print(f"(5) sigma {sig}, tol {tol} dex: FN P = {fn:.3f}; best 1-2-symmetric P = {sym:.4f}")
res["robustness"] = rob
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12946_flavour.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12946_flavour.json")

# ---- (3b) narrow corpus grammar q/sqrt(Phi_n(q)^2 + q^2), q prime power 2..13, n = 1..6 cyclotomic
def cyc(n, q):
    return {1: q - 1, 2: q + 1, 3: q * q + q + 1, 4: q * q + 1, 5: q ** 4 + q ** 3 + q * q + q + 1, 6: q * q - q + 1}[n]
narrow = sorted({q / math.sqrt(cyc(n, q) ** 2 + q * q) for q in (2, 3, 4, 5, 7, 8, 9, 11, 13) for n in range(1, 7)})
win = abs(claim - target)
nin = [v for v in narrow if 0.15 <= v <= 0.30]
p_narrow = 1 - math.exp(-len(nin) / 0.15 * 2 * win)
res["cabibbo"]["narrow_grammar"] = dict(n_values=len(narrow), n_in_0p15_0p30=len(nin), P_hit_this_close=p_narrow)
print(f"(3b) narrow grammar q/sqrt(Phi_n^2+q^2): {len(narrow)} values, {len(nin)} in [0.15,0.30]; P(one within {win:.5f}) = {p_narrow:.3f}")

# ---- (4b) SO(10)-like: one 16 per generation, T = F
best10 = (0, None)
for eps in (0.15, 0.2, 0.25):
    for T in itertools.product(range(0, 5), repeat=3):
        if not (T[0] >= T[1] >= T[2] == 0): continue
        p = su5(T, T, eps)
        if p > best10[0]: best10 = (p, dict(eps=eps, T=T))
res["so10_T_equals_F"] = dict(P=best10[0], **(best10[1] or {}))
print(f"(4b) SO(10)-like T = F: best P(9 observables) = {best10[0]:.4f} at {best10[1]}")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12946_flavour.json"), "w"), indent=1, default=float)
