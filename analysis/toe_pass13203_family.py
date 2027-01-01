"""Pass 13203 O: how special is the best family?  tangent directions of F = 3 fixed + 4 optional terms plus all coordinate changes that respect the clock, inside the 24 quartics; and the number of independent rank conditions."""
import json
import numpy as np
import toe_pass13203_quartic as S
SUP = [(0, 1, 0, 3, 0), (0, 2, 0, 0, 2), (1, 0, 1, 0, 2), (0, 0, 0, 0, 4), (0, 0, 0, 3, 1), (0, 0, 1, 1, 2), (0, 1, 0, 0, 3)]
def count(seed=0):
    M, I, _ = S.setup(2); n = len(M); r = np.random.default_rng(seed); ix = {m: i for i, m in enumerate(M)}; G = np.zeros(n)
    for m in SUP: G[ix[m]] = r.normal()
    R, T = [], []
    for j, k in zip(I, (3, 2)):
        U, s, V = np.linalg.svd(G[j]); assert (s > 1e-9).sum() == k
        for a in range(k, 5):
            for b in range(k, 5): w = np.zeros(n); np.add.at(w, j, np.outer(U[:, a], V[b])); R.append(w)
    for a in range(5):
        for b in range(5):
            if S.WT[a] != S.WT[b]: continue
            w = np.zeros(n)
            for m in M:
                if m[a]: q = list(m); q[a] -= 1; q[b] += 1; w[ix[tuple(q)]] += m[a] * G[ix[m]]
            T.append(w)
    B = np.eye(n)[[ix[m] for m in SUP]]; rk = lambda A: int(np.linalg.matrix_rank(np.array(A))); return dict(monomials=n, rank_conditions=rk(R), coordinate_changes=rk(T), family_directions=rk(np.vstack([T, B])))
if __name__ == "__main__":
    o = count(); print(o); json.dump(o, open("../data/toe_pass13203_family.json", "w"), indent=1)
