r"""Pass 12844 -- 'radical reductions': Coxeter groups reduced modulo a prime dividing the norm of their Gram determinant.
At such a prime the form has a radical R; if every proper sub-diagram stays nondegenerate, V = span(facet roots) + R, so the
central inversion of a finite facet (and vertex-figure) group acts as -1 on V/R and is trivial in PGL(V/R): the hemi-relations
of Grunbaum-Coxeter (locally projective) polytopes hold automatically.
Checks: 11-cell [3,5,3] @ 11 (PSL(2,11), N=11); 57-cell [5,3,5] @ 19 (PSL(2,19), N=57); then the open cases of Klitzing's list:
[5,3,3,5] (norm 20 -> p=5), cyclic [5,3,5,3]*a (norm 55 -> p=11), [4,3,5,3]*a, [5,3,4,3]*a (Q(sqrt2,sqrt5) norms);
string C-group (intersection) test; plus E6 @ 3 -> O(5,3), the geometry of W(3,3)/Q(4,3); B3~ @ 3 -> 27-vertex FCC 3-torus.
"""
import json, os, itertools, math, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
def sqrt_mod(a, p):
    a %= p
    for x in range(p):
        if x * x % p == a: return x
    return None
def gram_mod(n, edges, p, s5, s2):
    # entries G_ij = -2cos(pi/m): m=3 -> -1, m=4 -> -sqrt2, m=5 -> -phi, m=2 -> 0 ; diag 2
    inv2 = pow(2, -1, p)
    val = {2: 0, 3: (-1) % p, 4: (-s2) % p if s2 is not None else None, 5: (-(1 + s5) * inv2) % p if s5 is not None else None}
    G = [[0] * n for _ in range(n)]
    for i in range(n): G[i][i] = 2 % p
    for (i, j, m) in edges: G[i][j] = G[j][i] = val[m]
    return G
def nullspace_mod(G, p):
    n = len(G); M = [row[:] for row in G]; piv = []; r = 0
    for c in range(n):
        pr = next((i for i in range(r, n) if M[i][c] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; inv = pow(M[r][c], -1, p); M[r] = [x * inv % p for x in M[r]]
        for i in range(n):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for f in free:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-M[i][f]) % p
        basis.append(v)
    return basis
def reflections(G, p):
    n = len(G); mats = []
    for i in range(n):
        A = np.eye(n, dtype=np.int64)
        for j in range(n): A[i, j] = (A[i, j] - G[i][j]) % p   # column j = image of a_j ; a_j -> a_j - G_ij a_i
        mats.append(A % p)
    return mats
def quotient_action(mats, R, p):
    n = mats[0].shape[0]
    if not R: return mats, n
    # choose complement coordinates: drop coordinates that are pivots of R (R vectors have a 1 at a free index)
    Rv = [np.array(r) for r in R]
    drop = [next(i for i in range(n) if r[i] == 1 and all(rr[i] == 0 for rr in Rv if rr is not r)) for r in Rv]
    keep = [i for i in range(n) if i not in drop]
    out = []
    for A in mats:
        B = np.zeros((len(keep), len(keep)), dtype=np.int64)
        for cj, j in enumerate(keep):
            col = A[:, j].copy()
            for r, d in zip(Rv, drop):   # subtract multiple of radical vector to kill coordinate d
                col = (col - col[d] * r) % p
            B[:, cj] = col[keep]
        out.append(B % p)
    return out, len(keep)
def canon(M, p):
    f = M.flatten(); nz = next(x for x in f if x)
    inv = pow(int(nz), -1, p)
    return tuple(int(x) for x in (f * inv) % p)
def close(gens, p, limit=3_000_000):
    d = gens[0].shape[0]; I = np.eye(d, dtype=np.int64)
    seen = {canon(I, p): I}; frontier = [I]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gens:
                k = (h @ g) % p; c = canon(k, p)
                if c not in seen:
                    seen[c] = k; nxt.append(k)
                    if len(seen) > limit: return None
        frontier = nxt
    return seen
def string_C(gens, p, Gall):
    n = len(gens); groups = {}
    for r in range(n + 1):
        for S in itertools.combinations(range(n), r):
            groups[S] = set(close([gens[i] for i in S], p)) if S else {canon(np.eye(gens[0].shape[0], dtype=np.int64), p)}
    ok = True
    for I in groups:
        for J in groups:
            K = tuple(sorted(set(I) & set(J)))
            if groups[I] & groups[J] != groups[K]: ok = False
    return ok, {str(S): len(g) for S, g in groups.items() if len(S) == n - 1}
def run(name, n, edges, p, s5n=None, s2n=None, vert_stab=None, check_C=True):
    s5 = sqrt_mod(5, p) if s5n is None else s5n; s2 = sqrt_mod(2, p) if s2n is None else s2n
    out = {}
    for s5c in (sorted({s5, (-s5) % p}) if s5 is not None else [None]):
        G = gram_mod(n, edges, p, s5c, s2)
        if any(v is None for row in G for v in row): continue
        R = nullspace_mod(G, p)
        mats, d = quotient_action(reflections(G, p), R, p)
        grp = close(mats, p)
        entry = dict(radical_dim=len(R), dim=d, order=None if grp is None else len(grp))
        if grp is not None:
            if vert_stab is not None:
                vs = close([mats[i] for i in vert_stab], p); entry["vertex_stabiliser"] = len(vs); entry["N_vertices"] = len(grp) // len(vs)
            if check_C and len(grp) <= 400000:
                ok, sub = string_C(mats, p, grp); entry["C_group"] = ok; entry["maximal_parabolics"] = sub
        out[f"sqrt5={s5c}"] = entry
        print(name, p, s5c, entry, flush=True)
    return out
L = lambda *e: list(e)
res = json.load(open(os.path.join(ROOT, "data", "explore_pass12844_radical_reductions.json"))) if os.environ.get("ONLY5") else res
if not os.environ.get("ONLY5"): res["11-cell [3,5,3]@11"] = run("11cell", 4, [(0, 1, 3), (1, 2, 5), (2, 3, 3)], 11, vert_stab=[1, 2, 3])
if not os.environ.get("ONLY5"): res["57-cell [5,3,5]@19"] = run("57cell", 4, [(0, 1, 5), (1, 2, 3), (2, 3, 5)], 19, vert_stab=[1, 2, 3])
res["[5,3,3,5]@5"] = run("5335", 5, [(0, 1, 5), (1, 2, 3), (2, 3, 3), (3, 4, 5)], 5, vert_stab=[1, 2, 3, 4])
if not os.environ.get("ONLY5"): res["[5,3,5,3]*a@11"] = run("5353a", 4, [(0, 1, 5), (1, 2, 3), (2, 3, 5), (3, 0, 3)], 11, vert_stab=[1, 2, 3])
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12844_radical_reductions.json"), "w"), indent=1, default=str)
print("done")
