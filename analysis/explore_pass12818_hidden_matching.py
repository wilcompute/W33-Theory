r"""Pass 12818b -- can the hidden SU(3) quarks of the explicit Z3 model ALL become massive at some order?
Pass 12817: 486/729 triplet-antitriplet pairs have charge outside the singlet span (forbidden to all orders); the other
243 were only excluded up to six-point couplings.  A complete mass matrix needs a perfect matching in the bipartite graph
of pairs that are not forbidden.  Two necessary conditions for a pair (a, b) to get a mass at ANY order:
  span:  -(a+b) in span_R{s_i}            (pass 12817)
  cone:  -(a+b) = sum lambda_i s_i, lambda_i >= 0   (holomorphy: superpotential couplings use singlets, not conjugates)
The maximum matching bounds the rank of the hidden-quark mass matrix at all orders.
"""
import json, os, sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse.csgraph import maximum_bipartite_matching
from scipy.sparse import csr_matrix
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12813_z3orbifold as m
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12813_three_gen.json")))
V = np.array(d["V"]); a1 = np.array(d["a1"]); a3 = np.array(d["a3"]); z = np.zeros(16)
g, u, tw = m.spectrum(V, (a1, a3, z))
comps = m.components(g)
fields = []
for w in u:
    for i in range(3):
        fields.append((w, 0, (0, 0, 0), i))          # one field per complex plane
for n, (s0, s1) in tw.items():
    for w in s0: fields.append((w, 1, n, -1))
    for w in s1:
        for i in range(3): fields.append((w, 1, n, i))     # oscillator in plane i
hid3 = [c for c in comps if len(c) == 6 and np.linalg.norm(c[:, :8]) < 1e-6][0]
fr = m.su3_frame(hid3)
lab = lambda w: m.label(w, fr)
is_singlet = lambda w: all(np.all(np.abs(c @ w) < 1e-6) for c in comps)
# distinct weights (multiplicity irrelevant for the charge question; keep fixed-point labels for counting)
trip = [f for f in fields if lab(f[0]) == "3"]; atrip = [f for f in fields if lab(f[0]) == "3b"]
uniq = lambda fs: list({(tuple(np.round(f[0], 6)), f[1], f[2], f[3]): f for f in fs}.values())
trip, atrip = uniq(trip), uniq(atrip)
sing = list({tuple(np.round(f[0], 6)): f[0] for f in fields if is_singlet(f[0])}.values())
S = np.array(sing)
rS = np.linalg.matrix_rank(S)
def in_span(t): return np.linalg.matrix_rank(np.vstack([S, t])) == rS
def in_cone(t):
    r = linprog(np.zeros(len(S)), A_eq=S.T, b_eq=t, bounds=[(0, None)] * len(S), method="highs")
    return r.status == 0
A_span = np.zeros((len(trip), len(atrip)), int); A_cone = np.zeros_like(A_span)
for i, a in enumerate(trip):
    for j, b in enumerate(atrip):
        t = -(a[0] + b[0])
        if in_span(t):
            A_span[i, j] = 1
            A_cone[i, j] = int(in_cone(t))
def mm(A):
    mt = maximum_bipartite_matching(csr_matrix(A), perm_type="column")
    return int(np.sum(mt >= 0))
res = dict(n_trip=len(trip), n_atrip=len(atrip), n_singlet_weights=len(sing), singlet_rank=int(rS),
           pairs=int(A_span.size), pairs_in_span=int(A_span.sum()), pairs_in_cone=int(A_cone.sum()),
           max_matching_span=mm(A_span), max_matching_cone=mm(A_cone))
res["massless_triplets_all_orders_at_least"] = len(trip) - res["max_matching_cone"]
print(json.dumps(res))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12818_hidden_matching.json"), "w"), indent=1)
