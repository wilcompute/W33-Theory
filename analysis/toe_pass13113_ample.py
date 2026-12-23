"""Pass 13113: J = O + 10/9 F + p/2 + (q+r)/3 is ample on a very general surface with three sections P,Q,R of height 2, mutually orthogonal (E6 model of Pass 13110).
1. J^2 = 5/18, so J.C > 0 for irreducible C with b = C.F >= 4 (C^2 >= -b).  2. b = 1: checked.  3. b = 3: C.S >= 0 for all sections forces min |c+3s|^2 >= 9 - C^2 >= 10 when C^2 < 0; the maximum over L/3L is 6.  4. b = 2, C^2 = -2: min |c+2s|^2 >= 6 leaves one class
C = 2F + 2O + p+q+r up to translation.  Its members (all flat twists M) are functions a0 + a1 x + a2 y + a3 x^2 + a4 xy vanishing on -P,-Q,-R: a linear system, shown to have no solution for every M over the closure of F_43.
5. NS is exactly <F,O>+(-3A1) for a very general member: the period map is immersive because the modulus of the fibre at the zero of the two-form varies to first order."""
import itertools as it, json, os
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from sympy.polys.matrices import DomainMatrix
import toe_pass13110_exact as E
HERE = os.path.dirname(os.path.abspath(__file__)); T = sp.Symbol("t")
def coset_max(G, b, R=None):
    """max over L/bL of the minimal norm in the coset"""
    G = np.array(G); r = len(G); out = {}
    S = np.array(list(it.product(range(-2, 3), repeat=r))) * b
    for c in it.product(range(b), repeat=r): v = S + np.array(c); out[c] = int(np.einsum("ai,ij,aj->a", v, G, v).min())
    return out
def data(): return [z for z in json.load(open(os.path.join(HERE, "..", "data", "toe_pass13110_explicit.json"))) if z["prime"] == 43][0]
def system(d, trivial=False):
    """rows: f(-P_i) in H0(4b+m), basis 1, X, Y, X^2, u with u = (Y+my)/(X-mx); entries are pairs (c0, c1) = c0(t) + c1(t) my, t = mx"""
    P, p = d["prime"], d["p"]; f = T**3 + p * T + d["q"]; red = lambda e: sp.Poly(e, T, modulus=P)
    Z = (sp.Integer(0),) * 2
    def mul(a, b): return (sp.expand(a[0] * b[0] + a[1] * b[1] * f), sp.expand(a[0] * b[1] + a[1] * b[0]))
    def add(a, b): return (a[0] + b[0], a[1] + b[1])
    if trivial: mons = {"1": (0, 0), "X": (1, 0), "Y": (0, 1), "X2": (2, 0), "XY": (1, 1)}; bas = {0: ["1"], 1: ["1"], 2: ["1", "X"], 3: ["1", "X", "Y"], 5: ["1", "X", "Y", "X2", "XY"]}
    else: bas = {1: ["1"], 2: ["1", "u"], 3: ["1", "X", "u"], 5: ["1", "X", "Y", "X2", "u"]}
    # multiplication by X^i Y^j of a basis element, result {key: pair}, keys X^i Y^j or u
    def tX(v):
        o = {}
        for k, c in v.items():
            if k == "u": o["u"] = add(o.get("u", Z), mul(c, (T, 0))); o[(0, 1)] = add(o.get((0, 1), Z), c); o[(0, 0)] = add(o.get((0, 0), Z), mul(c, (0, 1)))
            else: q = (k[0] + 1, k[1]); o[q] = add(o.get(q, Z), c)
        return o
    def tY(v):
        o = {}
        for k, c in v.items():
            if k == "u":
                for q, w in (((2, 0), (1, 0)), ((1, 0), (T, 0)), ((0, 0), (T**2 + p, 0)), ("u", (0, 1))): o[q] = add(o.get(q, Z), mul(c, w))
            elif k[1] == 0: q = (k[0], 1); o[q] = add(o.get(q, Z), c)
            else:
                for i, w in ((3, 1), (1, p), (0, d["q"])): q = (k[0] + i, 0); o[q] = add(o.get(q, Z), (c[0] * w, c[1] * w))
        return o
    def times(v, g):          # g = {(i,j): int}
        o = {}
        for (i, j), c in g.items():
            z = v
            for _ in range(i): z = tX(z)
            for _ in range(j): z = tY(z)
            for k, w in z.items(): o[k] = add(o.get(k, Z), (c * w[0], c * w[1]))
        return o
    def pm(a, b):
        o = {}
        for (i, j), c in a.items():
            for (k, l), e in b.items():
                if j + l < 2: o[(i + k, j + l)] = (o.get((i + k, j + l), 0) + c * e) % P
                else:
                    for s, w in ((3, 1), (1, p), (0, d["q"])): o[(i + k + s, 0)] = (o.get((i + k + s, 0), 0) + c * e * w) % P
        return o
    name = {"1": (0, 0), "X": (1, 0), "Y": (0, 1), "X2": (2, 0), "XY": (1, 1), "u": "u"}; rows = []; tgt = [name[k] for k in bas[5]]; cols = [(w, k) for w in ((5, 3, 2, 1, 0) if trivial else (5, 3, 2, 1)) for k in bas[w]]
    for x, y in d["sections"]:
        x = {(0, 0): x[0], (1, 0): x[1]}; y = {(0, 0): -y[0] % P, (1, 0): -y[1] % P, (0, 1): -y[2] % P}; fn = {5: {(0, 0): 1}, 3: x, 2: y, 1: pm(x, x), 0: pm(x, y)}
        im = [times({name[k]: (sp.Integer(1), sp.Integer(0))}, fn[w]) for w, k in cols]
        for m in im: assert all(k in tgt or all(red(sp.expand(z)).is_zero for z in c) for k, c in m.items())
        rows += [[m.get(t, Z) for m in im] for t in tgt]
    return P, f, rows
def no_solution(d, seed=0):
    P, f, R = system(d, True); K = sp.GF(P); M = DomainMatrix([[K(int(sp.expand(z[0]))) for z in r] for r in R], (len(R), len(R[0])), K); full0 = M.rank() == len(R[0])
    P, f, R = system(d); n, m = len(R), len(R[0]); D = sp.GF(P)[T]; c = lambda e: D.from_sympy(sp.expand(e)); B = [[None] * (2 * m) for _ in range(2 * n)]
    for i in range(n):                     # my -> companion matrix of my^2 = f(mx)
        for j in range(m):
            a, b = R[i][j]; B[2 * i][2 * j], B[2 * i][2 * j + 1], B[2 * i + 1][2 * j], B[2 * i + 1][2 * j + 1] = c(a), c(b * f), c(b), c(a)
    B = DomainMatrix(B, (2 * n, 2 * m), D); r = np.random.default_rng(seed); g = None; deg = []
    for _ in range(4):
        C = DomainMatrix([[D(int(z)) for z in row] for row in r.integers(0, P, (2 * m, 2 * n))], (2 * m, 2 * n), D); q = sp.Poly(D.to_sympy((C * B).charpoly()[-1]), T, modulus=P); deg.append(q.degree()); g = q if g is None else sp.gcd(g, q)
        if g.degree() == 0: break
    return full0, deg, g.degree()
def immersive(d): P = d["prime"]; return (3 * d["B"][3] * d["A"][3] - 2 * d["A"][2] * d["B"][5]) % P != 0
if __name__ == "__main__":
    G = E.LAT["3A1"]; J = (Fr(10, 9), [Fr(1, 2), Fr(1, 3), Fr(1, 3)]); print("sections", E.sections_ok(G, *J)); c2, c3 = coset_max(G, 2), coset_max(G, 3); print("b=2: classes with min norm >= 6:", [k for k, v in c2.items() if v >= 6], "b=3 largest minimal norm", max(c3.values()), "(needed 10)")
    d = data(); im = immersive(d); print("immersive", im, flush=True); full0, deg, g = no_solution(d); print("trivial twist: full rank", full0, "| determinants of degree", deg, "gcd degree", g)
    json.dump(dict(b2=[k for k, v in c2.items() if v >= 6], b3=max(c3.values()), immersive=im, trivial=full0, degrees=deg, gcd=g), open(os.path.join(HERE, "..", "data", "toe_pass13113_ample.json"), "w"), indent=1)
