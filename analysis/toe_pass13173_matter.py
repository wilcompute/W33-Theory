"""Pass 13173 A,E: matter of the three copies, and the three sets of 12.  C^6 = three planes, one for each SU(3) of the common law.
 (1) is there a turn of phases, one per plane (invisible to the common mirrors), that moves copy 4 -> 5 -> 6 -> 4 and keeps the 126?
 (2) matter: for each E6 the 27 weights (products 0,+-1 with its roots). Are the three sets of 27 different? do they look alike to the common law?
 (3) which three matter particles can meet (sum zero)? within a copy, and between copies.   (4) where do the 12s live, which copies do they join?"""
import json
from collections import Counter
from itertools import combinations, product
import numpy as np
from toe_pass13171_seven import vectors, mirrors, key
W = np.exp(2j * np.pi / 3); V = vectors(); E = sorted(V); A = mirrors(list(V.values())); K = {key(v): i for i, v in enumerate(A)}
S = lambda pl: {K[key(m)] for m in mirrors([V[e] for e in E if set(e) <= set(pl)])}
four = S(range(4)); X = {k: S((0, 1, 2, 3, k)) for k in (4, 5, 6)}; ex = {k: X[k] - four for k in X}
fl = sorted(four); comp = []
while fl: c = [i for i in fl if abs(np.vdot(A[i], A[fl[0]])) > .5]; comp.append(c); fl = [i for i in fl if i not in c]
Pr = []
for c in comp: u, s, v = np.linalg.svd(np.array([A[i] for i in c])); B = v[:2].T; Pr.append(B @ B.conj().T)      # projector on the plane (vectors as columns)
turns = []
for q in product(range(6), repeat=2):
    U = Pr[0] + np.exp(1j * np.pi * q[0] / 3) * Pr[1] + np.exp(1j * np.pi * q[1] / 3) * Pr[2]; im = [K.get(key(U @ v)) for v in A]
    if None in im: continue
    turns.append((q, tuple(next((b for b in ex if {im[x] for x in ex[a]} == ex[b]), 0) for a in ex)))
print("planes", [len(c) for c in comp], "phase turns that keep the 126:", turns)
def realroots(k):                                                       # choose phases so that all products are real
    I = sorted(X[k]); R = {I[0]: A[I[0]]}; todo = [I[0]]
    while todo:
        a = todo.pop()
        for b in I:
            z = np.vdot(R[a], A[b])
            if b not in R and abs(z) > .5: R[b] = A[b] / (z / abs(z)); todo.append(b)
    return np.array([R[i] for i in I])
def weights(k):
    R = realroots(k); G = (R.conj() @ R.T).real; b = [0]
    for i in range(1, 36):
        if np.linalg.matrix_rank(G[np.ix_(b + [i], b + [i])], tol=1e-6) == len(b) + 1: b.append(i)
    b = b[:6]; Bm = R[b]; out = []
    for p in product((-1, 0, 1), repeat=6):
        w = np.linalg.solve(G[np.ix_(b, b)], np.array(p, float)) @ Bm
        if abs(np.vdot(w, w).real - 4 / 3) < 1e-6 and np.all(np.abs((R.conj() @ w).real) < 1.01): out.append(w)
    return np.array(out)
M = {}
for k in X:
    w = weights(k); g = (w.conj() @ w.T).real; s = [0]
    s = [i for i in range(len(w)) if abs(g[0, i] - 4 / 3) < 1e-6 or min(abs(g[0, i] - 1 / 3), abs(g[0, i] + 2 / 3)) < 1e-6]; M[k] = w[s]
rows = dict(turns=[[list(a), list(b)] for a, b in turns], weights=[len(M[k]) for k in M])
L = {k: {key(w) for w in M[k]} for k in M}; rows["lines_each"] = [len(L[k]) for k in L]; rows["lines_all"] = len(set().union(*L.values())); print("matter lines per copy", rows["lines_each"], "together", rows["lines_all"])
sig = lambda w: tuple(sorted(tuple(np.round([abs(np.vdot(A[i], w)) for i in c], 3)) for c in comp)); pat = lambda w: tuple(int(np.linalg.norm(p @ w) > 1e-6) for p in Pr); rows["planes"] = {str(k): {str(a): b for a, b in Counter(map(pat, M[k])).items()} for k in M}; look = {k: Counter(tuple(tuple(np.round([abs(np.vdot(A[i], w)) for i in c], 2) + 0.) for c in comp) for w in M[k]) for k in M}; rows["look_alike"] = look[4] == look[5] == look[6]; print("planes", rows["planes"], "look alike", rows["look_alike"])
# meetings: three weights, each up to a cube root of one common to its copy, sum zero
def meet(a, b, c): return sum(any(np.allclose(x + y, -z) for z in M[c]) for i, x in enumerate(M[a]) for j, y in enumerate(M[b]) if a != b or i < j)
T = {}
for a, b, c in [(4, 4, 4), (5, 5, 5), (4, 5, 6), (4, 4, 5), (4, 4, 6), (4, 5, 5)]:
    best = 0
    for f in product(range(6), repeat=2):
        x, y, z = M[a], np.exp(1j * np.pi * f[0] / 3) * M[b], np.exp(1j * np.pi * f[1] / 3) * M[c]; D = np.abs(x[:, None, None] + y[None, :, None] + z[None, None]).max(-1); best = max(best, int((D < 1e-6).sum()))
    T[f"{a}{b}{c}"] = best
rows["meetings_ordered"] = T; print("ordered triples that can meet (best phases)", T)
rest = set(range(126)) - four - ex[4] - ex[5] - ex[6]; info = Counter(tuple(np.round([np.linalg.norm(p @ A[i]) ** 2 for p in Pr], 2) + 0.) for i in rest); rows["twelves_live"] = {str(k): v for k, v in info.items()}; print("12s: weight in the three planes", dict(info))
rows["copies_live"] = {str(k): v for k, v in Counter(tuple(np.round([np.linalg.norm(p @ A[i]) ** 2 for p in Pr], 2) + 0.) for i in ex[4]).items()}
move = []
for P0 in info:
    i = next(i for i in rest if tuple(np.round([np.linalg.norm(p @ A[i]) ** 2 for p in Pr], 2) + 0.) == P0); im = [K[key(v - A[i] * np.vdot(A[i], v))] for v in A]; lab = lambda x: next((k for k in ex if x in ex[k]), "law" if x in four else "12"); C = Counter((str(lab(x)), str(lab(im[x]))) for k in ex for x in ex[k]); move.append({"-".join(k): v for k, v in C.items()})
rows["twelve_moves"] = move; print("a 12-mirror moves the copies' mirrors:", move[0]); rows["set_with_plane"] = [len(mirrors([A[i] for i in rest if np.linalg.norm(p @ A[i]) < 1e-6] or [A[0]])) for p in Pr]; print(rows["set_with_plane"])
json.dump(rows, open("../data/toe_pass13173_matter.json", "w"), indent=1)
