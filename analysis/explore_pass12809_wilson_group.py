r"""Pass 12809: the Z3 Wilson lines with SU(3)^3 centraliser as a GF(3) vector space, and W(3,3) as its symplectic geometry.
Order-3 torus elements t = exp(2 pi i lambda/3), lambda = sum n_i omega_i with n in (Z_3)^6.  The 80 with centraliser A2^3 (Pass 12808).
Tests: (a) do these 80 together with 0 form a subgroup V of (Z_3)^6 (|V| = 81 = 3^4)?  (b) is W(3,3) collinearity (disjoint centraliser root
sets) the vanishing of a natural bilinear form on V, built from the E6 weight pairing 3<lambda, mu> = 3 n^T G^{-1} m mod 3, or of an alternating
form?  (c) are the W33 lines 2-dim subspaces of V (Z3 x Z3 groups of commuting Wilson lines)?
usage: py -3 analysis/explore_pass12809_wilson_group.py"""
import itertools, json, os, importlib.util, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("tri", os.path.join(HERE, "explore_pass12805_e6_trinification.py")); tri = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(tri)
roots, rootsets, Gdis, G = tri.roots, tri.rootsets, tri.Gdis, tri.G
tri_sets = {frozenset(r): t for t, r in enumerate(rootsets)}
vecs = {}
for n in itertools.product(range(3), repeat=6):
    C = frozenset(i for i, a in enumerate(roots) if int(a @ np.array(n)) % 3 == 0)
    if C in tri_sets: vecs[n] = tri_sets[C]
S = set(vecs) | {(0,) * 6}
closed = all(tuple((a + b) % 3 for a, b in zip(u, v)) in S for u in S for v in S)
# rank of the span
M = np.array(list(vecs)); rank = None
def rank_mod3(A):
    A = A.copy() % 3; r = 0; rows, cols = A.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i, c] % 3), None)
        if piv is None: continue
        A[[r, piv]] = A[[piv, r]]; A[r] = (A[r] * (1 if A[r, c] == 1 else 2)) % 3
        for i in range(rows):
            if i != r and A[i, c]: A[i] = (A[i] - A[i, c] * A[r]) % 3
        r += 1
    return r
rank = rank_mod3(M)
# (b) bilinear forms: symmetric s(u,v) = 3 u^T G^{-1} v mod 3
Ginv3 = np.round(3 * np.linalg.inv(G)).astype(int)
def s_form(u, v): return int(np.array(u) @ Ginv3 @ np.array(v)) % 3
pts = list(vecs.items())      # (vector, trinification)
rep = {}
for v, t in pts: rep.setdefault(t, v)
T = sorted(rep)
agree_sym = all((s_form(rep[a], rep[b]) == 0) == Gdis.has_edge(a, b) for a, b in itertools.combinations(T, 2))
# alternating form: find a basis of V (4 vectors) and solve for an alternating 4x4 matrix W over GF(3) with collinear <=> w(u,v)=0
basis = []
for v in vecs:
    if rank_mod3(np.array(basis + [v])) > len(basis): basis.append(v)
    if len(basis) == 4: break
Bm = np.array(basis)
def coords4(v):
    for c in itertools.product(range(3), repeat=4):
        if tuple((np.array(c) @ Bm) % 3) == tuple(v): return np.array(c)
print('closed:', closed, ' rank of span:', rank, ' weight-pairing agrees:', agree_sym)
cr = {t: coords4(rep[t]) for t in T}
found = None
for w in ([] if rank != 4 or any(v is None for v in cr.values()) else  itertools.product(range(3), repeat=6)):                 # upper-triangular entries of an alternating 4x4
    W = np.zeros((4, 4), int); idx = 0
    for i in range(4):
        for j in range(i + 1, 4): W[i, j] = w[idx]; W[j, i] = (-w[idx]) % 3; idx += 1
    if round(np.linalg.det(W)) % 3 == 0: continue
    if all(((cr[a] @ W @ cr[b]) % 3 == 0) == Gdis.has_edge(a, b) for a, b in itertools.combinations(T, 2)): found = W.tolist(); break
# (c) lines as 2-dim subspaces
cl = [c for c in tri.nx.find_cliques(Gdis) if len(c) == 4]
lines_are_subspaces = all(rank_mod3(np.array([rep[t] for t in c])) == 2 for c in cl)
out = dict(n_vectors=len(vecs), closed_subgroup_with_0=closed, rank_of_span=rank, collinear_iff_weight_pairing_zero=agree_sym, alternating_form_reproducing_W33=found,
           lines_are_2dim_subspaces=lines_are_subspaces)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12809_wilson_group.json"), "w"), indent=1)
print(out)
