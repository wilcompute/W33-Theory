"""Pass 13171 C: can the tetrahedral spinor of the parallel track (Life L1949: five Clifford matrices = six edges of the tetrahedron minus their mean) carry colour?
S4 turns the four corners; its edge representation minus the mean is 2+3 dimensional; lifted to 4x4 matrices T_g with T G_k T^-1 = sum O_ik G_i.
A charge group commutes with the symmetry of space.  SU(3) on 4 states needs one kind of state three times: commutant of dimension >= 10.  SU(2): >= 4 (or 2x2 blocks).
For every subgroup of S4: size of the commutant.   Also: SU(3)^3 of the six edges: do the turns mix the three colour groups?"""
import json
from collections import Counter
from itertools import combinations, permutations, product
import numpy as np
from toe_pass13171_square import paulis
E = list(combinations(range(4), 2)); G5 = paulis(4); G5.append(G5[0] @ G5[1] @ G5[2] @ G5[3]); S4 = list(permutations(range(4))); mul = lambda a, b: tuple(a[b[i]] for i in range(4))
ON = np.linalg.svd(np.eye(6) - 1 / 6)[0][:, :5]


def O(g):
    P = np.zeros((6, 6))
    for k, (i, j) in enumerate(E): P[E.index(tuple(sorted((g[i], g[j])))), k] = 1
    return ON.T @ P @ ON


def lift(g):
    o = O(g); A = np.vstack([np.kron(np.eye(4), sum(o[i, k] * G5[i] for i in range(5))) - np.kron(G5[k].T, np.eye(4)) for k in range(5)]); u, s, v = np.linalg.svd(A)
    assert s[-1] < 1e-9 < s[-2]; T = v[-1].conj().reshape(4, 4).T; return T / abs(np.linalg.det(T)) ** .25


T = {g: lift(g) for g in S4}
def commutant(H):
    A = np.vstack([np.kron(np.eye(4), T[g]) - np.kron(T[g].T, np.eye(4)) for g in H]); return int((np.linalg.svd(A)[1] < 1e-9).sum())


def subgroups():
    S = set()
    for k in (1, 2, 3):
        for gen in combinations(S4, k):
            if k == 3 and len(S) >= 30: break
            H = {tuple(range(4))} | set(gen); 
            while True:
                N = {mul(a, b) for a in H for b in H}
                if N == H: break
                H = N
            S.add(frozenset(H))
    return S


if __name__ == "__main__":
    S = subgroups(); assert len(S) == 30; rows = Counter((len(H), commutant(H)) for H in S); print("subgroups (order, commutant): number", sorted(rows.items()))
    opp = [frozenset((frozenset(e), frozenset(set(range(4)) - set(e)))) for e in E[:3]]; act = Counter(tuple(opp.index(frozenset(frozenset(g[i] for i in p) for p in o)) for o in opp) for g in S4); print("action on the three colour-like groups:", dict(act))
    json.dump(dict(subgroups=[[a, b, c] for (a, b), c in sorted(rows.items())], permutations_of_three=len(act), colour_needs=10), open("../data/toe_pass13171_spinor.json", "w"), indent=1)
