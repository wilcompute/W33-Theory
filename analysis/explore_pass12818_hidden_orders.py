r"""Pass 12818c -- lowest order at which each hidden-quark pair of the explicit Z3 model gets a mass, with charge, R-charge
and space-group rules, and the order at which the 27x27 hidden mass matrix first reaches full rank.
Uses the singlet-weight decomposition: for a pair (a, b) find all n in Z_{>=0}^6 with sum n_i s_i = -(a+b), sum n_i = N,
then search field assignments (R-charge, fixed point) within each weight class.
"""
import json, os, sys, itertools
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
third = np.array([1 / 3] * 3)
fields = []   # (weight, R, twisted, fixed point)  -- as in pass 12817
for w in u:
    for i in range(3):
        R = np.zeros(3); R[i] = 1; fields.append((w, R, 0, (0, 0, 0)))
for n, (s0, s1) in tw.items():
    for w in s0: fields.append((w, third.copy(), 1, n))
    for w in s1:
        for i in range(3):
            R = third.copy(); R[i] += (-1 if i < 2 else 1); fields.append((w, R, 1, n))
hid3 = [c for c in comps if len(c) == 6 and np.linalg.norm(c[:, :8]) < 1e-6][0]
fr = m.su3_frame(hid3)
lab = lambda w: m.label(w, fr)
is_singlet = lambda w: all(np.all(np.abs(c @ w) < 1e-6) for c in comps)
key = lambda f: (tuple(np.round(f[0], 6)), tuple(np.round(f[1], 6)), f[2], f[3])
trip = [f for f in fields if lab(f[0]) == "3"]; atrip = [f for f in fields if lab(f[0]) == "3b"]
sing = list({key(f): f for f in fields if is_singlet(f[0])}.values())
W = sorted({tuple(np.round(f[0], 6)) for f in sing})
groups = [[f for f in sing if tuple(np.round(f[0], 6)) == w] for w in W]
Smat = np.array(W, float)

def allowed(fs):
    if np.max(np.abs(sum(f[0] for f in fs))) > 1e-6: return False
    if sum(f[2] for f in fs) % 3: return False
    for i in range(3):
        if sum(f[3][i] for f in fs if f[2]) % 3: return False
    Rs = sum(f[1] for f in fs)
    return bool(np.all(np.abs((Rs - 1) / 3 - np.round((Rs - 1) / 3)) < 1e-6))

def count_vectors(t, N):
    """all n >= 0 integer, sum n = N, Smat^T n = t"""
    out = []
    for n in itertools.product(range(N + 1), repeat=len(W)):
        if sum(n) == N and np.max(np.abs(Smat.T @ np.array(n) - t)) < 1e-4:   # W rounded to 1e-6; errors add with N
            out.append(n)
    return out

def pair_allowed_at(a, b, N):
    t = -(a[0] + b[0])
    for n in count_vectors(t, N):
        choices = [list(itertools.combinations_with_replacement(groups[i], n[i])) for i in range(len(W))]
        for pick in itertools.product(*choices):
            fs = [a, b] + [f for grp in pick for f in grp]
            if allowed(fs):
                return True
    return False

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
order = np.full((len(trip), len(atrip)), -1)
res = dict(n_trip=len(trip), n_atrip=len(atrip), singlet_weights=len(W), singlet_fields=len(sing), by_N={})
for N in range(0, NMAX + 1):
    newly = 0
    for i, a in enumerate(trip):
        for j, b in enumerate(atrip):
            if order[i, j] >= 0: continue
            if pair_allowed_at(a, b, N):
                order[i, j] = N; newly += 1
    A = (order >= 0).astype(int)
    mt = maximum_bipartite_matching(csr_matrix(A), perm_type="column") if A.any() else np.full(len(trip), -1)
    rank = int(np.sum(mt >= 0))
    res["by_N"][N] = dict(new_pairs=newly, total_pairs=int(A.sum()), max_matching=rank)
    print("N =", N, res["by_N"][N], flush=True)
    if rank == len(trip): break
res["full_rank_order"] = next((N for N, v in res["by_N"].items() if v["max_matching"] == len(trip)), None)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12818_hidden_orders.json"), "w"), indent=1)
