"""Pass 13110: E7 gauge theory on an elliptic surface S over a torus with chi(O_S) = 1, K_S = F.  Neron-Severi lattice: <F, O> + (-L), L = Mordell-Weil lattice (positive, even).  D = aF + bO + w: D^2 = 2ab - b^2 - |w|^2, D.F = b.
BHV: number of chiral fields in R (bundle D) = h1(D) + h0(-D) + h2(-D), in R* the same with D -> -D.  Zero slopes give h0(D) = h0(-D) = 0.  chi(D) = 1 + (D^2 - D.F)/2."""
import itertools as it, json, math, os
import numpy as np
from scipy.optimize import linprog
HERE = os.path.dirname(os.path.abspath(__file__))
class NS:
    def __init__(s, G): s.G = np.array(G); s.r = len(G); Q = np.zeros((s.r + 2,) * 2); Q[0, 1] = Q[1, 0] = 1; Q[1, 1] = -1; Q[2:, 2:] = -s.G; s.Q = Q
    def dot(s, a, b): return float(np.asarray(a) @ s.Q @ np.asarray(b))
    def chi(s, D): return 1 + (s.dot(D, D) - D[1]) / 2
    def count(s, D):
        """(N_R, N_R*) for a zero-slope class.  D.F = 0 and D nontrivial on the fibres: rigorous.  D.F != 0: assumes the push-forward to the base torus is semistable"""
        D = np.asarray(D)
        if not D.any(): return (1 + 1, 1 + 1)      # neutral adjoint: h1(O) = h2(O) = 1
        b = D[1]
        if b == 0: n = -s.chi(D); return (n, n)
        if b < 0: return s.count(-D)[::-1]
        a, c = s.chi(-D), -s.chi(D); return (c + max(a, 0), max(-a, 0))     # h1(D) + h2(-D), h1(-D)
def spectrum(X, al, n1, n2=None):
    q = {"(3,2,2)": al, "U (3,1,1)_4/3": 2 * al}
    for nm, n in (("16", n1),) + ((("16'", n2),) if n2 is not None else ()): q.update({nm + " q": n, nm + " q^c": n - al, nm + " l": n - 2 * al, nm + " l^c": n + al})
    if n2 is not None: b = al - n1 - n2; q.update({"10 D": b + al, "10 D^c": b - al, "10 Delta": b, "singlet": n1 - n2})
    return {k: dict(cls=v.tolist(), square=X.dot(v, v), fibre=float(v[1]), number=X.count(v)) for k, v in q.items()}
def kaehler(X, cl, R=7):
    """J = O + tF + j with J.cl = 0, J^2 > 0 and J.S > 0 for every section S = O + |s|^2/2 F + s, s in L; maximises the smallest J.S over t and j orthogonality by sampling"""
    r = X.r; S = np.array([(np.array(s) @ X.G @ np.array(s) / 2, 1, *s) for s in it.product(range(-R, R + 1), repeat=r) if np.array(s) @ X.G @ np.array(s) <= 40]); best = None
    A = np.array([X.Q @ c for c in cl]); A = np.vstack([A, np.eye(r + 2)[1]]); rhs = np.r_[np.zeros(len(cl)), 1.]; x0, res, rk, _ = np.linalg.lstsq(A, rhs, rcond=None)
    if np.abs(A @ x0 - rhs).max() > 1e-9: return None
    N = np.linalg.svd(A)[2][rk:].T; M = -(S @ X.Q); o = linprog(np.r_[np.zeros(N.shape[1]), -1.], A_ub=np.c_[M @ N, np.ones(len(S))], b_ub=-(M @ x0), bounds=[(-50, 50)] * N.shape[1] + [(None, 1)]) if N.shape[1] else None; y = x0 + (N @ o.x[:-1] if o is not None and o.status == 0 else 0); c = N.shape[1]
    cand = [y] + ([y * .5 + .5 * (x0 + N @ z) for z in np.random.default_rng(0).normal(size=(4000, c)) * 2] if c else [])
    for J in cand:
        m = float((S @ X.Q @ J).min()); sq = X.dot(J, J)
        if sq > 1e-6 and m > 1e-6 and (best is None or min(m, sq) > best[0]): best = (min(m, sq), J.tolist(), m, sq)
    return best
def lattices(vv, m, z2):
    """Gram of (p, v, w2): |p|^2 = 2, <p,v> = 0, |v|^2 = vv, <w2,p> = 1, |w2|^2 = 2, <w2,v> = m"""
    G = np.array([[2, 0, 1], [0, vv, m], [1, m, z2]]); return G if np.linalg.eigvalsh(G)[0] > 1e-9 else None
if __name__ == "__main__":
    out = []
    for sq in (-1, -3, -5):       # E6: n1^2
        for a in range(2, 7):
            vv = 6 * a - 9 - sq - 8
            if vv <= 0 or vv % 2: continue
            X = NS([[2, 0], [0, vv]]); al = np.array([1, 0, 1, 0]); n1 = np.array([a, 3, 2, 1]); J = kaehler(X, [al, n1]); s = spectrum(X, al, n1); print("E6 n1^2", sq, "a", a, "|v|^2", vv, {k: v["number"] for k, v in s.items()}, "J", None if J is None else np.round(J[1:2] + J[2:], 3) if False else (np.round(J[1], 3).tolist(), round(J[2], 3), round(J[3], 3)))
            for c, x in it.product(range(-3, 4), (-1, 0, 1, 2)):
                m = 3 * c - 2 - x; G = lattices(vv, m, 2)      # x = n1.n2 = 3c - <w1,w2>, w1 = 2p + v
                if G is None: continue
                Y = NS(G); al3, n3, n2 = np.array([1, 0, 1, 0, 0]), np.array([a, 3, 2, 1, 0]), np.array([c, 0, 0, 0, 1]); assert Y.dot(n3, n2) == x and Y.dot(n2, n2) == -2 and Y.dot(n2, al3) == -1 and Y.dot(n3, al3) == -1
                K = kaehler(Y, [al3, n3, n2])
                if K: out.append(dict(n1sq=sq, a=a, c=c, x=x, gram=G.tolist(), J=K[1], minJS=K[2], J2=K[3], spectrum=spectrum(Y, al3, n3, n2)))
    print("E7 solutions", len(out))
    for o in out[:12]: print(o["n1sq"], o["a"], o["c"], "x", o["x"], "gram", o["gram"], "J", np.round(o["J"], 3).tolist(), round(o["minJS"], 3), round(o["J2"], 3), {k: v["number"] for k, v in o["spectrum"].items()})
    json.dump(out, open(os.path.join(HERE, "..", "data", "toe_pass13110_surface.json"), "w"), indent=1)
