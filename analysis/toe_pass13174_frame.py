"""Pass 13174 D: why should all seven be filled?  Sum of the squares of all exchange arrows of n places: is it the same in every direction?   And moving particles: 27 arrows of each copy hop on a 3-d grid,
 links = products of common mirrors at random.  Do copies stay separate, do they have the same spectrum?  Control: links from the mirrors of ONE E6."""
import json
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
import toe_pass13173_matter as m
from toe_pass13171_seven import key, vectors
V = vectors(); E = sorted(V); fr = []
for n in range(3, 8): X = np.array([V[e] for e in E if max(e) < n]); fr.append(dict(places=n, strength_by_direction=np.round(np.linalg.eigvalsh(X.T @ X.conj()), 4).tolist())); print(fr[-1])
r = np.random.default_rng(0); L = 5; n = L ** 3
def refl(i): return lambda v: v - m.A[i] * np.vdot(m.A[i], v)
def perm(k, mir):
    ix = {key(v): i for i, v in enumerate(m.M[k])}; P = []
    for i in mir:
        im = [refl(i)(v) for v in m.M[k]]; P.append([ix.get(key(v), -1) for v in im])
    return np.array(P)
fo = sorted(m.four); own = sorted(m.ex[4]); stay = {str(k): dict(common=float((perm(k, fo) >= 0).mean()), first_copy=float((perm(k, own) >= 0).mean())) for k in m.M}; print("share of matter kept in its copy", stay)
words = [r.integers(0, 9, 6) for _ in range(3 * n)]; low = {}
for k in m.M:
    P = perm(k, fo); H = sp.lil_matrix((27 * n, 27 * n)); 
    for x in range(n):
        c = [x % L, x // L % L, x // L ** 2]
        for d in range(3):
            c2 = list(c); c2[d] = (c2[d] + 1) % L; y = c2[0] + L * c2[1] + L * L * c2[2]; p = np.arange(27)
            for w in words[3 * x + d]: p = P[w][p]
            for a in range(27): H[27 * x + a, 27 * y + p[a]] -= 1; H[27 * y + p[a], 27 * x + a] -= 1
    low[str(k)] = np.sort(eigsh(H.tocsr(), k=8, which="SA", return_eigenvectors=False)).tolist()
print({k: np.round(v, 4).tolist() for k, v in low.items()}); json.dump(dict(frames=fr, stay=stay, spectrum=low), open("../data/toe_pass13174_frame.json", "w"), indent=1)
