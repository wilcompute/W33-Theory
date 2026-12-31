"""Pass 13171 G: the parallel track (Life v0.149, L1957-L1959) showed: with COMPLEX phases the table of mirrors exists up to seven places (bound n<=7), not five.
Which mirrors do they build?  n=7: star of place 0 = orthonormal frame e_1..e_6; the exchange (i,j) is 1/2 x four cube roots of 1 on the other four axes. Phases found by search.
Then all mirrors generated (vectors up to a phase, exact whole numbers a+b w).  Finite set = finite group.  Is it a FORCE (continuous group)?  Roots of a continuous group need product 2<a,b>/<a,a> real whole numbers."""
import json
from collections import Counter
from itertools import combinations, product
import numpy as np
W = np.exp(2j * np.pi / 3); ax = {p: [k for k in range(1, 7) if k not in p] for p in combinations(range(1, 7), 2)}; PR = list(ax)


def fits(p, u, q, v):
    c = [k for k in ax[p] if k in ax[q]]; d = Counter((u[ax[p].index(k)] - v[ax[q].index(k)]) % 3 for k in c)
    return sorted(d.values()) == [1, 1, 1] if set(p) & set(q) else len(d) == 1


def find(k=0, sol=()):
    if k == 15: return sol
    for t in product(range(3), repeat=3):
        u = (0,) + t
        if all(fits(PR[k], u, PR[j], sol[j]) for j in range(k)):
            x = find(k + 1, sol + (u,))
            if x: return x
    return None


def vectors():
    s = find(); V = {(0, j): np.eye(6, dtype=complex)[j - 1] * np.sqrt(2) for j in range(1, 7)}
    for p, u in zip(PR, s):
        x = np.zeros(6, complex)
        for k, e in zip(ax[p], u): x[k - 1] = W ** e / np.sqrt(2)
        V[p] = x
    return V


def key(v): i = np.argmax(abs(v) > 1e-6); w = v * abs(v[i]) / v[i]; return tuple(np.round(np.concatenate([w.real, w.imag]), 4) + 0.)
def mirrors(vs, cap=3000):
    S = {key(v): v for v in vs}; todo = list(S.values())
    while todo and len(S) < cap:
        new = []
        for v in todo:
            for m in vs:
                q = v - m * np.vdot(m, v)
                if key(q) not in S: S[key(q)] = q; new.append(q)
        todo = new
    return list(S.values())


if __name__ == "__main__":
    V = vectors(); E = sorted(V); G = np.array([[np.vdot(V[a], V[b]) for b in E] for a in E]); print("G^2=7G", abs(G @ G - 7 * G).max(), "diag", G[0, 0].real, Counter(np.round(abs(G), 3).ravel())); out = []
    for n in range(3, 8):
        vs = [V[e] for e in E if max(e) < n]; M = mirrors(vs); g = np.array(M).conj() @ np.array(M).T; r = np.linalg.matrix_rank(np.array(vs)); H = g[:len(vs), :len(vs)]
        real = all(abs((np.vdot(vs[a], vs[b]) * np.vdot(vs[b], vs[c]) * np.vdot(vs[c], vs[a])).imag) < 1e-9 for a, b, c in combinations(range(len(M)), 3) if False) if False else None
        t = np.array(M).conj() @ np.array(M).T; tri = np.abs(np.einsum("ab,bc,ca->abc", t[:60, :60], t[:60, :60], t[:60, :60]).imag).max()
        out.append(dict(places=n, exchanges=len(vs), dimension=int(r), mirrors=len(M), angles={str(k): v for k, v in Counter(np.round(abs(t[0]), 3)).items()}, largest_imaginary_triangle=float(tri), force_possible=bool(tri < 1e-9))); print(out[-1])
    json.dump(dict(rows=out, projector=float(abs(G @ G - 7 * G).max())), open("../data/toe_pass13171_seven.json", "w"), indent=1)
