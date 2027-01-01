"""Pass 13195 G: is the one vanishing number protected?  charges of every monomial in the maps (and the Fermat quintic) under the full torus of phases of coordinates and summands.
 a term is forced to be allowed iff its charge vector lies in the lattice spanned by the terms that are present."""
import json
import numpy as np, sympy as sp
import toe_pass13194_four as F
import toe_pass13195_final as T
def rows(b):
    nb, no, nc = b.nb, b.no, b.nc; N = 5 + nb + no + nc + 2; e = lambda m, plus, minus: np.array([*(m), *([0] * (N - 5))]) + np.eye(N, dtype=int)[plus] - np.eye(N, dtype=int)[minus]; R = []
    for i in range(nc):
        for j in range(nb + no): R += [e(m, 5 + nb + no + i, 5 + j) for m in b.f[i][j]]
    for j in range(nb + no): R += [e(m, 5 + j, N - 2) for m in b.g[j]]
    R += [np.r_[np.eye(5, dtype=int)[k] * 5, np.zeros(N - 6, int), -1] for k in range(5)]; return np.array(R), e
def snf(R): return [abs(int(x)) for x in sp.matrices.normalforms.smith_normal_form(sp.Matrix(R), domain=sp.ZZ).diagonal() if x != 0] if False else None
def lattice(R):                                                            # integer row echelon
    R = [list(map(int, r)) for r in {tuple(x) for x in R.tolist()}]; out = []; n = len(R[0])
    for j in range(n):
        while True:
            z = [r for r in R if r[j]]
            if len(z) <= 1: break
            p = min(z, key=lambda r: abs(r[j])); R = [r if r is p or not r[j] else [a - (r[j] // p[j]) * c for a, c in zip(r, p)] for r in R]; R = [r for r in R if any(r)]
        z = [r for r in R if r[j]]
        if z: out.append((j, z[0])); R = [r for r in R if r is not z[0]]
    return out
def inside(L, v):
    v = list(map(int, v))
    for j, r in L:
        if v[j] % abs(r[j]): return False
        q = v[j] // r[j]; v = [a - q * c for a, c in zip(v, r)]
    return not any(v)
if __name__ == "__main__":
    F.P = 32003; b = T.make("T", 1); R, e = rows(b); L = lattice(R); miss = []
    for c, (t, j, m) in enumerate(b.un):
        if t == "F" and m not in b.f[j[0]][b.nb + j[1]]: miss.append((j, m))
    o = dict(rank=len(L), torus=R.shape[1], index=int(np.prod([abs(r[j]) for j, r in L])), missing=[(j, m, inside(L, e(m, 5 + b.n + j[0], 5 + b.nb + j[1]))) for j, m in miss]); print(o); json.dump(o, open("../data/toe_pass13195_sym.json", "w"), indent=1, default=int)
