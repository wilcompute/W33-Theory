r"""Pass 12780 (next 3): the other track's positive spin-2 stiffness over finite fields.  For lattice momenta q_i = w^k_i - w^-k_i
(w a primitive L-th root of unity in F), P = (q.q) I - q q^T, K h = P h P - P tr(P h)/2 on symmetric 3x3 h (6-dim), gauge directions
q v^T + v q^T + sigma I (4-dim).  Over the reals K has rank 2 (the two TT graviton polarisations) on every nonzero q.  Count, for each field
and L, the momenta where K loses rank (isotropic q.q = 0) and confirm F7 (L = 3, 6) and F13 keep rank 2 everywhere while F9 / F27 / F81 do not.
usage: py -3 analysis/explore_pass12780_spin2_field.py"""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = {"__file__": os.path.join(HERE, "explore_pass12780_isotropic.py"), "__name__": "i"}
exec(open(os.path.join(HERE, "explore_pass12780_isotropic.py"), encoding="utf-8").read().split("fields = {")[0], G)
GF, primitive_root_of_order = G["GF"], G["primitive_root_of_order"]
SYM = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]


def rank_mod(M, F):
    """rank over F of a matrix of field elements (list of lists of tuples) via Gaussian elimination."""
    M = [row[:] for row in M]; r = 0; cols = len(M[0]) if M else 0
    inv = {}
    for x in F.elems():
        for y in F.elems():
            if F.mul(x, y) == F.one(): inv[x] = y
    for c_ in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c_] != F.zero()), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; iv = inv[M[r][c_]]; M[r] = [F.mul(iv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c_] != F.zero():
                f = M[i][c_]; M[i] = [F.sub(x, F.mul(f, y)) for x, y in zip(M[i], M[r])]
        r += 1
    return r


def K_matrix(q, F):
    Z, O = F.zero(), F.one()
    r = F.add(F.add(F.mul(q[0], q[0]), F.mul(q[1], q[1])), F.mul(q[2], q[2]))
    P = [[F.sub(r if i == j else Z, F.mul(q[i], q[j])) for j in range(3)] for i in range(3)]
    half = None
    for x in F.elems():
        if F.mul(x, F.add(O, O)) == O: half = x
    cols = []
    for (a, b) in SYM:
        h = [[Z] * 3 for _ in range(3)]; h[a][b] = O; h[b][a] = O
        Ph = [[F.add(F.add(F.mul(P[i][0], h[0][j]), F.mul(P[i][1], h[1][j])), F.mul(P[i][2], h[2][j])) for j in range(3)] for i in range(3)]
        PhP = [[F.add(F.add(F.mul(Ph[i][0], P[0][j]), F.mul(Ph[i][1], P[1][j])), F.mul(Ph[i][2], P[2][j])) for j in range(3)] for i in range(3)]
        tr = F.add(F.add(Ph[0][0], Ph[1][1]), Ph[2][2])
        Kh = [[F.sub(PhP[i][j], F.mul(half, F.mul(P[i][j], tr))) for j in range(3)] for i in range(3)]
        cols.append([Kh[i][j] for (i, j) in SYM])
    return [list(x) for x in zip(*cols)]


fields = {"F7": (7, 1, [0, 1]), "F13": (13, 1, [0, 1]), "F9": (3, 2, [1, 0, 1]), "F27": (3, 3, [1, 2, 0, 1])}
out = []
for name, (p, m, poly) in fields.items():
    F = GF(p, m, poly); n = p ** m
    for L in [d for d in range(3, 14) if (n - 1) % d == 0]:
        w = primitive_root_of_order(F, L); winv = F.pow(w, L - 1)
        qk = [F.sub(F.pow(w, k), F.pow(winv, k)) for k in range(L)]
        ranks = {}
        for ks in itertools.product(range(L), repeat=3):
            q = [qk[k] for k in ks]
            if all(x == F.zero() for x in q): continue
            rk = rank_mod(K_matrix(q, F), F); ranks[rk] = ranks.get(rk, 0) + 1
        out.append(dict(field=name, L=L, rank_histogram={str(k): v for k, v in sorted(ranks.items())}))
        print(f"{name} L={L}: stiffness rank histogram over nonzero momenta {dict(sorted(ranks.items()))}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12780_spin2_field.json"), "w"), indent=1)
