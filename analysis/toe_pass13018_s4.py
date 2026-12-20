"""Pass 13018, part 6.  Answer to ANCHOR_TRIPLET.md (64f72bd98): under S4 the symmetric matrix |eps|a transforms like the triplet T, the antisymmetric [a]x like det(T) T.  One arrow a in T can feed both only if the antisymmetric term carries the sign representation.
 Assignment tested here: a in T, Sigma (45, B-L, CP-odd) in the sign representation 1', S in 1 + 2.  All 24 signed permutation matrices with product of signs +1."""
import itertools, json, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def group():
    G = []
    for p in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            if np.prod(s) == 1: M = np.zeros((3, 3)); M[list(p), range(3)] = s; G.append(M)
    return G
cross = lambda a: np.array([[0, a[2], -a[1]], [-a[2], 0, a[0]], [a[1], -a[0], 0.]]); circ = lambda a: np.array([[0, a[2], a[1]], [a[2], 0, a[0]], [a[1], a[0], 0.]])
def check():
    rng = np.random.default_rng(0); a = rng.normal(size=3); s = rng.normal(size=3); G = group(); r = dict(order=len(G), sym=0., anti_plain=0., anti_sigma=0., sym_sigma=0., S=0.)
    for g in G:
        d = round(np.linalg.det(g)); b = g @ a; P = abs(g); r["sym"] = max(r["sym"], np.abs(g @ circ(a) @ g.T - circ(b)).max()); r["anti_plain"] = max(r["anti_plain"], np.abs(g @ cross(a) @ g.T - cross(b)).max()); r["anti_sigma"] = max(r["anti_sigma"], np.abs(g @ cross(a) @ g.T - d * cross(b)).max()); r["sym_sigma"] = max(r["sym_sigma"], np.abs(g @ circ(a) @ g.T - d * circ(b)).max()); r["S"] = max(r["S"], np.abs(g @ np.diag(s) @ g.T - np.diag(P @ s)).max())
    return {k: float(v) for k, v in r.items()}
if __name__ == "__main__": r = check(); print(r); json.dump(r, open(os.path.join(ROOT, "data", "toe_pass13018_s4.json"), "w"), indent=1)
