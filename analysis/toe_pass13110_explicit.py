"""Pass 13110: an explicit elliptic surface y^2 = x^3 + A x + B over the torus Y^2 = X^3 + pX + q (mod a prime) with three integral sections P, Q, R that pairwise meet once, so <P,Q> = 1 - P.Q = 0 and the lattice contains 3A1.
Checked: 12 distinct zeros of the discriminant (all fibres nodal, irreducible); the scheme of ALL integral sections over the algebraic closure (Groebner basis) has length exactly 6 = {+-P, +-Q, +-R}; the solution is a smooth point of the
incidence scheme, so it lifts to characteristic zero; the three zeros of y_P, where the up-type partners sit."""
import itertools as it, json, os, random, sys
import numpy as np, sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
# elements of H0(n b): (f, g) meaning f(X) + g(X) Y, coefficient lists mod P
def padd(a, b, P, s=1):
    n = max(len(a), len(b)); return [((a[i] if i < len(a) else 0) + s * (b[i] if i < len(b) else 0)) % P for i in range(n)]
def pmul(a, b, P):
    if not a or not b: return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for k, y in enumerate(b): r[i + k] = (r[i + k] + x * y) % P
    return r
class Ring:
    def __init__(s, P, p, q): s.P = P; s.f = [q, p, 0, 1]
    def mul(s, u, v): return (padd(pmul(u[0], v[0], s.P), pmul(pmul(u[1], v[1], s.P), s.f, s.P), s.P), padd(pmul(u[0], v[1], s.P), pmul(u[1], v[0], s.P), s.P))
    def add(s, u, v, c=1): return (padd(u[0], v[0], s.P, c), padd(u[1], v[1], s.P, c))
    def sc(s, c, u): return ([c * z % s.P for z in u[0]], [c * z % s.P for z in u[1]])
def vec(u, n0, n1): return tuple((u[0] + [0] * 9)[:n0]) + tuple((u[1] + [0] * 9)[:n1])
def find(P, seed, tries=4000):
    rng = random.Random(seed); inv = lambda z: pow(z % P, -1, P)
    for _ in range(tries):
        p, q = rng.randrange(P), rng.randrange(P)
        if (4 * p ** 3 + 27 * q ** 2) % P == 0: continue
        R = Ring(P, p, q); xi, ze = rng.randrange(P), rng.randrange(1, P)
        if (ze * ze - (xi ** 3 + p * xi + q)) % P: continue
        c, h1, h2, u1, v1, s1, s2 = [rng.randrange(P) for _ in range(7)]
        if not c or not h1: continue
        x1 = ([u1, v1], []); x2 = ([(u1 + c * xi) % P, (v1 - c) % P], []); y1 = ([(h2 * ze - s1 * xi) % P, s1], [h1]); y2 = ([(h1 * ze - s2 * xi) % P, s2], [h2])
        # y1^2 - y2^2 divisible by x1 - x2 = c (X - xi)
        d = R.add(R.mul(y1, y1), R.mul(y2, y2), -1); out = []
        for part in d:
            z = part[::-1]; qn = []; r = 0
            for co in z: r = (r * xi + co) % P; qn.append(r)
            if qn and qn[-1]: break
            out.append([w * inv(c) % P for w in qn[:-1][::-1]])
        if len(out) < 2: continue
        S = R.add(R.add(R.mul(x1, x1), R.mul(x1, x2)), R.mul(x2, x2)); A = R.add(tuple(out), S, -1); B = R.add(R.add(R.mul(y1, y1), R.mul(x1, R.mul(x1, x1)), -1), R.mul(A, x1), -1)
        if any(A[0][3:]) or any(A[1][1:]) or any(B[0][4:]) or any(B[1][2:]): continue
        pts = [(x1, y1), (x2, y2)]
        for u, v in it.product(range(P), repeat=2):
            x = ([u, v], []); t = R.add(R.add(R.mul(x, R.mul(x, x)), R.mul(A, x)), B); co = vec(t, 4, 2)       # 1, X, X^2, X^3, Y, XY ; y = a + bX + hY
            h2_ = co[3]
            for h in ([z for z in range(P) if z * z % P == h2_]):
                if h: a, b = co[4] * inv(2 * h) % P, co[5] * inv(2 * h) % P; ab = [(a, b)]
                else: ab = [(a, b) for a in range(P) if a * a % P == co[0] for b in range(P) if b * b % P == co[2]] if co[4] == co[5] == 0 else []
                for a, b in ab:
                    y = ([a, b], [h])
                    if vec(R.mul(y, y), 4, 2) == co: pts.append((x, y))
        key = lambda s: (vec(s[0], 2, 0), vec(s[1], 2, 1)); allp = {key(s): s for s in pts}
        if len(allp) != 6: continue
        reps = []
        for k in allp:
            if (k[0], tuple(-z % P for z in k[1])) not in reps: reps.append(k)
        if len(reps) != 3: continue
        yield P, p, q, A, B, reps
def meet(P, p, q, a, b):
    """number of common points of two integral sections (away from X = infinity, where two sections with different leading data differ)"""
    d = [(a[0][i] - b[0][i]) % P for i in range(2)]
    if not d[1]: return None
    xi = -d[0] * pow(d[1], -1, P) % P; f = (xi ** 3 + p * xi + q) % P; e = [(a[1][i] - b[1][i]) % P for i in range(3)]; g = (e[0] + e[1] * xi) % P       # g + e2 Y = 0 at Y^2 = f
    if e[2] == 0: return 2 if g == 0 else 0
    return 1 if (g * g - e[2] ** 2 * f) % P == 0 else 0
def analyse(P, p, q, A, B, reps):
    X, u, v, a, b, h = sp.symbols("X u v a b h"); Al, Bl = vec(A, 3, 1), vec(B, 4, 2); f = X ** 3 + p * X + q
    D0 = lambda F, G: sp.Poly(F ** 2 - f * G ** 2, X, modulus=P)
    A0, A1, B0, B1 = sum(Al[i] * X ** i for i in range(3)), Al[3], sum(Bl[i] * X ** i for i in range(4)), Bl[4] + Bl[5] * X
    c0, c1 = sp.expand(A0 ** 3 + 3 * A0 * A1 ** 2 * f), sp.expand(3 * A0 ** 2 * A1 + A1 ** 3 * f); d0, d1 = sp.expand(B0 ** 2 + B1 ** 2 * f), sp.expand(2 * B0 * B1); N = D0(4 * c0 + 27 * d0, 4 * c1 + 27 * d1)
    good = N.degree() == 12 and sp.gcd(N, N.diff()).degree() == 0          # norm of Delta squarefree of degree 12: twelve distinct simple zeros on B
    xx = u + v * X; E = sp.Poly(sp.expand((a + b * X) ** 2 + h ** 2 * f - xx ** 3 - A0 * xx - B0), X).all_coeffs() + [2 * h * a - A1 * u - Bl[4], 2 * h * b - A1 * v - Bl[5]]
    Gb = sp.groebner(E, u, v, a, b, h, modulus=P, order="grevlex"); lm = [sp.Poly(g, u, v, a, b, h, modulus=P).monoms(order="grevlex")[0] for g in Gb.exprs]
    std = [m for m in it.product(range(8), repeat=5) if sum(m) < 9 and not any(all(x >= y for x, y in zip(m, l)) for l in lm)]
    return good, len(std)
def smooth(P, p, q, A, B, reps):
    """rank of the Jacobian of 18 equations y_i^2 - x_i^3 - A x_i - B = 0 in the 15 + 4 + 6 unknowns (torus fixed); full rank 18 = smooth, dimension 7; minus the scaling gives 6, plus the torus modulus 7 = 10 - 3"""
    R = Ring(P, p, q); rows = []
    mon = lambda n0, n1: [([0] * i + [1], []) for i in range(n0)] + [([], [0] * i + [1]) for i in range(n1)]
    J = [[0] * 25 for _ in range(18)]
    for s, k in enumerate(reps):
        x, y = (list(k[0]), []), (list(k[1][:2]), [k[1][2]]); dx = R.sc(-1, R.add(R.sc(3, R.mul(x, x)), A))
        cols = [(5 * s + i, R.mul(dx, m)) for i, m in enumerate(mon(2, 0))] + [(5 * s + 2 + i, R.mul(R.sc(2, y), m)) for i, m in enumerate(mon(2, 1))] + [(15 + i, R.sc(-1, R.mul(x, m))) for i, m in enumerate(mon(3, 1))] + [(19 + i, R.sc(-1, m)) for i, m in enumerate(mon(4, 2))]
        for c, w in cols:
            for r, z in enumerate(vec(w, 4, 2)): J[6 * s + r][c] = z
    from sympy.polys.matrices import DomainMatrix
    return DomainMatrix([[sp.GF(P)(z) for z in r] for r in J], (18, 25), sp.GF(P)).rank()
if __name__ == "__main__":
    out = []
    for P in (23, 31, 43):
        for sol in find(P, 7 * P):
            m = [meet(P, sol[1], sol[2], sol[5][i], sol[5][k]) for i, k in ((0, 1), (0, 2), (1, 2))]
            if m != [1, 1, 1]: continue
            good, n = analyse(*sol); rk = smooth(*sol); print("prime", P, "torus p,q", sol[1:3], "A(1,X,X2|Y)", vec(sol[3], 3, 1), "B(1,X,X2,X3|Y,XY)", vec(sol[4], 4, 2), "sections", sol[5], "meets", m, "| 12 nodal fibres", good, "| integral sections over closure", n, "| Jacobian rank", rk, "/18", flush=True)
            if good and n == 6 and rk == 18: out.append(dict(prime=P, p=sol[1], q=sol[2], A=vec(sol[3], 3, 1), B=vec(sol[4], 4, 2), sections=sol[5], meets=m, integral_sections=n, jacobian_rank=rk)); break
    json.dump(out, open(os.path.join(HERE, "..", "data", "toe_pass13110_explicit.json"), "w"), indent=1)
