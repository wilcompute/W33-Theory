"""Pass 12979, parts 2, 4, 5.
 (A) K = 1/a_BL - 3/a_2 + 2/a_3 is one-loop RG invariant above v' for ANY number of families, (H_L+H_R) pairs, with or without supersymmetry, and tower by tower on T^2/Z3.
     Unification sets K = 0, so v' is fixed by low-energy couplings alone: 5/a_1 - 9/a_2 + 4/a_3 = 0 at m_W'.  Two-loop check with superpartners at m_S.
 (B) fixed-point fields: electric charges, and the mod-27 argument that E6-compatible fields cannot cancel the gaugino anomaly.
 (C) hidden SU(3): gravitational production versus T_RH; supersymmetry breaking by gaugino condensation."""
import itertools, json, math, os
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
k = lambda b: b["BL"] - 3 * b["2"] + 2 * b["3"]
gauge = {"BL": F(0), "2": F(-22, 3), "3": F(-11)}; fam = {"BL": F(4, 3), "2": F(4, 3), "3": F(4, 3)}; H = {"BL": F(1, 2), "2": F(1, 6), "3": F(0)}   # H = one H_L + H_R scalar pair
sg = {"BL": F(0), "2": F(-6), "3": F(-9)}; sfam = {x: F(2) for x in fam}; sH = {x: 3 * H[x] for x in H}
extra = {"bidoublet (1,2,2)": {"BL": F(0), "2": F(1, 3), "3": F(0)}, "SU(2) triplets Delta_L + Delta_R": {"BL": F(3), "2": F(2, 3), "3": F(0)}, "colour octet scalar": {"BL": F(0), "2": F(0), "3": F(1, 2)}}
inv = {"gauge bosons": k(gauge), "one family": k(fam), "H_L + H_R": k(H), "vector superfields": k(sg), "family superfields": k(sfam), "Higgs superfields": k(sH), **{n: k(v) for n, v in extra.items()}}
res["K_contributions"] = {n: str(v) for n, v in inv.items()}; print("(A) contribution to dK/dlnmu:", res["K_contributions"])
assert all(v == 0 for n, v in inv.items() if n not in extra) and all(inv[n] != 0 for n in extra)
# two-loop with superpartners at m_S
G = {"__name__": "x", "__file__": os.path.join(ROOT, "analysis", "toe_pass12976_threshold.py")}; exec(open(G["__file__"], encoding="utf-8").read().split("base = predict")[0], G)
traj, vprime, b0, B0, OFF3 = (G[x] for x in ("traj", "vprime", "b0", "B0", "OFF3")); pi = math.pi
def susy(nH=1):
    grp = [1, 2, 2, 3]; q = lambda x: 3 / 8 * x * x; ch = [(3, (1, 2, 1, 3), q(1 / 3)), (3, (1, 1, 2, 3), q(1 / 3)), (3, (1, 2, 1, 1), q(1)), (3, (1, 1, 2, 1), q(1)), (2 * nH, (1, 2, 1, 1), q(1)), (2 * nH, (1, 1, 2, 1), q(1))]
    CG = {1: 0, 2: 2, 3: 3}; b = np.array([-3. * CG[g] for g in grp]); B = np.diag([-6. * CG[g] ** 2 for g in grp])
    for m, d, qq in ch:
        dm = np.prod(d); S = [m * (dm * qq if g == 1 else (0 if d[i] == 1 else .5 * dm / d[i])) for i, g in enumerate(grp)]; C = [qq if g == 1 else (0 if d[i] == 1 else (g * g - 1) / (2 * g)) for i, g in enumerate(grp)]
        for i, g in enumerate(grp):
            b[i] += S[i]; B[i, i] += 2 * CG[g] * S[i]
            for j in range(4): B[i, j] += 4 * S[i] * C[j]
    return b, B
bs, Bs = susy(); assert np.allclose(bs, [9, 1, 1, -3]), bs
def mism(Mt, f, dS, nH=1):
    """dS = ln(m_S / m_W'); None = no superpartners"""
    t = vprime(Mt, f); s = traj(Mt, .118); g = s(t)[1]; tw = t + math.log(g / math.sqrt(2)); gY, g, g3, _, _ = s(tw); p = lambda x: 8 * pi ** 2 / x ** 2
    y = np.array([5 / 2 * (3 / 5 * p(gY) - 3 / 5 * p(g) + .1), p(g), p(g), p(g3)]); u0 = 0.
    if dS is None or dS > 0:
        ev = lambda u, y: y[1] - y[3]; ev.terminal = True; q = solve_ivp(lambda u, y: -(b0 + B0 @ (1 / y) / 2), (0, 30 if dS is None else dS), y, events=ev, rtol=1e-9); y = q.y[:, -1]; u0 = q.t[-1]
        if len(q.t_events[0]): return y[0] - y[3], math.log(Mt - OFF3) + tw + u0, y[3]
    b, B = susy(nH); ev = lambda u, y: y[1] - y[3]; ev.terminal = True; q = solve_ivp(lambda u, y: -(b + B @ (1 / y) / 2), (0, 40), y, events=ev, rtol=1e-9); return q.y[0, -1] - q.y[3, -1], math.log(Mt - OFF3) + tw + u0 + q.t[-1], q.y[3, -1]
res["susy_scale"] = {}
for dS in (None, 10, 7, 4, 0):
    m = brentq(lambda M: mism(M, 0., dS)[0], 172.2, 173.6, xtol=1e-4); _, lU, aU = mism(m, 0., dS); res["susy_scale"][str(dS)] = dict(Mt=m, M_U=math.exp(lU), alpha_U_inv=aU / 2 / pi); print(f"    superpartners at m_W' x e^{dS}: M_t {m:.3f}  M_U {math.exp(lU):.2e}  1/alpha_U {aU / 2 / pi:.1f}")
# low-energy form
def inv_low(Mt):
    s = traj(Mt, .118); f = lambda t: 5 * (3 / 5) / s(t)[0] ** 2 - 9 / s(t)[1] ** 2 + 4 / s(t)[2] ** 2; t = brentq(f, 5, 33); return math.exp(t) * (Mt - OFF3)
res["scale_from_couplings"] = inv_low(172.6); print("    5/a1 - 9/a2 + 4/a3 = 0 at mu =", f"{inv_low(172.6):.2e} GeV (= m_W')")
# (B)
A = {(0, 0): 0, (1, 0): 1, (0, 1): -1, (2, 0): 7, (0, 2): -7, (1, 1): 0, (3, 0): 27, (0, 3): -27, (2, 1): 14, (1, 2): -14, (2, 2): 0}; dim = lambda r: (r[0] + 1) * (r[1] + 1) * (r[0] + r[1] + 2) // 2; tri = lambda r: (r[0] - r[1]) % 3
bad = 0; n = 0
for r in itertools.product(A, repeat=3):
    if sum(map(tri, r)) % 3: continue
    n += 1; tot = sum(A[r[i]] * dim(r[(i + 1) % 3]) * dim(r[(i + 2) % 3]) for i in range(3)); bad += tot % 27 != 0
need = [27 * (a - b) for a, b in ((F(1, 3), F(0)), (F(0), F(-1, 3)), (F(-1, 3), F(1, 3)))]
res["mod27"] = dict(E6_compatible_reps_checked=n, violations=bad, gaugino_sum_per_phase=[str(x) for x in need]); print("(B) E6-compatible reps with A_1+A_2+A_3 != 0 mod 27:", bad, "of", n, "; gaugino needs", res["mod27"]["gaugino_sum_per_phase"]); assert bad == 0 and all(x % 27 for x in need)
Q3L = (F(-2, 3), F(1, 3), F(1, 3)); res["charges"] = {"(3,1,1) colour triplet": "0", "(1,3,1)": [str(x) for x in Q3L]}; print("    electric charges: colour triplet singlet under L, R: 0 (a quark needs 2/3 or -1/3); colourless (1,3,1):", res["charges"]["(1,3,1)"])
# (C)
MP = 2.435e18; res["hidden"] = {}
for T in (2e8, 1e10, 1e12, 1e13, 1e15):
    eps = (T / MP) ** 3; r = eps * 6e5 / .8e-9; res["hidden"][f"{T:.0e}"] = dict(energy_fraction=eps, over_dark_matter=r); print(f"(C) T_RH {T:.0e}: hidden energy fraction {eps:.1e}, glueballs / dark matter today ~ {r:.1e} (m = 6e5 GeV)")
res["hidden"]["T_RH_for_all_DM"] = (0.8e-9 / 6e5) ** (1 / 3) * MP; Lc = (9e10 * MP ** 2) ** (1 / 3); res["condensation"] = dict(Lambda_needed_for_soft_masses_above_vprime=Lc, alpha_h_inv=9 / (2 * pi) * math.log(3e16 / Lc), soft_mass_if_alpha_h_equals_alpha_U=(3e16 * math.exp(-2 * pi * 46.2 / 9)) ** 3 / MP ** 2)
print("    glueballs are all the dark matter at T_RH ~", f"{res['hidden']['T_RH_for_all_DM']:.1e}", "; condensation:", res["condensation"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12979_invariant.json"), "w"), indent=1, default=str)
