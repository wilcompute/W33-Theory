"""Pass 13072.
(1) Tunnelling hierarchy: S_n ~ exp(-L_n / xi) with L_n distinct closed-loop lengths on the hexagonal lattice (norms sqrt(a^2+ab+b^2)).
    Step ratio kappa = (L2 - L1)/(L1 - L0) for consecutive and near-consecutive triples; how many fall in the data band 0.966-0.980
    (Pass 13049/13054: 0.973 +- 0.007)?  Fair null: the same count for random sqrt-spaced sets.
(5) Conformal embeddings of E8 level 1: c(G_k) = k dim G / (k + h^v).  E6_1 x SU(3)_1 and G2_1 x F4_1 (Fibonacci: h = 2/5)."""
import json, math, itertools, numpy as np
norms = sorted({a * a + a * b + b * b for a in range(0, 12) for b in range(0, 12) if (a, b) != (0, 0)})[:40]
L = [math.sqrt(n) for n in norms]
trip = [(i, j, k) for i in range(len(L)) for j in range(i + 1, min(i + 4, len(L))) for k in range(j + 1, min(j + 4, len(L)))]
kap = [((L[k] - L[j]) / (L[j] - L[i]), (i, j, k)) for i, j, k in trip]
inband = [t for t in kap if 0.966 < t[0] < 0.980]
rng = np.random.default_rng(1); null = []
for _ in range(200):
    R = np.sort(np.sqrt(rng.uniform(1, norms[-1], len(norms)))); kk = [(R[k] - R[j]) / (R[j] - R[i]) for i, j, k in trip]
    null.append(np.mean([(0.966 < x < 0.980) for x in kk]))
O = dict(n_triples=len(trip), frac_in_band=len(inband) / len(trip), null_frac_mean=float(np.mean(null)), examples=[(round(k, 4), [norms[x] for x in t]) for k, t in inband[:6]])
def c(dim, k, hv): return k * dim / (k + hv)
O["embeddings"] = {"E6_1 + SU3_1": c(78, 1, 12) + c(8, 1, 3), "G2_1 + F4_1": c(14, 1, 4) + c(52, 1, 9), "E7_1 + SU2_1": c(133, 1, 18) + c(3, 1, 2),
                   "G2_1": c(14, 1, 4), "F4_1": c(52, 1, 9)}
print(json.dumps(O, indent=1)); json.dump(O, open("data/toe_pass13072.json", "w"), indent=1)
