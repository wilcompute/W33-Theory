"""Pass 12966 (Claude track).
(1) Effectivity of the anomaly class for the one-bundle flag sums (Pass 12965): orientation from the index formula,
    int (p w1 + q w2)^3 = 3 p q (p+q); D = c2(TX) - c2(V) paired with w1, w2 gives its curve class.
(2) Higgs zero modes: Bott-Borel-Weil proxy - zero modes of the twisted Dirac operator for L(lam) vanish in all degrees iff lam is
    singular (lam _|_ a root); index-0 bundles of the solutions are singular -> no zero modes -> Higgs must come from the family 27s.
    Yukawa then needs total T^2 charge 3 mu1 cancelled by End(V) singlets S_ij (charge mu_i - mu_j): search products of up to two.
(3) GUT threshold from the parallel renormalizable E6 vacuum's massless (8,1)_0 + (1,3)_0 (b11c... b70f7d2fe s1): one-loop
    mismatch with an octet and/or weak triplet chiral superfield at M_A in [mu0, 1e16], SUSY at mu0 = 4.86e10."""
import json, math, os, itertools
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
# (1)
def top(a, b, c):  # integral of w_a w_b w_c from the cubic form 3pq(p+q): coefficients
    tbl = {(1, 1, 1): 0, (2, 2, 2): 0, (1, 1, 2): 1, (1, 2, 2): 1}
    return tbl[tuple(sorted((a, b, c)))]
# x1 = w1, x2 = w2 - w1 ; D = 3 x1^2 + 6 x1 x2 = 3 w1^2 + 6 w1 (w2 - w1) = -3 w1^2 + 6 w1 w2
Dw = {(1, 1): -3, (1, 2): 6}
pair = [sum(c * top(*k, i) for k, c in Dw.items()) for i in (1, 2)]
res["anomaly_class_pairings_w1_w2"] = pair
res["anomaly_class_effective"] = all(v >= 0 for v in pair)
# (2)
mus = [(-1, -2), (0, 2), (1, 0)]
sing = lambda l: l[0] == 0 or l[1] == 0 or l[0] + l[1] == 0
res["index0_bundles_singular"] = [sing(m) for m in mus[1:]]
S = {f"S{i+1}{j+1}": (mus[i][0] - mus[j][0], mus[i][1] - mus[j][1]) for i in range(3) for j in range(3) if i != j}
target = (-3 * mus[0][0], -3 * mus[0][1])
res["yukawa_27cubed_singlet_products"] = [list(c) for n in (1, 2) for c in itertools.combinations_with_replacement(S, n)
                                          if tuple(map(sum, zip(*[S[k] for k in c]))) == target]
res["singlet_zero_mode_indices"] = {k: v[0] * v[1] * (v[0] + v[1]) // 2 for k, v in S.items()}
# (3) unification with octet/triplet thresholds
MZ, MSS = 91.1876, 4.86e10
ai = np.array([59.0, 29.57, 8.47]); bSM = np.array([41 / 10, -19 / 6, -7]); bM = np.array([33 / 5, 1, -3])
def run(extra):  # extra: list of (M, db)
    tS = math.log(MSS / MZ); a = ai - bSM / (2 * math.pi) * tS
    pts = sorted([(M, np.array(db)) for M, db in extra], key=lambda z: z[0])
    mu, b = MSS, bM.copy()
    for M, db in pts:
        # check crossing before M
        t = (a[1] - a[2]) * 2 * math.pi / (b[1] - b[2]) if b[1] != b[2] else 1e9
        if mu * math.exp(t) < M and t > 0: break
        a = a - b / (2 * math.pi) * math.log(M / mu); mu = M; b = b + db
    t = (a[1] - a[2]) * 2 * math.pi / (b[1] - b[2]); aG = a - b / (2 * math.pi) * t
    return float(mu * math.exp(t)), float(aG[0] - aG[1])
grid = np.logspace(math.log10(MSS), 16, 25)
tab = {}
for lab, db in [("octet", (0, 0, 3)), ("triplet", (0, 2, 0)), ("octet+triplet", (0, 2, 3))]:
    rows = []
    for M in grid:
        MG, mm = run([(M, db)])
        rows.append((float(M), MG, mm))
    tab[lab] = rows
    best = min(rows, key=lambda r: abs(r[2]))
    print(lab, "best M_A %.2e -> M_GUT %.2e mismatch %.2f" % best)
res["adjoint_thresholds"] = {k: dict(best=min(v, key=lambda r: abs(r[2])), rows=v) for k, v in tab.items()}
# octet at M8 and triplet at M3 separately (2D scan): find mismatch ~ 0 with M_GUT >= 1e16
best2 = None
for M8 in grid:
    for M3 in grid:
        MG, mm = run([(M8, (0, 0, 3)), (M3, (0, 2, 0))])
        if MG >= 1e16 and (best2 is None or abs(mm) < abs(best2[3])): best2 = (float(M8), float(M3), MG, mm)
res["octet_triplet_separate_best_with_MGUT_ge_1e16"] = best2
print("separate scales, M_GUT >= 1e16:", best2)
print(json.dumps({k: v for k, v in res.items() if k not in ("adjoint_thresholds",)}, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12966_round.json"), "w"), indent=1)
# fine 2D scan (appended): octet M8 and triplet M3 in [mu0, 1e16], 120 x 120; record min |mismatch| for M_GUT >= 1e16 and >= 5e15
fine = np.logspace(math.log10(MSS), 16, 120)
bestF = {}
for floor in (1e16, 5e15):
    b_ = None
    for M8 in fine:
        for M3 in fine:
            MG, mm = run([(M8, (0, 0, 3)), (M3, (0, 2, 0))])
            if MG >= floor and (b_ is None or abs(mm) < abs(b_[3])): b_ = (float(M8), float(M3), MG, mm)
    bestF[f"M_GUT>={floor:.0e}"] = b_
    print("fine", floor, b_)
res["octet_triplet_fine"] = bestF
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12966_round.json"), "w"), indent=1)
