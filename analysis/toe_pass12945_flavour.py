"""Pass 12945 (Claude track): flavour under one fair-null likelihood.
 Targets (order of magnitude at ~1e10 GeV): m_c/m_t 1/290, m_u/m_c 1/600, m_s/m_b 1/50, m_d/m_s 1/20; |V_us| 0.225, |V_cb| 0.042, |V_ub| 0.0037.
 A texture (charges Q, u, d; Y_u_ij = c eps^(Q_i+u_j), Y_d_ij = c' eps^(Q_i+d_j), c log-normal 0.5 with random phase) "matches" a draw when all
 seven observables lie within 0.5 dex; P_match over 2000 draws. CKM = U_u^dag U_d from left singular vectors.
 (1)/(2) Additive charge search (Q3 = u3 = d3 = 0, Q, u, d <= 4/6/3) at eps 0.15-0.25, and the subset with the parallel track's 1-2 symmetry
     (Q1 = Q2, u1 = u2, d1 = d2; analysis/TOE_20261213_EXACT_SPINOR_INTERACTIONS_YUKAWA_PROTECTED_CONTROL.md).
 (3) The earlier "geometric row" claim (Passes 11869-12051: Schmidt spectrum (1, eps, eps^2)) under a fair null: equal log spacing
     r = ln(m2/m1)/ln(m3/m2) for up, down, leptons vs gaps drawn uniformly in [1, 7] (natural log).
 (6) The parallel texture read as a neutrino mass matrix: two comparable heavy + one light = inverted-ordering-like; P(m_light/m_heavy small
     and the two heavy within the IO splitting, m1/m2 >= 0.97).
usage: py -3 analysis/toe_pass12945_flavour.py   (~3 min)"""
import itertools, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
rng = np.random.default_rng(5)
T = dict(r_ct=1 / 290, r_uc=1 / 600, r_sb=1 / 50, r_ds=1 / 20, Vus=0.225, Vcb=0.042, Vub=0.0037)
N = 1500
C1 = np.exp(rng.normal(0, 0.5, (N, 3, 3))) * np.exp(1j * rng.uniform(0, 2 * np.pi, (N, 3, 3)))
C2 = np.exp(rng.normal(0, 0.5, (N, 3, 3))) * np.exp(1j * rng.uniform(0, 2 * np.pi, (N, 3, 3)))
def pmatch(Q, u, d, eps):
    Q, u, d = map(np.array, (Q, u, d))
    Yu = C1 * eps ** (Q[:, None] + u[None, :]); Yd = C2 * eps ** (Q[:, None] + d[None, :])
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd)
    V = np.abs(np.einsum("nji,njk->nik", Uu.conj(), Ud))
    obs = dict(r_ct=su[:, 1] / su[:, 0], r_uc=su[:, 2] / su[:, 1], r_sb=sd[:, 1] / sd[:, 0], r_ds=sd[:, 2] / sd[:, 1],
               Vus=V[:, 0, 1], Vcb=V[:, 1, 2], Vub=V[:, 0, 2])
    # ordering: singular values descending -> generation 3 first; map V indices (heavy first): Vus ~ V[2,1], Vcb ~ V[1,0], Vub ~ V[2,0]
    obs["Vus"], obs["Vcb"], obs["Vub"] = V[:, 2, 1], V[:, 1, 0], V[:, 2, 0]
    ok = np.ones(N, bool)
    for k, t in T.items():
        ok &= np.abs(np.log10(obs[k] / t)) < 0.5
    return ok.mean()
best_all, best_sym = (0, None), (0, None)
for eps in (0.15, 0.2, 0.25):
    for Q1 in range(0, 5):
        for Q2 in range(0, Q1 + 1):
            for u1 in range(0, 7):
                for u2 in range(0, u1 + 1):
                    for d1 in range(0, 4):
                        for d2 in range(0, d1 + 1):
                            sym = (Q1 == Q2 and u1 == u2 and d1 == d2)
                            if not sym and (Q1 - Q2 > 3 or u1 - u2 > 4):
                                pass
                            p = pmatch((Q1, Q2, 0), (u1, u2, 0), (d1, d2, 0), eps)
                            cfg = dict(eps=eps, Q=(Q1, Q2, 0), u=(u1, u2, 0), d=(d1, d2, 0))
                            if p > best_all[0]: best_all = (p, cfg)
                            if sym and p > best_sym[0]: best_sym = (p, cfg)
res["best_additive"] = dict(P=best_all[0], **(best_all[1] or {}))
res["best_with_parallel_12_symmetry"] = dict(P=best_sym[0], **(best_sym[1] or {}))
res["anarchy"] = pmatch((0, 0, 0), (0, 0, 0), (0, 0, 0), 0.2)
print(f"(1/2) best additive texture: P = {best_all[0]:.3f} at {best_all[1]}")
print(f"(1/2) best with the parallel 1-2 symmetry (Q1=Q2, u1=u2, d1=d2): P = {best_sym[0]:.4f} at {best_sym[1]}; anarchy P = {res['anarchy']:.4f}")

# ---- (3) geometric row
logs = dict(up=(math.log(600), math.log(290)), down=(math.log(20), math.log(50)), leptons=(math.log(207), math.log(16.8)))
r = {k: v[0] / v[1] for k, v in logs.items()}
g = rng.uniform(1, 7, (200000, 2)); rr = g[:, 0] / g[:, 1]
pv = {k: float(np.mean(np.abs(np.log(rr)) <= abs(math.log(v)))) for k, v in r.items()}
p_any = 1 - np.prod([1 - x for x in pv.values()])
res["geometric_row"] = dict(r=r, p_each=pv, p_best_of_three=float(1 - (1 - min(pv.values())) ** 3))
print("(3) equal-log-spacing ratio r: " + ", ".join(f"{k} {v:.2f} (p {pv[k]:.2f})" for k, v in r.items())
      + f"; best-of-three look-elsewhere p = {res['geometric_row']['p_best_of_three']:.2f}")

# ---- (6) parallel texture as a neutrino matrix (symmetric Majorana-like, c symmetric)
nm = np.array([[4, 4, 5], [4, 4, 5], [5, 5, 6]], float)
io = {}
for eps in (0.05, 0.1, 0.2):
    C = np.exp(rng.normal(0, 0.5, (20000, 3, 3))) * np.exp(1j * rng.uniform(0, 2 * np.pi, (20000, 3, 3)))
    C = (C + np.transpose(C, (0, 2, 1))) / 2
    s = np.linalg.svd(C * eps ** nm, compute_uv=False)
    pio = float(np.mean((s[:, 1] / s[:, 0] >= 0.97) & (s[:, 2] / s[:, 1] < 0.5)))
    pno = float(np.mean((s[:, 1] / s[:, 0] < 0.3) & (s[:, 1] / s[:, 0] > 0.08)))
    io[str(eps)] = dict(P_IO_like=pio, P_NO_like=pno, median_r21=float(np.median(s[:, 1] / s[:, 0])))
    print(f"(6) eps {eps}: two-heavy ratio median {np.median(s[:, 1] / s[:, 0]):.2f}; P(IO-like, m1/m2 >= 0.97) = {pio:.3f}; P(NO-like m2/m3 0.08-0.3) = {pno:.3f}")
res["neutrino_reading"] = io
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12945_flavour.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12945_flavour.json")
