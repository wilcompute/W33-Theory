r"""Pass 12818d -- exact all-orders answer: lowest order of a mass term for every hidden-quark pair of the explicit Z3 model.
All selection rules are linear: gauge charge (16 equations), Z3 twist count, Z3 fixed-point sums (space-group rule),
R-charge  sum 3R = 3 mod 9  (componentwise).  For each pair (a, b) solve the integer program
     minimise sum m_f   s.t.  sum m_f w_f = -(a+b),  C m - M k = d,  m_f >= 0 integer,  k integer
over the singlet fields f.  Infeasible => forbidden to ALL orders.  The order at which the 27x27 hidden-quark mass matrix
reaches full rank is the smallest N with a perfect matching among pairs of order <= N.
"""
import json, os, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse.csgraph import maximum_bipartite_matching
from scipy.sparse import csr_matrix
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
src = open(os.path.join(HERE, "explore_pass12818_hidden_orders.py")).read().split("NMAX =")[0]
exec(src)                                   # trip, atrip, sing (fields: weight, R, twisted, fixed point)

SC = 6                                      # weights are in (1/6)Z after Wilson lines -> scale to integers
def wint(w):
    x = np.round(np.asarray(w) * SC).astype(int)
    assert np.max(np.abs(x - np.asarray(w) * SC)) < 1e-6
    return x
def disc(f):
    """discrete charges: (twisted, fp1, fp2, fp3, 3R1, 3R2, 3R3)"""
    tw = int(f[2]); fp = [int(x) if tw else 0 for x in f[3]]
    return np.array([tw] + fp + [int(round(3 * r)) for r in f[1]])
MOD = np.array([3, 3, 3, 3, 9, 9, 9])
nf = len(sing)
Wm = np.array([wint(f[0]) for f in sing]).T            # 16 x nf
Dm = np.array([disc(f) for f in sing]).T               # 7 x nf
# variables: m (nf, >=0 int), k (7, free int)
A_eq = np.vstack([np.hstack([Wm, np.zeros((16, 7))]), np.hstack([Dm, -np.diag(MOD)])])
def solve(a, b, cap=400):
    rhs_w = -(wint(a[0]) + wint(b[0]))
    target = np.array([0, 0, 0, 0, 3, 3, 3]) - disc(a) - disc(b)
    rhs = np.concatenate([rhs_w, target])
    c = np.concatenate([np.ones(nf), np.zeros(7)])
    lb = np.concatenate([np.zeros(nf), -1e4 * np.ones(7)]); ub = np.concatenate([cap * np.ones(nf), 1e4 * np.ones(7)])
    r = milp(c, constraints=LinearConstraint(A_eq, rhs, rhs), integrality=np.ones(nf + 7), bounds=Bounds(lb, ub))
    if r.status != 0:
        return None
    return int(round(r.fun)), np.round(r.x[:nf]).astype(int)
# sanity: the pass-12817 rules accept the MILP solution
order = np.full((len(trip), len(atrip)), -1); example = None
for i, a in enumerate(trip):
    for j, b in enumerate(atrip):
        s = solve(a, b)
        if s is None: continue
        order[i, j] = s[0]
        if example is None or s[0] < example["order"]:
            fs = [a, b] + [sing[k] for k in range(nf) for _ in range(s[1][k])]
            assert allowed(fs), "MILP solution violates the selection rules"
            example = dict(order=s[0], singlet_multiplicities=[int(x) for x in s[1]])
res = dict(n_trip=len(trip), n_atrip=len(atrip), singlet_fields=nf,
           pairs_forbidden_all_orders=int((order < 0).sum()), pairs_allowed=int((order >= 0).sum()),
           order_histogram={int(k): int(v) for k, v in zip(*np.unique(order[order >= 0], return_counts=True))},
           lowest_order=int(order[order >= 0].min()) if (order >= 0).any() else None, example=example)
full = None
for N in sorted(set(order[order >= 0].tolist())):
    A = ((order >= 0) & (order <= N)).astype(int)
    mm = int(np.sum(maximum_bipartite_matching(csr_matrix(A), perm_type="column") >= 0))
    res.setdefault("matching_by_order", {})[int(N)] = mm
    if mm == len(trip) and full is None: full = int(N)
res["full_rank_order"] = full
A = (order >= 0).astype(int)
res["max_matching_all_orders"] = int(np.sum(maximum_bipartite_matching(csr_matrix(A), perm_type="column") >= 0)) if A.any() else 0
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12818_hidden_allorders.json"), "w"), indent=1)
