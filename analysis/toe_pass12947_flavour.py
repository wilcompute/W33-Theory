"""Pass 12947 (Claude track): flavour, part 3.
 (1) SO(10) with two Higgs representations (10_H + 126_H or 120_H): with one FN charge per 16_i, every Yukawa matrix shares the texture eps^(T_i+T_j)
     and differs only in O(1) symmetric coefficients (Higgs charges shift all entries equally). 9 observables as Pass 12946.
 (2) Neutrinoless double beta for the parallel texture read as a Weinberg matrix (L = (0,0,1)): conditional on m2/m3 within 0.3 dex of 0.17,
     m1/m2 from the texture's own draws, measured angles (sin^2 12 0.307, sin^2 13 0.0222), random Majorana phases; m3 = 0.0501 eV.
 (4) Joint SU(5) fit: 9 quark + charged-lepton observables + neutrino (Weinberg ~ eps^(F_i+F_j)): m2/m3 0.17, |U_e3| 0.149, sin^2 12 in
     [0.2,0.45], sin^2 23 in [0.35,0.65] -> 13 observables; best T, F vs anarchic 5bar (F = (0,0,0)).
 (5) Flavour checks on the ledger rows: B' singlet top partner (y' ~ 0.5, M_T 1.5-3 TeV): s_L ~ y' v/(sqrt2 M_T), |V_tb| and Delta T
     (Lavoura-Silva leading form ~ 3 m_t^2 s_L^2/(16 pi s_W^2 c_W^2 M_W^2) [ln(M_T^2/m_t^2) - 1 + ...]); A's heavy quarks at 1e10 mix by ~f_a/M_P.
usage: py -3 analysis/toe_pass12947_flavour.py   (~5 min)"""
import itertools, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
rng = np.random.default_rng(13); N = 1500
def coeffs(sym=False, n=N):
    C = np.exp(rng.normal(0, 0.5, (n, 3, 3))) * np.exp(1j * rng.uniform(0, 2 * np.pi, (n, 3, 3)))
    return (C + np.transpose(C, (0, 2, 1))) / 2 if sym else C
w = lambda x, t, tol=0.5: np.abs(np.log10(x / t)) < tol

def quark_lepton(Yu, Yd, Ye):
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd); se = np.linalg.svd(Ye, compute_uv=False)
    V = np.abs(np.einsum("nji,njk->nik", Uu.conj(), Ud))
    ok = w(su[:, 1] / su[:, 0], 1 / 290) & w(su[:, 2] / su[:, 1], 1 / 600) & w(sd[:, 1] / sd[:, 0], 1 / 50) & w(sd[:, 2] / sd[:, 1], 1 / 20)
    ok &= w(V[:, 2, 1], 0.225) & w(V[:, 1, 0], 0.042) & w(V[:, 2, 0], 0.0037) & w(se[:, 1] / se[:, 0], 1 / 16.8) & w(se[:, 2] / se[:, 1], 1 / 207)
    return ok

# ---- (1) SO(10) two Higgs
A, B, C = coeffs(True), coeffs(True), coeffs(True)
best = (0, None)
for eps in (0.1, 0.15, 0.2, 0.25, 0.3):
    for T in itertools.product(range(0, 5), repeat=3):
        if not (T[0] >= T[1] >= T[2] == 0): continue
        t = np.array(T, float); E = eps ** (t[:, None] + t[None, :])
        p = quark_lepton(A * E, B * E, C * E).mean()
        if p > best[0]: best = (p, dict(eps=eps, T=T))
res["so10_two_higgs"] = dict(P=best[0], **(best[1] or {}))
print(f"(1) SO(10) two Higgs, additive T: best P(9 observables) = {best[0]:.4f} at {best[1]}  (m_c/m_t and m_s/m_b share eps^(2(T2-T3)): 1/290 vs 1/50)")

# ---- (2) 0nubb for the parallel texture
L = np.array([0, 0, 1.0]); n2 = 40000
Cn = coeffs(True, n2); s = np.linalg.svd(Cn * 0.2 ** (L[:, None] + L[None, :]), compute_uv=False)
sel = w(s[:, 1] / s[:, 0], 0.17, 0.3)
r12 = (s[:, 2] / s[:, 1])[sel]
m3 = 0.0501; m2 = 0.17 * m3
m1 = r12 * m2
s12, s13 = 0.307, 0.0222; c13 = 1 - s13
a, b = rng.uniform(0, 2 * np.pi, m1.size), rng.uniform(0, 2 * np.pi, m1.size)
mbb = np.abs((1 - s12) * c13 * m1 + s12 * c13 * m2 * np.exp(1j * a) + s13 * m3 * np.exp(1j * b))
summ = m1 + m2 + m3
res["0nubb"] = dict(n_selected=int(sel.sum()), m1_median=float(np.median(m1)), mbb_median=float(np.median(mbb)),
                    mbb_90=[float(np.percentile(mbb, 5)), float(np.percentile(mbb, 95))], sum_median=float(np.median(summ)),
                    sum_90=[float(np.percentile(summ, 5)), float(np.percentile(summ, 95))])
print(f"(2) parallel texture as Weinberg matrix: m1 median {np.median(m1) * 1e3:.1f} meV; m_bb median {np.median(mbb) * 1e3:.1f} meV "
      f"(90%: {np.percentile(mbb, 5) * 1e3:.1f}-{np.percentile(mbb, 95) * 1e3:.1f}); Sum m_nu median {np.median(summ):.3f} eV "
      f"(90%: {np.percentile(summ, 5):.3f}-{np.percentile(summ, 95):.3f}); LEGEND-1000/nEXO reach ~ 9-20 meV")

# ---- (4) joint SU(5) with neutrinos
C1, C2, C3, Cw = coeffs(), coeffs(), coeffs(), coeffs(True)
def joint(T, F, eps):
    T, F = np.array(T, float), np.array(F, float)
    ok = quark_lepton(C1 * eps ** (T[:, None] + T[None, :]), C2 * eps ** (T[:, None] + F[None, :]), C3 * eps ** (F[:, None] + T[None, :]))
    Ye = C3 * eps ** (F[:, None] + T[None, :]); Mn = Cw * eps ** (F[:, None] + F[None, :])
    Ue, _, _ = np.linalg.svd(Ye); Un, sn, _ = np.linalg.svd(Mn)
    U = np.abs(np.einsum("nji,njk->nik", Ue.conj(), Un))
    s12_ = U[:, 2, 1] ** 2 / (U[:, 2, 1] ** 2 + U[:, 2, 2] ** 2 + 1e-30); s23_ = U[:, 1, 0] ** 2 / (U[:, 1, 0] ** 2 + U[:, 0, 0] ** 2 + 1e-30)
    ok &= w(sn[:, 1] / sn[:, 0], 0.17) & w(U[:, 2, 0], 0.149) & (s12_ > 0.2) & (s12_ < 0.45) & (s23_ > 0.35) & (s23_ < 0.65)
    return ok.mean()
cats = {"any": (0, None), "anarchic 5bar F=(0,0,0)": (0, None), "parallel-like F=(1,1,0)": (0, None)}
for eps in (0.15, 0.2, 0.25):
    for T in itertools.product(range(0, 5), repeat=3):
        if not (T[0] >= T[1] >= T[2] == 0): continue
        for F in itertools.product(range(0, 3), repeat=3):
            if not (F[0] >= F[1] >= F[2] == 0): continue
            p = joint(T, F, eps); cfg = dict(eps=eps, T=T, F=F)
            if p > cats["any"][0]: cats["any"] = (p, cfg)
            if F == (0, 0, 0) and p > cats["anarchic 5bar F=(0,0,0)"][0]: cats["anarchic 5bar F=(0,0,0)"] = (p, cfg)
            if F == (1, 1, 0) and p > cats["parallel-like F=(1,1,0)"][0]: cats["parallel-like F=(1,1,0)"] = (p, cfg)
res["joint_su5"] = {k: dict(P=v[0], **(v[1] or {})) for k, v in cats.items()}
for k, v in cats.items():
    print(f"(4) joint 13 observables, {k}: best P = {v[0]:.4f} at {v[1]}")

# ---- (5) ledger-row flavour checks
mt, MW, sW2 = 172.7, 80.37, 0.231
b5 = {}
for M in (1500, 2000, 3000):
    sL = 0.5 * 246 / (math.sqrt(2) * M)
    dT = 3 * mt ** 2 * sL ** 2 / (16 * math.pi * sW2 * (1 - sW2) * MW ** 2) * (math.log(M ** 2 / mt ** 2) - 1 + 0.5)
    b5[str(M)] = dict(s_L=sL, Vtb=math.sqrt(1 - sL ** 2), dT=dT)
    print(f"(5) B' top partner M_T {M} GeV, y' 0.5: s_L {sL:.3f}, |V_tb| {math.sqrt(1 - sL ** 2):.4f} (meas 1.010 +- 0.027), Delta T ~ {dT:.3f} (bound ~0.1)")
res["Bprime_flavour"] = b5
res["A_heavy_quark_mixing"] = dict(mixing=3e10 / 2.435e18, note="negligible flavour effect")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12947_flavour.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12947_flavour.json")
