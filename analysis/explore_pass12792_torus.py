r"""Pass 12792 (4): does colour filtering survive fluctuating torus holonomies?  (reuses the Pass 12791 Delta(27) class-sum machinery)
(1) global minimum of |C_J| over the maximal torus; (2) Gaussian torus noise around the clock element Z: static (<|C_J|>) vs fast (|<C_J>|);
(3) a fully disordered torus holonomy (Haar, <tr P> = 0), annealed: confinement-like disorder as a colour filter.
usage: py -3 analysis/explore_pass12792_torus.py"""

import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
w = np.exp(2j * np.pi / 3)
X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, w, w * w])
els = [(a, b, c, (w ** a) * np.linalg.matrix_power(X, b) @ np.linalg.matrix_power(Z, c)) for a in range(3) for b in range(3) for c in range(3)]
chars = []
for a, b, c, U in els:
    t3 = np.trace(U); tL2 = 0.5 * (t3 ** 2 - np.trace(U @ U))
    chars.append(dict(a=a, b=b, c=c, central=(b == 0 and c == 0), tr3=complex(np.round(t3, 12)), trLambda2=complex(np.round(tL2, 12))))
ok_chars = all(abs(x["tr3"]) < 1e-9 and abs(x["trLambda2"]) < 1e-9 for x in chars if not x["central"])
print("Delta(27): every non-central element has tr_3 = tr_Lambda2 = 0:", ok_chars, flush=True)
src = open(os.path.join(HERE, "explore_pass12779_families.py"), encoding="utf-8").read().split("out = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12779_families.py"), "__name__": "f"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, rowspace, GX, r, c, amp, q = (G[k] for k in ("nullspace_mod", "rowspace", "GX", "r", "c", "amp", "q"))
SA = np.vstack([GX, r]) % 3; SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
KA = nullspace_mod(SA, 3) % 3; KB = nullspace_mod(SB, 3) % 3
RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
vA = next(v for v in lA if (v != 0).sum() == 3); vB = next(v for v in lB if (v != 0).sum() == 3 and int(vA @ v) % 3 == 1)
cA = [v for v in lA if (v != 0).sum() == 3 and int(vB @ v) % 3 == 1]
a = np.array([float(amp(v, SA, scale=2)) for v in cA])
Sg = [np.where(v == 1, 1, np.where(v == 2, -1, 0))[:15] for v in cA]
Wt = [tuple(np.round(s_ @ q[:, 2:], 6)) for s_ in Sg]
# fundamental colour weights from the quark Q sites
names = G["names"]; fund = sorted({tuple(np.round(q[i, 2:], 6)) for i in range(15) if names[i] == "Q"})

def CJ_terms(diag):
    """class-sum amplitude for a diagonal colour holonomy diag (3 phases)."""
    tot = 0j
    for amp_v, s_ in zip(a, Sg):
        f = 1.0 + 0j
        for i in range(15):
            if s_[i] == 0 or names[i] not in ("Q", "u^c", "d^c"): continue
            cw = tuple(np.round(q[i, 2:], 6))
            if names[i] == "Q": k = fund.index(cw); quark = s_[i] > 0
            else: k = fund.index(tuple(-x for x in cw)); quark = s_[i] < 0
            f *= diag[k] if quark else np.conj(diag[k])
        tot += amp_v * f
    return tot
core = float(sum(amp_v for amp_v, wv in zip(a, Wt) if all(abs(x) < 1e-9 for x in wv)))
zd = np.array([1, w, w * w]); rng = np.random.default_rng(5); out = dict(neutral_core=core, C_nophase=float(a.sum()))
# (1) torus landscape: global minimum of |C_J| over the maximal torus (phi1, phi2, -phi1-phi2)
g = np.linspace(0, 2 * np.pi, 121)[:-1]; best = (1e9, None)
land = np.zeros((len(g), len(g)))
for i, p1 in enumerate(g):
    for j, p2 in enumerate(g):
        v = abs(CJ_terms(np.exp(1j * np.array([p1, p2, -p1 - p2])))); land[i, j] = v
        if v < best[0]: best = (v, (p1, p2))
out["torus_min"] = best[0]; out["torus_argmin_over_2pi"] = [x / (2 * np.pi) for x in best[1]]
out["fraction_torus_within_5pct_of_core"] = float((land < core * 1.05).mean())
# (2) fluctuations around Z: static (quenched, <|C|>) and fast (annealed, |<C>|) Gaussian torus noise of width sigma
rows = []
for sig in (0.0, 0.1, 0.2, 0.4, 0.8, 1.6, 3.2):
    vals = []
    for _ in range(400):
        d1, d2 = rng.normal(0, sig, 2); vals.append(CJ_terms(zd * np.exp(1j * np.array([d1, d2, -d1 - d2]))))
    vals = np.array(vals); rows.append(dict(sigma=sig, quenched=float(np.abs(vals).mean()), annealed=float(abs(vals.mean()))))
out["fluct_around_Z"] = rows
# (3) fully disordered torus (Haar on the torus, <tr P> = 0): annealed amplitude -> neutral core?
vals = np.array([CJ_terms(np.exp(1j * np.array([p1, p2, -p1 - p2]))) for p1, p2 in rng.uniform(0, 2 * np.pi, (4000, 2))])
out["haar_torus_annealed"] = float(abs(vals.mean())); out["haar_torus_quenched"] = float(np.abs(vals).mean())
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12792_torus.json"), "w"), indent=1)
# (4) refine the torus minimum (is complete colour caging exact?) and list the coloured weight content there
from scipy.optimize import minimize
f = lambda p: abs(CJ_terms(np.exp(1j * np.array([p[0], p[1], -p[0] - p[1]]))))
mins = []
for x0 in [(0.0, np.pi / 2), (np.pi / 2, 0.0), (0.0, -np.pi / 2)] + [tuple(rng.uniform(0, 2 * np.pi, 2)) for _ in range(30)]:
    m = minimize(f, x0, method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-14, maxiter=4000)); mins.append((m.fun, tuple(np.mod(m.x, 2 * np.pi) / (2 * np.pi))))
mins.sort(); out["refined_min"] = mins[0][0]; out["refined_argmin_over_2pi"] = list(mins[0][1])
zeros = sorted({(round(p[0], 4), round(p[1], 4)) for v, p in mins if v < 1e-6})
out["exact_zeros_over_2pi"] = zeros
# weight decomposition: sum of amplitudes by colour weight
from collections import defaultdict
byw = defaultdict(float)
for amp_v, wv in zip(a, Wt): byw[tuple(round(x, 4) for x in wv)] += amp_v
out["amplitude_by_colour_weight"] = {str(k): v for k, v in byw.items()}
print("refined min", mins[0], "zeros", zeros); print(dict(byw))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12792_torus.json"), "w"), indent=1)
# (5) closed form C_J(U) = |A0 + A1 tr(U^2)| on the torus; filtering <=> tr(U^2) = 0 (an N-ality-2 loop), not tr U = 0
A0 = byw[(0.0, 0.0)]; A1 = [v for k_, v in byw.items() if k_ != (0.0, 0.0)][0]
errs = []
for p1, p2 in rng.uniform(0, 2 * np.pi, (500, 2)):
    d = np.exp(1j * np.array([p1, p2, -p1 - p2])); errs.append(abs(abs(CJ_terms(d)) - abs(A0 + A1 * np.sum(d ** 2))))
out["closed_form_max_err"] = float(max(errs)); out["A0"] = A0; out["A1"] = A1; out["A0_minus_A1"] = A0 - A1
test = {"Z=diag(1,w,w2)": zd, "diag(1,-w,-w2)": np.array([1, -w, -w * w]), "diag(-1,-w,w2)": np.array([-1, -w, w * w]), "diag(1,i,-i)": np.array([1, 1j, -1j]), "1": np.ones(3)}
out["named"] = {k_: dict(trU=complex(np.round(v.sum(), 9)).__repr__(), trU2=complex(np.round((v ** 2).sum(), 9)).__repr__(), C_J=float(abs(CJ_terms(v)))) for k_, v in test.items()}
print(json.dumps({k_: out[k_] for k_ in ("closed_form_max_err", "A0", "A1", "A0_minus_A1", "named")}, indent=1))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12792_torus.json"), "w"), indent=1)
