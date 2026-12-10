r"""Pass 12834 -- structure of the W(3,3) vacuum stabiliser: Delta(27) and Sigma(216x3)?
P = stabiliser of the vacuum point p in Sp(4,3) (order 1296).  Q = its unipotent radical (elements of 3-power order acting
trivially on p-perp/p, order 27).  Check: Q extraspecial 3^{1+2} (non-abelian, exponent 3, centre order 3, 11 classes:
9 one-dimensional + 2 three-dimensional irreps) = Delta(27) as an abstract group.  Levi action of P on the 2-dimensional
space p-perp/p: linear group of order 24 with the element-order profile of SL(2,3).  P/{+-1} has order 648 =
3^{1+2} x| SL(2,3), the structure of Sigma(216x3) in SU(3).  Q acts regularly on the 27 opposite points, so functions on
them form the regular representation: each 3-dimensional irrep occurs 3 times (families as Delta(27) triplets).
"""
import json, os
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12827_steinberg.py")).read().split("res = dict(group_order=len(G))")[0]
exec(src)
P0 = np.array(pts[0]); p0 = 0
Pset = [M for M in G if pidx[norm(M @ P0)] == p0]
# basis adapted: p, two vectors spanning p-perp/p, and a hyperbolic partner
perp = [np.array(v) for v in itertools.product(range(3), repeat=4) if any(v) and (np.array(v) @ Om @ P0) % 3 == 0]
def rank3(vs):
    M = np.array(vs) % 3; r = 0; M = M.copy()
    for c in range(M.shape[1]):
        piv = next((i for i in range(r, len(M)) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]; M[r] = (M[r] * pow(int(M[r, c]), 1, 3)) % 3
        if M[r, c] == 2: M[r] = (M[r] * 2) % 3
        for i in range(len(M)):
            if i != r and M[i, c]: M[i] = (M[i] - M[i, c] * M[r]) % 3
        r += 1
    return r
e1 = next(v for v in perp if rank3([P0, v]) == 2)
e2 = next(v for v in perp if rank3([P0, e1, v]) == 3)
f = next(np.array(v) for v in itertools.product(range(3), repeat=4) if rank3([P0, e1, e2, np.array(v)]) == 4)
B = np.array([P0, e1, e2, f]).T % 3            # columns
def inv_mod3(A):
    n = A.shape[0]; M = np.concatenate([A % 3, np.eye(n, dtype=int)], axis=1)
    for c in range(n):
        piv = next(i for i in range(c, n) if M[i, c] % 3)
        M[[c, piv]] = M[[piv, c]]
        if M[c, c] == 2: M[c] = (M[c] * 2) % 3
        for i in range(n):
            if i != c and M[i, c]: M[i] = (M[i] - M[i, c] * M[c]) % 3
    return M[:, n:] % 3
Binv = inv_mod3(B)
assert np.all((Binv @ B) % 3 == np.eye(4, dtype=int))
def levi(M):
    A = (Binv @ M @ B) % 3                     # in adapted basis; block [1:3,1:3] acts on p-perp/p
    return tuple(A[1:3, 1:3].flatten())
def order(M):
    A = np.eye(4, dtype=int)
    for n in range(1, 100):
        A = (M @ A) % 3
        if np.all(A == np.eye(4, dtype=int)): return n
levis = Counter(levi(M) for M in Pset)
Lgroup = list(levis)
def mat(t): return np.array(t).reshape(2, 2)
def ord2(t):
    A = np.eye(2, dtype=int); X = mat(t)
    for n in range(1, 30):
        A = (X @ A) % 3
        if np.all(A == np.eye(2, dtype=int)): return n
Lorders = Counter(ord2(t) for t in Lgroup)
Lstate = dict(order=len(Lgroup), element_orders=dict(Lorders), all_det1=all(int(round(np.linalg.det(mat(t)))) % 3 == 1 for t in Lgroup))
Q = [M for M in Pset if levi(M) == (1, 0, 0, 1) and order(M) in (1, 3)]
# remove scalar -I contamination: -I has order 2 so excluded
def key(M): return tuple(M.flatten())
Qk = {key(M): M for M in Q}
comm = all(np.all((A @ Bm - Bm @ A) % 3 == 0) for A in Q for Bm in Q)
centre = [A for A in Q if all(np.all((A @ Bm - Bm @ A) % 3 == 0) for Bm in Q)]
classes = set()
for A in Q:
    classes.add(frozenset(key((X @ A @ X @ X) % 3) for X in Q))      # X^-1 = X^2 (exponent 3)
res = dict(P_order=len(Pset), P_mod_pm1_order=len(Pset) // 2, levi_on_pperp_mod_p=Lstate,
           Q_order=len(Q), Q_abelian=bool(comm), Q_exponent_3=all(order(M) in (1, 3) for M in Q), Q_centre_order=len(centre),
           Q_conjugacy_classes=len(classes))
res["Q_irreps"] = "9 x dim1 + 2 x dim3" if (len(Q) == 27 and len(classes) == 11) else "check"
# regular action of Q on opposite points
opp = [i for i in range(40) if i != p0 and om(pts[i], pts[p0]) != 0]
orbit = {pidx[norm(M @ np.array(pts[opp[0]]))] for M in Q}
stab = sum(1 for M in Q if pidx[norm(M @ np.array(pts[opp[0]]))] == opp[0])
res["Q_regular_on_27_opposite"] = bool(len(orbit) == 27 and stab == 1)
res["multiplicity_of_each_triplet_in_functions_on_27"] = 3
res["identification"] = "P/{+-1} = 3^{1+2} x| SL(2,3) (order 648): structure of Sigma(216x3); Q = Delta(27)" if (
    len(Q) == 27 and not comm and len(centre) == 3 and Lstate["order"] == 24 and Lstate["all_det1"]) else "check"
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12834_vacuum_stabiliser_flavour.json"), "w"), indent=1)
