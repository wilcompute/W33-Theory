r"""Pass 12815a -- hidden matter of the explicit 3-generation Z3 model resolved into (SU(3)_h, SO(8)_h) representations, and
the two-step confinement chain:  SO(8)_h (b = 9) confines at Lambda_8; SU(3)_h has b = 0 above its matter threshold, so if
its matter is SO(8)-charged it decouples near Lambda_8 and pure SU(3)_h (b = 9) confines at
     Lambda_3 = M_h exp(-8 pi^2 / (9 g_s^2))      (g unchanged between M_s and M_h because b = 0).
Compared with the dark-energy scale rho_DE^{1/4} = 2.3 meV and with a hidden-theta axion of mass Lambda_3^2/f, f ~ M_P.
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12813_z3orbifold as m
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12813_three_gen.json")))
V = np.array(d["V"]); a1 = np.array(d["a1"]); a3 = np.array(d["a3"]); z = np.zeros(16)
g, u, tw = m.spectrum(V, (a1, a3, z))
comps = m.components(g)
hid = [c for c in comps if np.linalg.norm(c[:, :8]) < 1e-6]
h3 = [c for c in hid if len(c) == 6][0]; h8 = [c for c in hid if len(c) == 24][0]
def proj(w, c):
    P = c[np.linalg.svd(c, full_matrices=False)[2] is not None and slice(None)]
    Q, _ = np.linalg.qr(c.T); Q = Q[:, :np.linalg.matrix_rank(c)]
    return Q @ (Q.T @ w)
weights = [(w, 3, "U") for w in u]
for n, (s0, s1) in tw.items():
    weights += [(w, 1, f"T{n}") for w in s0] + [(w, 3, f"T{n}osc") for w in s1]
# classify each weight by norms of its projections onto SU(3)_h and SO(8)_h spans
tab = {}
for w, mult, sec in weights:
    n3 = round(float(np.linalg.norm(proj(w, h3)) ** 2), 4); n8 = round(float(np.linalg.norm(proj(w, h8)) ** 2), 4)
    if n3 == 0 and n8 == 0: continue
    key = f"|w3|^2={n3},|w8|^2={n8}"; tab[key] = tab.get(key, 0) + mult
# SU(3) weights of 3 have |w|^2 = 2/3; SO(8) vector/spinor weights have |w|^2 = 1
both = sum(v for k, v in tab.items() if "w3|^2=0.0," not in k and "w8|^2=0.0" not in k)
only3 = sum(v for k, v in tab.items() if "w8|^2=0.0" in k and "w3|^2=0.0," not in k)
only8 = sum(v for k, v in tab.items() if "w3|^2=0.0," in k and "w8|^2=0.0" not in k)
inv_a = 47.25; g2 = 4 * np.pi / inv_a; Ms = 10 ** 17.43; Mp = 2.435e18
L8 = Ms * np.exp(-8 * np.pi ** 2 / (9 * g2))
supp = np.exp(-8 * np.pi ** 2 / (9 * g2))
L3 = L8 * supp
H0 = 1.44e-42  # GeV
res = dict(classes=tab, states_charged_under_both=both, only_SU3=only3, only_SO8=only8,
           log10_Lambda8=float(np.log10(L8)), suppression=float(supp), Lambda3_GeV_if_Mh_eq_Lambda8=float(L3),
           Lambda3_meV=float(L3 * 1e12), rho_DE_quarter_meV=2.3, axion_mass_over_H0=float(L3 ** 2 / Mp / H0),
           sensitivity="d ln Lambda3 / d ln(1/alpha_str) = %.1f" % (2 * 8 * np.pi ** 2 / (9 * g2)))
# required alpha_str^{-1} for exact 2.3 meV
from scipy.optimize import brentq
def lam3(ia):
    gg = 4 * np.pi / ia; s_ = np.exp(-8 * np.pi ** 2 / (9 * gg)); return Ms * s_ * s_
res["inv_alpha_for_exact_DE"] = float(brentq(lambda ia: np.log(lam3(ia)) - np.log(2.3e-12), 30, 60))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12815_hidden_reps.json"), "w"), indent=1)
