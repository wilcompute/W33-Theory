import json, os, sys
from fractions import Fraction as Fr
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import numpy as np, sympy as sp
import toe_pass13110_exact as E, toe_pass13110_explicit as X
from toe_pass13110_surface import NS
G = np.diag([2, 2, 2]); AL, N = np.array([1, 0, 1, 0, 0]), np.array([3, 3, 2, 1, 1]); S = NS(G.tolist())
D = lambda n: json.load(open(os.path.join(ROOT, "data", "toe_pass13110_%s.json" % n)))


def test_classes_and_counts():
    assert S.dot(AL, AL) == -2 and S.dot(AL, N) == -1 and S.dot(N, N) == S.dot(N - AL, N - AL) == -3 and S.dot(N - 2 * AL, N - 2 * AL) == S.dot(N + AL, N + AL) == -7
    assert [tuple(map(int, S.count(c))) for c in (N, N - AL, N - 2 * AL, N + AL, 2 * AL, AL)] == [(3, 0), (3, 0), (4, 1), (4, 1), (3, 3), (0, 0)]


def test_mode_types():
    # A-type h1(D) = -deg, phi-type h2(-D) = max(deg + 3, 0) for the rank-3 push-forward of degree chi(D)
    assert [(int(-S.chi(c)), int(max(S.chi(c) + 3, 0))) for c in (N, N - AL, N - 2 * AL, N + AL)] == [(2, 1), (2, 1), (4, 0), (4, 0)]


def test_slopes_exact():
    J = [Fr(86, 69), 1, Fr(1, 2), Fr(10, 23), Fr(10, 23)]; Q = S.Q.astype(int); dot = lambda a, b: sum(Fr(int(Q[i][k])) * a[i] * b[k] for i in range(5) for k in range(5))
    assert dot(J, AL.tolist()) == dot(J, N.tolist()) == 0 and dot(J, J) == Fr(751, 3174)
    ok, j2, m = E.sections_ok(G.tolist(), J[0], J[2:]); assert ok and j2 == Fr(751, 3174) and m == Fr(17, 69)
    nj = float(sum(2 * z * z for z in J[2:])) ** .5; assert (2 - nj) ** 2 > 1 - 751 / 3174          # any other section, |s|^2 >= 4, in any larger lattice
    assert not E.ample(G.tolist(), J[0], J[2:])[0]          # the crude multisection bound does not decide


def test_explicit_surface():
    d = [z for z in D("explicit") if z["prime"] == 43][0]; P, p, q = d["prime"], d["p"], d["q"]; A = (d["A"][:3], d["A"][3:]); B = (d["B"][:4], d["B"][4:]); reps = [tuple(map(tuple, s)) for s in d["sections"]]; R = X.Ring(P, p, q)
    for u, v in reps:
        x, y = (list(u), []), (list(v[:2]), [v[2]]); assert X.vec(R.mul(y, y), 4, 2) == X.vec(R.add(R.add(R.mul(x, R.mul(x, x)), R.mul(A, x)), B), 4, 2)
        t = sp.Symbol("t"); n = sp.Poly((v[0] + v[1] * t) ** 2 - v[2] ** 2 * (t**3 + p * t + q), t, modulus=P); assert n.degree() == 3 and sp.gcd(n, n.diff()).degree() == 0        # three distinct U fibres away from the zero of the two-form
    assert [X.meet(P, p, q, reps[i], reps[k]) for i, k in ((0, 1), (0, 2), (1, 2))] == [1, 1, 1] and X.analyse(P, p, q, A, B, reps) == (True, 6) and X.smooth(P, p, q, A, B, reps) == 18


def test_higgs_mass_obstruction():
    a, c = sp.symbols("a c"); assert sp.solve([c - 2 * a, c + a], [a, c]) == {a: 0, c: 0}


def test_other_items():
    assert all(min(z["singular"]) > .01 and z["residual"] < 1e-12 for z in D("points")) and len(D("points")) == 8
    m = D("monads2"); assert m["complete"] and m["anomaly"] == 7641 and all(z["end"] + z["mirrors"] > 0 for z in m["best"])
    assert sum(z["n1sq"] == -3 for z in D("surface")) == 29
