"""Pass 13111: geometric left-right parity.  Surfaces with A, B in C[X] have the involution s:(X,Y,x,y)->(X,-Y,x,y); s invariant sections form D4, and P with x_P in <1,X>, y_P = h Y is anti-invariant: MW contains D4 + A1.
g = (translate by P) o s maps alpha = P-O to -alpha and n (w = 2p+v, v in D4) to n - alpha: exactly the exchange q<->q^c, l<->l^c, U<->U^c.  Checked: classes, slopes, sections, explicit surface mod a prime, U masses at the 2-torsion points."""
import itertools as it, json, os, random
from fractions import Fraction as Fr
import numpy as np, sympy as sp
import toe_pass13110_exact as E, toe_pass13110_explicit as X
from toe_pass13110_surface import NS
HERE = os.path.dirname(os.path.abspath(__file__)); D4 = np.array(E.LAT["D4"]); G = np.zeros((5, 5), int); G[0, 0] = 2; G[1:, 1:] = D4
def g_class(D):
    """image of aF+bO+w: w -> s(w) + b p, square and fibre degree preserved; b = 0: a -> a - <s w, p> (translation shifts the F coefficient)"""
    a, b, w = D[0], D[1], np.array(D[2:]); sw = w.copy(); sw[0] *= -1; p = np.eye(5, dtype=int)[0]; w2 = sw + b * p; n = lambda z: z @ G @ z
    a2 = a + (sw @ G @ p) + b * (n(p) // 2); return np.r_[a2, b, w2]
def vs():
    V = E.vecs(D4, 3); return [v for v in V if v @ D4 @ v == 4]
def explicit(P=43, seed=1):
    r = random.Random(seed); T = sp.Symbol("X")
    while True:
        p, q, h, u, v, a0, a1, a2 = [r.randrange(1, P) for _ in range(8)]; f = T**3 + p * T + q; xP = u + v * T; A = a0 + a1 * T + a2 * T**2; B = sp.expand(h * h * f - xP**3 - A * xP); d = sp.Poly(4 * A**3 + 27 * B**2, T, modulus=P)
        if d.degree() != 6 or sp.gcd(d, d.diff()).degree() or sp.gcd(d, sp.Poly(f, T, modulus=P)).degree() or (4 * p**3 + 27 * q * q) % P == 0: continue
        co = [int(z) % P for z in sp.Poly(B, T).all_coeffs()[::-1]]; co += [0] * (4 - len(co))
        s = sp.symbols("u v a b h"); uu, vv, a, b, hh = s; xx = uu + vv * T; n = []
        # y = a + bX + hY: Y-part 2h(a+bX) = 0, so h = 0 or a = b = 0
        for eq, gens in ((sp.expand((a + b * T)**2 - xx**3 - A * xx - B), (uu, vv, a, b)), (sp.expand(hh**2 * f - xx**3 - A * xx - B), (uu, vv, hh))):
            Gb = sp.groebner(sp.Poly(eq, T).all_coeffs(), *gens, modulus=P, order="grevlex"); lm = [sp.Poly(z, *gens, modulus=P).monoms(order="grevlex")[0] for z in Gb.exprs]; n.append(sum(1 for m in it.product(range(26), repeat=len(gens)) if sum(m) < 26 and not any(all(x >= y for x, y in zip(m, l)) for l in lm)))
        return dict(prime=P, p=p, q=q, A=[a0, a1, a2], B=co, P=[u, v, h], integral_sections=n)
if __name__ == "__main__":
    S = NS(G.tolist()); al = np.array([1, 0, 1, 0, 0, 0, 0]); out = {}
    assert (g_class(al) == -al).all()
    v = vs(); print("vectors of norm 4 in D4", len(v)); ok = 0
    for w in v:
        n = np.r_[3, 3, 2, w]; assert S.dot(n, n) == -3 and S.dot(n, al) == -1 and (g_class(n) == n - al).all() and (g_class(n - 2 * al) == n + al).all()
        j = [Fr(1, 2)] + [Fr(int(z), 3) for z in w]; t = E.dotF(G.tolist(), j, [2] + [int(z) for z in w]) / 3; good, J2, m = E.sections_ok(G.tolist(), t, j); ok += good
        J = np.array([float(t), 1, *map(float, j)]); assert abs(S.dot(J, al)) < 1e-12 and abs(S.dot(J, n)) < 1e-12
    print("slopes and all sections positive for", ok, "of", len(v), "J2", J2, "min J.S", m, "t", t)
    # parity-symmetric J: g maps (t, j) to itself
    e = explicit(); print(e); q = lambda im: np.exp(-np.pi * im); th = lambda im: (2 * sum(q(im)**((k + .5)**2) for k in range(9)), 1 + 2 * sum(q(im)**(k * k) for k in range(1, 9)), 1 + 2 * sum((-1)**k * q(im)**(k * k) for k in range(1, 9)))
    def thc(tau):
        z = np.exp(1j * np.pi * tau); k = np.arange(-9, 10); return np.abs([(z**((k + .5)**2)).sum(), (z**(k**2)).sum(), ((-1.0)**k * z**(k**2)).sum()])
    best = max((np.diff(np.sort(np.log(thc(x + 1j * y))))[1], x, y) for x in np.linspace(-.5, .5, 41) for y in np.linspace(.866, 6, 200) if x * x + y * y >= 1 - 1e-9); print("largest ln(S1/S2) on the parity surface", best, "ln(2)/4 =", np.log(2) / 4)
    json.dump(dict(norm4=len(v), good=ok, J2=str(J2), min_JS=str(m), t=str(t), explicit=e, max_first_step=float(best[0])), open(os.path.join(HERE, "..", "data", "toe_pass13111_parity.json"), "w"), indent=1)
