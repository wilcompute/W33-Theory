"""Pass 13110: exact checks for the one-surface model.
(1) For J = O + tF + j and a section S_s, J.S_s = |s - j|^2/2 + (J^2 - 1)/2: a finite, exact check (sections_ok).  Irreducible curves with b = C.F >= 2 only obey C^2 >= -b in general (g >= 1 over a torus);
    `strict` tests that bound and can never pass for n1^2 >= -3, because n1 itself has b = 3, C^2 >= -3 and slope zero.  On a surface where curves exist only in their expected (reduced) dimension (C^2 - b)/2 + 1 >= 0 one has
    C^2 >= b - 2 >= 0 and J.C > 0 follows from J^2 > 0.  That genericity is ASSUMED, not proved.
(2) Lattices realised by explicit surfaces y^2 = x^3 + A x + B, A in H0(4b), B in H0(6b) on the torus Y^2 = X^3 + p X + q; sections of height 2 are integral points x in <1,X>, y in <1,X,Y>."""
import itertools as it, json, os, sys
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
LAT = {"2A1": [[2, 0], [0, 2]], "A2": [[2, 1], [1, 2]], "3A1": [[2, 0, 0], [0, 2, 0], [0, 0, 2]], "A2+A1": [[2, 1, 0], [1, 2, 0], [0, 0, 2]], "control 2+4": [[2, 0], [0, 4]], "control A3": [[2, 1, 1], [1, 2, 1], [1, 1, 2]], "D4": [[2, -1, 0, 0], [-1, 2, -1, -1], [0, -1, 2, 0], [0, -1, 0, 2]]}
def vecs(G, R): return np.array(list(it.product(range(-R, R + 1), repeat=len(G))))
def dotF(G, a, b): return sum(Fr(int(G[i][k])) * a[i] * b[k] for i in range(len(G)) for k in range(len(G)))
def sections_ok(G, t, j):
    """exact: J^2 > 0 and J.S > 0 for all sections"""
    return ample(G, t, j, bmax=1)
def ample(G, t, j, bmax=60):
    """exact: J^2 > 0 and J.C > 0 for every class C with C.F = b >= 1 and C^2 >= -b, for rational t, j"""
    J2 = 2 * t - 1 - dotF(G, j, j)
    if J2 <= 0: return False, J2, None
    Gi = np.linalg.inv(np.array(G, float)); worst = None; b = 1
    while b == 1 or (b * J2 < 1 and b <= bmax):
        rad = float(b * (1 - b * J2)) + 2.0 * b + 1e-9; cen = np.array([float(b * x) for x in j]); w = np.sqrt(np.maximum(rad * np.diag(Gi), 0))
        for c in it.product(*[range(int(np.ceil(cen[i] - w[i])), int(np.floor(cen[i] + w[i])) + 1) for i in range(len(G))]):
            cc = dotF(G, c, c); a = -((-(cc + b * b - b)) // (2 * b)); v = a + b * t - b - dotF(G, j, c)
            if worst is None or v < worst: worst = v
            if v <= 0: return False, J2, v
        b += 1
    return True, J2, worst
def search(name, e7, n1sq, amax=8):
    G = np.array(LAT[name]); r = len(G); V = vecs(G, 3 if r > 2 else 6); nn = np.einsum("ai,ij,aj->a", V, G, V); roots = V[nn == 2]; out = []; p = roots[0]; seen = set()
    near = V[nn <= 14]
    for a in range(2, amax + 1):
        W = V[(nn == 6 * a - 9 - n1sq) & (V @ G @ p == 4)]
        for w1 in W:
            for c, w2 in (((c, w) for w in roots if w @ G @ p == 1 for c in range(-2, 4)) if e7 else ((None, None),)):
                x = None if w2 is None else 3 * c - w1 @ G @ w2
                if x is not None and not (n1sq + 2 * x in (-1, -3)): continue
                rows = [p @ G] + ([w2 @ G] if e7 else []); rhs = [1.] + ([float(c)] if e7 else []); A = np.array(rows, float); j0 = np.linalg.lstsq(A, np.array(rhs), rcond=None)[0]; N = np.linalg.svd(A)[2][len(rows):].T
                key = (a, x, tuple(sorted(np.round([w1 @ G @ w1, 0 if w2 is None else w1 @ G @ w2, c or 0], 6))))
                if key in seen: continue
                if N.shape[1]:            # maximum of J^2 on the slope-zero plane, then a grid round it
                    H = N.T @ G @ N; y0 = np.linalg.solve(H, N.T @ G @ (w1 / 3 - j0)); g = np.linspace(-.6, .6, 13 if N.shape[1] < 3 else 7); Y = y0 + np.array(list(it.product(g, repeat=N.shape[1]))); js = j0 + Y @ N.T
                else: js = j0[None]
                t = (3 - a + js @ G @ w1) / 3; J2 = 2 * t - 1 - np.einsum("ai,ij,aj->a", js, G, js); d = js[:, None] - near[None]; s = np.einsum("abi,ij,abj->ab", d, G, d).min(1) / 2 + J2 / 2 - .5; m = np.minimum(J2, s)
                for i in np.argsort(-m)[:3]:
                    if m[i] <= 1e-6: break
                    # rational point on the same plane
                    import sympy as sp
                    yy = [Fr(float(z)).limit_denominator(24) for z in js[i]]; M = sp.Matrix(np.array(rows, int).tolist()); e = sp.Matrix([int(z) for z in rhs]) - M * sp.Matrix([sp.Rational(z.numerator, z.denominator) for z in yy]); f = M.T * (M * M.T).inv() * e; jj = [z + Fr(int(sp.Rational(h).p), int(sp.Rational(h).q)) for z, h in zip(yy, f)]
                    tt = (3 - a + dotF(G, jj, [int(z) for z in w1])) / 3; ok, j2, wst = sections_ok(G.tolist(), tt, jj)
                    if ok:
                        seen.add(key); out.append(dict(lattice=name, n1sq=n1sq, a=a, c=None if c is None else int(c), x=None if x is None else int(x), p=p.tolist(), w1=w1.tolist(), w2=None if w2 is None else w2.tolist(), t=str(tt), j=[str(z) for z in jj], J2=str(j2), min_JC=str(wst))); break
    return out
if __name__ == "__main__":
    res = []
    for name in LAT:
        for e7 in (False, True):
            for sq in (-1, -3, -5):
                o = search(name, e7, sq); res += [dict(model="E7" if e7 else "E6", **z) for z in o]
                print(name, "E7" if e7 else "E6", "n1^2", sq, "solutions", len(o), "" if not o else {k: o[0][k] for k in ("a", "c", "x", "w1", "w2", "t", "j", "J2", "min_JC")}, flush=True)
    json.dump(res, open(os.path.join(HERE, "..", "data", "toe_pass13110_exact.json"), "w"), indent=1)
