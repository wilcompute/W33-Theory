import json, os, sys
from fractions import Fraction as Fr
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import numpy as np
import toe_pass13110_exact as E, toe_pass13111_parity as M
from toe_pass13110_surface import NS
S = NS(M.G.tolist()); AL = np.array([1, 0, 1, 0, 0, 0, 0])


def test_parity_is_an_isometry_and_an_involution():
    r = np.random.default_rng(0)
    for _ in range(50):
        a, b = r.integers(-4, 5, (2, 7)); assert S.dot(a, b) == S.dot(M.g_class(a), M.g_class(b)) and (M.g_class(M.g_class(a)) == a).all()
    assert (M.g_class(np.array([0, 1, 0, 0, 0, 0, 0])) == np.array([1, 1, 1, 0, 0, 0, 0])).all()          # O -> P


def test_exchange_and_slopes():
    V = M.vs(); assert len(V) == 24
    for v in V:
        n = np.r_[3, 3, 2, v]; assert (M.g_class(n) == n - AL).all() and (M.g_class(n + AL) == n - 2 * AL).all()
        j = [Fr(1, 2)] + [Fr(int(z), 3) for z in v]; assert E.sections_ok(M.G.tolist(), Fr(10, 9), j) == (True, Fr(5, 18), Fr(1, 9))
        J = np.array([10 / 9, 1, *map(float, j)]); assert np.allclose(M.g_class(J), J) and abs(S.dot(J, n)) < 1e-9 and abs(S.dot(J, AL)) < 1e-9


def test_index_with_field_on():
    n = np.r_[3, 3, 2, M.vs()[0]]; net = lambda c: S.count(c)[0] - S.count(c)[1]
    assert [int(net(c)) for c in (n, n - AL, n - 2 * AL, n + AL, 2 * AL, AL)] == [3, 3, 3, 3, 0, 0]


def test_explicit_and_theta():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13111_parity.json"))); assert d["explicit"]["integral_sections"] == [24, 2] and d["max_first_step"] <= np.log(2) / 4 + 1e-9
