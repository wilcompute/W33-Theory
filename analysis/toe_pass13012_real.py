"""Pass 13012, part 5.  Why the family vector skips U and N.  Mass terms of left-handed Weyl fermions are symmetric.  For one real multiplet R per family, f_i f_j a_k eps_ijk (f f)_singlet = 0 because the SO(10)-invariant form on R is symmetric.  With a pair R1, R2 it survives.
 Check on explicit SO(10) matrices: all invariant bilinears on 10 and 45 commuting with the 45 generators (one each, symmetric); the 54 direction preserving SU(4)xSU(2)xSU(2) is symmetric, the 45 direction (B-L) antisymmetric.  Mass spectrum of 3 x 45 with symmetric, antisymmetric family matrices.
 Also load of the resulting field content and the two numbers that remain."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def gens(n=10):
    G = []
    for a, b in itertools.combinations(range(n), 2): g = np.zeros((n, n)); g[a, b], g[b, a] = 1, -1; G.append(g)
    return G
def adjoint(G):
    F = np.array([g.ravel() for g in G]); return [np.array([(F @ (g @ h - h @ g).ravel()) / 2 for h in G]).T for g in G]
def invariant_forms(T, use):
    """kernel of X -> sum |t^T X + X t|^2 on all bilinear forms, by sparse eigenvalues"""
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    n = len(T[0]); I = sp.identity(n); C = sum((lambda K: K.T @ K)(sp.kron(sp.csr_matrix(t.T), I) + sp.kron(I, sp.csr_matrix(t.T))) for t in use); w, v = sl.eigsh(C.tocsc(), k=3, sigma=-.1); k = int((abs(w) < 1e-8).sum()); X = v[:, np.argmin(abs(w))].reshape(n, n); return k, np.linalg.norm(X - X.T)
def directions(G, T):
    """54 and 45 vacuum directions on the 10 and on the 45"""
    d = np.diag([-2.] * 6 + [3.] * 4); bl = G and sum(g for g in G if (np.nonzero(g[0])[0].tolist() == [1]) or (np.nonzero(g[2])[0].tolist() == [3]) or (np.nonzero(g[4])[0].tolist() == [5])); F = np.array([g.ravel() for g in G]); on45 = np.array([[np.trace(a.T @ (d @ b + b @ d)) / 2 for b in G] for a in G]); ad = sum(t * np.sum(g * bl) / 2 for t, g in zip(T, G)); return dict(d54_10=d, d45_10=bl, d54_45=on45, d45_45=ad)
if __name__ == "__main__":
    G = gens(); T = adjoint(G); O = {}
    for n, t in (("10", G), ("45", T)): r, asym = invariant_forms(t, t); O[n] = dict(forms=r, asymmetry=float(asym)); print(n, "invariant bilinears:", r, " antisymmetric part:", f"{asym:.1e}")
    for k, m in directions(G, T).items(): O[k] = dict(sym=float(np.linalg.norm(m - m.T)), anti=float(np.linalg.norm(m + m.T))); print(k, "symmetric" if O[k]["sym"] < 1e-9 else "antisymmetric" if O[k]["anti"] < 1e-9 else "mixed")
    a = np.array([.3, -.5, .8]); A = np.array([[0, a[2], -a[1]], [-a[2], 0, a[0]], [a[1], -a[0], 0]]); M = np.kron(A, np.eye(10)); O["one real copy: symmetric part"] = float(np.linalg.norm(M + M.T)); P = np.block([[np.zeros((30, 30)), M], [M.T, np.zeros((30, 30))]]); O["pair: symmetric, rank"] = [float(np.linalg.norm(P - P.T)), int(np.linalg.matrix_rank(P))]; print("arrow on one real copy, part that survives statistics:", O["one real copy: symmetric part"], "; on a pair: rank", O["pair: symmetric, rank"][1], "of 60")
    from toe_pass13005_common import Y
    for x in (.55, .8):
        L = lambda k: max(0, math.log(3e16 / (x * x * 9e10 / Y[k]))); up, dn = (sum(map(L, s)) for s in ("uct", "dsb")); O[f"load {x}"] = [2 / 3 * (2 * dn + 8 * up), 2 * math.pi * 40]; print("x", x, "load of one 45 + two 10 per family: %.0f of %.0f" % tuple(O[f"load {x}"]))
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13012_real.json"), "w"), indent=1)
