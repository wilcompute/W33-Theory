import json, math, os, sys
from fractions import Fraction as Fr
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import numpy as np, sympy as sp
import toe_pass13110_exact as E, toe_pass13113_ample as M, toe_pass13113_oscillator as O
D = M.data()


def test_lattice_part():
    G = E.LAT["3A1"]; j = [Fr(1, 2), Fr(1, 3), Fr(1, 3)]; assert E.sections_ok(G, Fr(10, 9), j) == (True, Fr(5, 18), Fr(1, 9)) and 4 * Fr(5, 18) > 1
    assert E.dotF(G, j, [1, 0, 0]) == 1 and Fr(10, 9) * 3 == E.dotF(G, j, [2, 1, 1])          # slope zero for alpha and n
    assert [k for k, v in M.coset_max(G, 2).items() if v >= 6] == [(1, 1, 1)] and max(M.coset_max(G, 3).values()) == 6


def test_no_bisection_and_controls():
    full, deg, g = M.no_solution(D); assert full and g == 0 and max(deg) > 0
    d2 = dict(D); d2["sections"] = D["sections"][:2]; f2, _, g2 = M.no_solution(d2); assert not f2 and g2 != 0          # must have solutions
    assert M.immersive(D)


def test_rows_by_direct_evaluation():
    P, f, R = M.system(D); r = np.random.default_rng(1); pts = [(X, Y) for X in range(P) for Y in range(P) if (Y * Y - X**3 - D["p"] * X - D["q"]) % P == 0]; ev = lambda c, m: (int(sp.Poly(c[0], M.T, modulus=P).eval(m[0])) + int(sp.Poly(c[1], M.T, modulus=P).eval(m[0])) * m[1]) % P; n = 0
    while n < 9:
        m, b = pts[r.integers(len(pts))], pts[r.integers(len(pts))]
        if m[0] == b[0]: continue
        X, Y = b; u = (Y + m[1]) * pow(X - m[0], -1, P) % P; B = {1: [1], 2: [1, u], 3: [1, X, u], 5: [1, X, Y, X * X, u]}; c = [int(z) for z in r.integers(0, P, 11)]
        for i, (x, y) in enumerate(D["sections"]):
            xv = (x[0] + x[1] * X) % P; yv = -(y[0] + y[1] * X + y[2] * Y) % P; w = {5: 1, 3: xv, 2: yv, 1: xv * xv}; val = sum(cc * g for cc, g in zip(c, [g * w[k] for k in (5, 3, 2, 1) for g in B[k]]))
            assert (val - sum(g * sum(c[j] * ev(R[5 * i + t][j], m) for j in range(11)) for t, g in enumerate(B[5]))) % P == 0; n += 1


def test_equal_steps():
    r = np.random.default_rng(2)
    for _ in range(10):
        al = 1e-3; be, ga = al * (r.normal(size=2) + 1j * r.normal(size=2)); s = np.log(np.linalg.svd(O.fock(al, be, ga), compute_uv=False)); assert abs(s[0] - s[1] + math.log(al)) < 1e-4 and abs(s[1] - s[2] + math.log(al)) < 1e-4
    assert abs(O.ratio(.31 + .77j, 1j, 40)[0] - 1) < 1e-9 and O.ratio(0j, 1j, 3)[0] < 1e-9 or O.ratio(.5 + .5j, 1j, 3)[0] < 1e-9


def test_bits():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13113_bits.json"))); assert np.allclose(d["ratio"], 1, atol=.02) and all(14 < z["sm"] - z["model"] < 19 and z["model_2pi"] < z["model"] for z in d["rows"])
