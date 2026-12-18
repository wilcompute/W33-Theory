"""Pass 12974 (Claude track).
(1) Instanton charge lattice: a worldsheet instanton on curve class m C1 + n C2 carries U(1)^6 charge x_a = m p_a + n q_a (flux paired
    with the curve; lies in the span of the Stueckelberg-massive flux columns).  D_S D_S e^{-T} (singlets) is neutral iff
    c(3,2,1) - 2 s_S = m b(W0) + n b(W1) in hypercharge-block totals (equal-Y singlets fix the rest), for integers m, n, c.
    Search |m|,|n| <= 30, c in -10..10 for all 24 Pass-12970 solutions; record whether the curve class is effective (m,n >= 0).
(2) Unification with six light Y=0 doublets (Delta b2 = 3 as chiral superfields) at m_D in [mu0, 1e16], SUSY at mu0 (one loop).
"""
import json, math, os, itertools
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12971_flag_alt_checks.json")))
k = np.array([-2, -2, -2, 1, 1, 4]); Y = k / 6
blocks = [(0, 1, 2), (3, 4), (5,)]
bs = lambda v: np.array([sum(v[i] for i in b) for b in blocks])
target_c = np.array([3, 2, 1])
rows = []
for sol in D["solutions"]:
    W = np.array(sol["W"])
    # the Y=0 doublet component with zero modes: triple S (Y=0) with nonzero index
    ind = lambda w: w[0] * w[1] * (w[0] + w[1]) / 2
    S0 = [S for S in itertools.combinations(range(6), 3) if abs(sum(Y[i] for i in S)) < 1e-12 and abs(ind(W[list(S)].sum(0))) > 0]
    S = S0[0]; s = np.array([sum(1 for i in S if i in b) for b in blocks])
    b0, b1 = bs(W[:, 0]), bs(W[:, 1])
    found = []
    for m in range(-30, 31):
        for n in range(-30, 31):
            for c in range(-10, 11):
                if np.all(c * target_c - 2 * s == m * b0 + n * b1):
                    found.append((m, n, c))
    eff = [f for f in found if f[0] >= 0 and f[1] >= 0 and (f[0], f[1]) != (0, 0)]
    rows.append(dict(S=list(S), solutions=found[:6], n_solutions=len(found), effective=eff[:3]))
res["instanton_lattice"] = dict(n_solutions_with_any=sum(r["n_solutions"] > 0 for r in rows),
                                n_with_effective_curve=sum(len(r["effective"]) > 0 for r in rows), rows=rows)
print("instanton charge lattice: any", res["instanton_lattice"]["n_solutions_with_any"], "effective", res["instanton_lattice"]["n_with_effective_curve"])
print(rows[0])
# (2)
MZ, MSS = 91.1876, 4.86e10
ai = np.array([59.0, 29.57, 8.47]); bSM = np.array([41 / 10, -19 / 6, -7]); bM = np.array([33 / 5, 1, -3])
def run(mD):
    a = ai - bSM / (2 * math.pi) * math.log(MSS / MZ); mu = MSS; b = bM.copy()
    if mD < MSS: b = b + np.array([0, 3, 0])
    else:
        t = (a[1] - a[2]) * 2 * math.pi / (b[1] - b[2])
        if MSS * math.exp(t) > mD:
            a = a - b / (2 * math.pi) * math.log(mD / MSS); mu = mD; b = b + np.array([0, 3, 0])
    t = (a[1] - a[2]) * 2 * math.pi / (b[1] - b[2]); aG = a - b / (2 * math.pi) * t
    return float(mu * math.exp(t)), float(aG[0] - aG[1])
res["unification_light_doublets"] = {f"{m:.0e}": run(m) for m in (1e6, 1e10, MSS, 1e12, 1e14, 1e16)}
print(res["unification_light_doublets"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12974_round.json"), "w"), indent=1, default=str)
