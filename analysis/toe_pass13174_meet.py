"""Pass 13174 B: who can pair with whom?  Arrows of the 81 (13173).  Within a 27: kinds by planes. quark Q (planes 1,2), antiquark q (1,3), and the third kind H (2,3): Higgs doublets, leptons L, e, and neutral N, n.
 A height sits in arrow N of every copy.  Conserved: sum of arrows = 0.  One common choice of phases for the three copies.
 (1) Dirac:   a_k + b_l + h_p = 0.   (2) neutral with itself: s_k + s_l = h_p + h_q (two conjugate heights).  (3) quarks at next order: a_k + b_l + h_p + h_q - h_r = 0."""
import json
from collections import Counter
from itertools import product
import numpy as np
import toe_pass13173_matter as m
from toe_pass13171_seven import key
w3 = np.exp(2j * np.pi / 3); C = (4, 5, 6); U = m.Pr[0] + w3 ** 1 * 0; q = m.turns[1][0]; U = m.Pr[0] + np.exp(1j * np.pi * q[0] / 3) * m.Pr[1] + np.exp(1j * np.pi * q[1] / 3) * m.Pr[2]
W0 = m.M[4]; nxt = {4: m.turns[1][1][0]}; nxt[nxt[4]] = m.turns[1][1][C.index(nxt[4])]; order = [4, nxt[4], nxt[nxt[4]]]; A = {k: (np.linalg.matrix_power(U, i) @ W0.T).T for i, k in enumerate(order)}; assert all({key(v) for v in A[k]} == m.L[k] for k in C)
kind = [m.pat(v) for v in W0]; Q, Qc, H = [[i for i in range(27) if kind[i] == p] for p in ((1, 1, 0), (1, 0, 1), (0, 1, 1))]; Z = lambda v: np.abs(v).max() < 1e-6; f = dict(zip(order, range(3)))
N = H[0]                                                  # the arrow in which the height sits (all nine are equivalent under the common law)
res = {}
dirac = Counter(); 
for k, l, p in product(range(3), repeat=3):
    ks = order[k], order[l], order[p]; dirac[(k == l == p)] += sum(Z(A[ks[0]][i] + A[ks[1]][j] + A[ks[2]][h]) for i in Q for j in Qc for h in H)
res["dirac_same_copy"], res["dirac_other"] = dirac[True], dirac[False]
maj = {}
for k in range(3):
    for l in range(3): maj[f"{k}{l}"] = [f"{p}{q}" for p in range(3) for q in range(p, 3) if Z(A[order[k]][N] + A[order[l]][N] - A[order[p]][N] - A[order[q]][N])]
res["neutral_pairs"] = maj
hi = [N] + [h for h in H if abs(np.vdot(W0[h], W0[N]).real - 1 / 3) < .01][:0]; nex = Counter()
for i, j in product(Q, Qc):
    if not any(Z(W0[i] + W0[j] + W0[h]) for h in H): continue
    for h0 in H:
        for k, l in product(range(3), repeat=2):
            for p, a, b in product(range(3), repeat=3):
                if Z(A[order[k]][i] + A[order[l]][j] + A[order[p]][h0] + A[order[a]][N] - A[order[b]][N]): nex[(k == l, a == b)] += 1
res["next_order"] = {str(k): v for k, v in nex.items()}
g = lambda i, j: Z(W0[i] + W0[j] + W0[N]); heavy = {x for i in range(27) for j in range(27) if g(i, j) for x in (i, j)}; res["heavy_from_height"] = len(heavy); res["heavy_kinds"] = {str(a): b for a, b in Counter(kind[i] for i in heavy).items()}; res["left_light"] = 27 - len(heavy)
if __name__ == "__main__": print(res); json.dump(json.loads(json.dumps(res, default=int)), open("../data/toe_pass13174_meet.json", "w"), indent=1)
