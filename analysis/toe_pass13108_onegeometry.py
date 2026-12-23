"""Pass 13108: up-type partners and families on one Calabi-Yau threefold.  X = (2,2,-K_B) hypersurface in P1 x P1 x B.  Flux M = O(1,-1,0) along B-L breaks SO(10) to SU(3)xSU(2)xSU(2)xU(1): (3,2,2) sees M, U = (3,1,1)_{4/3} sees M^2.
Koszul: h*(O(a,-a,0)) = (0, a^2-1, a^2-1, 0), a >= 1.  Families: S(U(1)^4 x U(1)) with W_a, sum W_a = 2M; quarks W M^0, W M^-1 and leptons W M^-2, W M."""
import itertools as it, json, math, os, sys
import numpy as np
from scipy.optimize import linprog
HERE = os.path.dirname(os.path.abspath(__file__))
GEO = {"P2": dict(n=3, d={(0, 1, 2): 3, (0, 2, 2): 2, (1, 2, 2): 2}, c2=(24, 24, 36)), "P1xP1": dict(n=4, d={(0, 1, 2): 2, (0, 1, 3): 2, (0, 2, 3): 2, (1, 2, 3): 2}, c2=(24, 24, 24, 24))}
def koszul(a):
    """h^i(X, O(a,-a,0)) from the ambient space P1 x P1 x B, B a del Pezzo surface: h(O_B) = (1,0,0), h(K_B) = (0,0,1); no cancellation is possible because the two pieces sit in degrees 1 and 3"""
    h = lambda k: (max(k + 1, 0), max(-k - 1, 0)); amb = [0] * 5; nor = [0] * 5
    for (i, u), (j, v) in it.product(enumerate(h(a)), enumerate(h(-a))): amb[i + j] += u * v
    for (i, u), (j, v) in it.product(enumerate(h(a - 2)), enumerate(h(-a - 2))): nor[i + j + 2] += u * v
    assert sum(amb) == amb[1] and sum(nor) == nor[3]; return [0, amb[1], nor[3], 0]
def tens(g):
    T = np.zeros((g["n"],) * 3)
    for k, v in g["d"].items():
        for p in set(it.permutations(k)): T[p] = v
    return T
def chi(m, g, T): m = np.asarray(m, float); return np.einsum("ijk,...i,...j,...k->...", T, m, m, m) / 6 + m @ np.array(g["c2"]) / 12
def scan(name, R, target=3):
    g = GEO[name]; T = tens(g); n = g["n"]; M = np.array([1, -1] + [0] * (n - 2)); L = np.array(list(it.product(range(-R, R + 1), repeat=n))); X = np.stack([np.rint(chi(L + k * M, g, T)) for k in (0, -1, -2, 1)], 1); ok = (X <= 0).all(1) & (X >= -target).all(1); L, X = L[ok], X[ok].astype(int)
    pairs = {}; N = len(L); cnt = dict(lines=N, index=0, D=0, slope=0, anomaly=0); sol = []
    for i in range(N):
        s = X[i] + X[i:]; good = np.where((s >= -target).all(1))[0] + i
        for j in good: pairs.setdefault(tuple(L[i] + L[j]) + tuple(X[i] + X[j]), []).append((i, j))
    need = lambda k: tuple(2 * M - np.array(k[:n])) + tuple(-target - np.array(k[n:])); seen = set()
    for k in pairs:
        for p in pairs.get(need(k), []):
            for q in pairs[k]:
                s = tuple(sorted(p + q))
                if s in seen: continue
                seen.add(s); cnt["index"] += 1; W = L[list(s)]; ND = sum(chi(W[a] + W[b], g, T) for a, b in it.combinations(range(4), 2))
                if abs(ND) > 1e-9: continue
                cnt["D"] += 1; V = W - M / 2; c = -.5 * (np.einsum("ijk,ai,aj->k", T, V, V) + 3 * np.einsum("ijk,i,j->k", T, M, M))
                if (c > np.array(g["c2"]) + 1e-9).any(): cnt["anomaly"] += 1; continue
                B = np.vstack([W, M]); t = slope(B, T, n)
                if t is not None: cnt["slope"] += 1; sol.append(dict(W=W.tolist(), t=t, c2=c.tolist(), chi=X[list(s)].tolist()))
    return cnt, sol
def slope(B, T, n, tries=6):
    from scipy.optimize import least_squares
    U = np.linalg.svd(B)[2][:np.linalg.matrix_rank(B)]; r = np.random.default_rng(0)
    if len(U) >= n: return None
    for _ in range(tries):
        s = least_squares(lambda x: (lambda t: U @ np.einsum("ijk,j,k->i", T, t, t))(np.exp(x) / np.exp(x).sum()), r.normal(size=n), bounds=(-6, 6))
        if s.cost < 1e-18: t = np.exp(s.x); return (t / t.min()).tolist()
    return None
if __name__ == "__main__":
    print("h*(O(a,-a,0)):", {a: koszul(a) for a in (1, 2, 3)}); out = dict(koszul={a: koszul(a) for a in (1, 2, 3)})
    for name, R in (("P2", 5), ("P1xP1", 2)):
        g = GEO[name]; T = tens(g)
        for tg in ((3,) if name == "P2" else (3, 6)): c, s = scan(name, R, tg); print(name, "families", tg, c, s[:2]); out[f"{name}_{tg}"] = dict(range=R, counts=c, solutions=s[:40], n=len(s))
    json.dump(out, open(os.path.join(HERE, "..", "data", "toe_pass13108_onegeometry.json"), "w"), indent=1, default=float)
