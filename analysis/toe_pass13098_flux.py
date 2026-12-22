"""Known construction: Font and Ibanez, arXiv:0811.2157, Eqs. (4.2)-(4.5), who treat the three pairs as exotics.
Pass 13098: B-L flux on a del Pezzo surface as the source of three up-type partners.
Bundle M carries the (3,2,2) of the 45; the up-type partner (3,1,1)_{4/3} carries M^2.  No net chirality: D.K = 0, so D lies in the E_n root lattice.
h^1(D) = -chi(D) = -1 - D^2/2 when h^0(D) = h^0(K - D) = 0."""
import itertools, json, os, random
from fractions import Fraction as F
import sympy as sp
dot = lambda a, b: a[0] * b[0] - sum(x * y for x, y in zip(a[1:], b[1:]))
def lattice(n, hmax=3, m=3):
    K = (-3,) + (1,) * n
    for h in range(-hmax, hmax + 1):
        for e in itertools.product(range(-m, m + 1), repeat=n):
            D = (h,) + e
            if any(D) and dot(D, K) == 0: yield D
def h1(D, n): return -1 - F(dot(D, D), 2)
def table(n):
    out = {}
    for D in lattice(n):
        k = (int(h1(D, n)), int(h1(tuple(2 * x for x in D), n))); out[k] = out.get(k, 0) + 1
    return out
def modes(N1, d):
    """net zero modes on a rational curve with SO(10) index N1 and M-degree d; negative = conjugate field"""
    return dict(qL=N1 + F(d, 2), qR=N1 - F(d, 2), lL=N1 - F(3 * d, 2), lR=N1 + F(3 * d, 2))
def curves(dmax=6, n=2):
    """smooth rational classes h H - m1 E1 - m2 E2 (irreducible members exist for h > m1 + m2 or the listed small cases) and their degree against E1 - E2"""
    return [(h, a, b, a - b) for h in range(1, dmax + 1) for a in range(h) for b in range(h) if a + b <= h and (h - 1) * (h - 2) == a * (a - 1) + b * (b - 1)]
def coupling(seed=0):
    """Sigma1 = 4H - 3 E1 (quartic with a triple point p1), M|Sigma1 of degree -3 for the partner: H^1(O(-6)) = (quartics)^*.
    U modes = annihilator of the pencil of lines through p2.  Rank of q_a (3) x U_I (3) for one Higgs mode h, and for all"""
    r = random.Random(seed); s, t = sp.symbols("s t"); R = lambda k: sum(r.randint(-9, 9) * s**i * t**(k - i) for i in range(k + 1))
    c, q4 = R(3), R(4); X, Y, Z = s * c, t * c, q4; p2 = [r.randint(1, 9) for _ in range(3)]
    N = sp.Matrix([p2]).nullspace(); lines = [sp.Poly(sp.expand(v[0] * X + v[1] * Y + v[2] * Z), s, t) for v in N]; co = lambda p: [p.coeff_monomial(s**i * t**(4 - i)) for i in range(5)]
    U = sp.Matrix([co(l) for l in lines]).nullspace(); mon = [s**i * t**(2 - i) for i in range(3)]
    M = lambda h: sp.Matrix(3, 3, lambda a, I: (sp.Matrix([co(sp.Poly(sp.expand(mon[a] * h), s, t))]) * U[I])[0])
    good = M(R(2)); l = sp.Poly(lines[0] + 2 * lines[1]); return dict(n_U=len(U), rank=good.rank())
if __name__ == "__main__":
    out = {}
    for n in (2, 3, 4, 5): t = table(n); out["dP%d" % n] = {"X=%d,U=%d" % k: v for k, v in sorted(t.items())[:4]}; print("dP%d" % n, "(h1 of (3,2,2), h1 of U): number of classes", dict(sorted(t.items())[:4]))
    print("rational classes (h, m1, m2, degree):", curves())
    for d in (0, 1, 3): print("curve 1, N1 = 3/2, d =", d, {k: str(v) for k, v in modes(F(3, 2), d).items()}, "| curve 2", {k: str(v) for k, v in modes(F(3, 2), -d).items()})
    out["coupling"] = [coupling(k) for k in range(5)]; print(out["coupling"])
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13098_flux.json"), "w"), indent=1)
