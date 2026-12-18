"""Pass 12980, parts 2, 4, 5.
 (A) the flat hidden twists that cancel Q = m^2 + n^2: S, H in E6 (hidden commutant) with norm 4 mod 6 each and S.H = 0 mod 3; what hidden gauge group survives; gaugino condensation.
 (B) falsifier table for K = 1/a_BL - 3/a_2 + 2/a_3: how far any new field moves ln m_W' and the predicted M_t.
 (C) flavour from the cubic T_abc on H^1(L): does an anarchic cubic give the quark pattern?"""
import itertools, json, math, os, io, contextlib
from collections import Counter
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}; pi = math.pi
# (A) E6 roots inside E8: orthogonal to an A2
R = []
for i, j in itertools.combinations(range(8), 2):
    for s, t in itertools.product((2, -2), repeat=2): v = [0] * 8; v[i], v[j] = s, t; R.append(v)
R = np.array(R + [list(s) for s in itertools.product((1, -1), repeat=8) if np.prod(s) == 1]); a, b = np.array([2, -2, 0, 0, 0, 0, 0, 0]), np.array([0, 2, -2, 0, 0, 0, 0, 0]); r6 = R[(R @ a == 0) & (R @ b == 0)]; assert len(r6) == 72
gen = r6 @ np.array([1000.1, 301.7, 97.3, 31.9, 11.3, 3.77, 1.31, .41]); pos = r6[gen > 0]; sums = {tuple(x + y) for x in pos for y in pos if x @ y == -4}; B = np.array([x for x in pos if tuple(x) not in sums]); assert len(B) == 6
W = np.array(list(itertools.product(range(3), repeat=6))) @ B; nm = ((W ** 2).sum(1) // 4) % 6; Ph = (r6 @ W.T // 4) % 3
def comps(idx):
    left, out = set(idx), []
    while left:
        st = [left.pop()]; c = set(st)
        while st:
            r = st.pop()
            for q in [q for q in left if r6[r] @ r6[q] != 0]: left.discard(q); c.add(q); st.append(q)
        out.append((int(np.linalg.matrix_rank(r6[sorted(c)])), len(c)))
    return sorted(out, reverse=True)
NAME = {(1, 2): ("SU2", 2), (2, 6): ("SU3", 3), (3, 12): ("SU4", 4), (4, 20): ("SU5", 5), (5, 30): ("SU6", 6), (4, 24): ("SO8", 6), (5, 40): ("SO10", 8)}
four = np.where(nm == 4)[0]; cen = Counter()
for s in four[:60]:
    for h in four:
        if (W[s] @ W[h] // 4) % 3: continue
        cen[tuple(comps(np.where((Ph[:, s] == 0) & (Ph[:, h] == 0))[0]))] += 1
res["hidden_groups"] = []
M, aU, MP = 3e16, 46.2, 2.435e18
for k, v in sorted(cen.items(), key=lambda t: -sum(x[1] for x in t[0])):
    nms = [NAME[x] for x in k]; hd = max([n for _, n in nms], default=0)
    row = dict(group=" x ".join(n for n, _ in nms) or "U1^6", count=v, dual_coxeter_max=hd)
    if hd: row.update(soft_mass_if_alpha_equal=(M * math.exp(-2 * pi * aU / (3 * hd))) ** 3 / MP ** 2, alpha_h_inv_needed=3 * hd / (2 * pi) * math.log(M / (9e10 * MP ** 2) ** (1 / 3)))
    res["hidden_groups"].append(row); print("(A)", row)
assert len(four) and cen
# (B)
def below(bBY): pass
# b contributions (d(1/alpha)/dlnmu = -b/2pi) of a Weyl / complex scalar in (d3, d2, Y)
def b_(d3, d2, Y, k): t = lambda d, n: {1: F(0), n: F(1, 2)}.get(d, F(n) if d == n * n - 1 else None); return (k * d3 * d2 * F(3, 5) * Y * Y, k * d3 * t(d2, 2), k * d2 * t(d3, 3))
def J(b): return 5 * b[0] - 9 * b[1] + 4 * b[2]
sm = (F(41, 10), F(-19, 6), F(-7)); J0 = J(sm); assert J0 == 21
w, s = F(2, 3), F(1, 3); fields = {"singlet vectorlike top (T)": (b_(3, 1, F(2, 3), 2 * w), 2e3), "vectorlike quark doublet (Q)": (b_(3, 2, F(1, 6), 2 * w), 2e3), "vectorlike lepton doublet / higgsino": (b_(1, 2, F(1, 2), 2 * w), 1e3), "vectorlike d quark or KSVZ triplet (Y = -1/3)": (b_(3, 1, F(1, 3), 2 * w), 2e3), "KSVZ quark Y = 0": (b_(3, 1, F(0), 2 * w), 5e10 / 10), "wino triplet": (b_(1, 3, F(0), w), 1e3), "gluino": (b_(8, 1, F(0), w), 2e3), "second Higgs doublet": (b_(1, 2, F(1, 2), s), 1e3), "complete 5 + 5bar": (tuple(x + y for x, y in zip(b_(3, 1, F(1, 3), 2 * w), b_(1, 2, F(1, 2), 2 * w))), 2e3), "split SUSY (gluino, wino, higgsinos)": (tuple(sum(z) for z in zip(b_(8, 1, F(0), w), b_(1, 3, F(0), w), b_(1, 2, F(1, 2), 2 * w))), 2e3), "singlet fermion (N, axion, dark matter)": (b_(1, 1, F(0), w), 1e3)}
res["falsifiers"] = []; mW = 2.8e10; dM = -.114 * 0
th = json.load(open(os.path.join(ROOT, "data", "toe_pass12976_threshold.json"))); slope = 1 / 1.6                        # GeV of M_t per decade of v' along lambda(v') = fixed
inv = json.load(open(os.path.join(ROOT, "data", "toe_pass12976_threshold.json")))["vprime_from_Mt"]["45 r=1.01"]; slope = .54 / math.log10(inv["172.33"] / inv["172.87"])
for n, (b, m) in fields.items():
    j = J(b); tot = float(J0 + j); L0 = math.log(mW / 91.19); Lm = math.log(m / 91.19); lnw = Lm + (L0 - Lm) * 21 / tot if tot > 0 else float("inf"); dec = (lnw - L0) / math.log(10)
    row = dict(field=n, mass_GeV=m, J=str(j), shift_decades=dec, dMt_gauge_part=-slope * dec, verdict="harmless" if abs(slope * dec) < .2 else ("tension" if abs(slope * dec) < .8 else "excludes the prediction")); res["falsifiers"].append(row); print(f"(B) {n} at {m:.0e}: J = {j}, v' moves {dec:+.2f} decades, M_t {-slope * dec:+.2f} GeV (couplings only) -> {row['verdict']}")
res["Mt_per_decade"] = slope
# (C)
G = {"__file__": os.path.join(ROOT, "analysis", "toe_pass12977_flavour.py"), "__name__": "x"}; exec(open(G["__file__"], encoding="utf-8").read().split("S1, S2, S3")[0], G); rng = np.random.default_rng(4); n = 100000
z = lambda *sh: rng.normal(size=sh) + 1j * rng.normal(size=sh); T = z(n, 3, 3, 3); hu, hd = z(n, 3), z(n, 3); P = float(G["ok"](G["obs"](np.einsum("nabc,nc->nab", T, hu), np.einsum("nabc,nc->nab", T, hd))).mean())
o = np.median(G["obs"](np.einsum("nabc,nc->nab", T, hu), np.einsum("nabc,nc->nab", T, hd)), 0); res["cubic_flavour"] = dict(P=P, median=o.round(3).tolist()); print("(C) anarchic cubic T_abc h_c: P =", P, "median ratios", o.round(3).tolist())
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12980_rest.json"), "w"), indent=1, default=str)
