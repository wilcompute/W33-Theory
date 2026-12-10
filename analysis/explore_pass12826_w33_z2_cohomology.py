r"""Pass 12826 -- does W(3,3) natively carry flat Z2 holonomies (a built-in spin-structure / (-1)^F sign field)?
Clique complex K of the W(3,3) collinearity graph (points of PG(3,3), adjacent iff symplectic-orthogonal).  lambda = 2 means
every triangle lies in a line (a 4-clique): K has 40 vertices, 240 edges, 160 triangles, 40 tetrahedra.
Compute Betti numbers over F2 (and F3 for comparison).  H^1(K;Z2) = flat Z2 connections modulo gauge.
"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
pts = []
for v in itertools.product(range(3), repeat=4):
    if any(v):
        f = next(x for x in v if x); inv = 1 if f == 1 else 2
        w = tuple((x * inv) % 3 for x in v)
        if w not in pts: pts.append(w)
assert len(pts) == 40
om = lambda x, y: (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % 3
adj = [[i != j and om(pts[i], pts[j]) == 0 for j in range(40)] for i in range(40)]
E = [(i, j) for i in range(40) for j in range(i + 1, 40) if adj[i][j]]
T = [(i, j, k) for (i, j) in E for k in range(j + 1, 40) if adj[i][k] and adj[j][k]]
Q = [(i, j, k, l) for (i, j, k) in T for l in range(k + 1, 40) if adj[i][l] and adj[j][l] and adj[k][l]]
def bd(faces, cells):
    idx = {f: a for a, f in enumerate(faces)}
    M = np.zeros((len(faces), len(cells)), dtype=np.int64)
    for c, cell in enumerate(cells):
        for r in range(len(cell)):
            M[idx[cell[:r] + cell[r + 1:]], c] = (-1) ** r
    return M
def rank_mod(M, p):
    M = M.copy() % p; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]; M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        for i in np.nonzero(M[:, c])[0]:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows: break
    return r
V = [(i,) for i in range(40)]
d1, d2, d3 = bd(V, E), bd(E, T), bd(T, Q)
res = dict(f_vector=[40, len(E), len(T), len(Q)], euler=40 - len(E) + len(T) - len(Q))
for p in (2, 3, 5, 7):
    r1, r2, r3 = rank_mod(d1, p), rank_mod(d2, p), rank_mod(d3, p)
    b = [40 - r1, len(E) - r1 - r2, len(T) - r2 - r3, len(Q) - r3]
    res[f"betti_F{p}"] = b
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12826_w33_z2_cohomology.json"), "w"), indent=1)
