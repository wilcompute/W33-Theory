"""Pass 13160: wrong mass on steep fronts, slope limit, balanced grains, fixed weights, two places, star, count"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
P = lambda n: os.path.join(ROOT, "data", f"toe_pass13160{n}.json")
D = lambda n: json.load(open(P(n)))


def test_wrong_mass_on_steep_front():
    import toe_pass13160_runaway as R

    s, e, st, where = R.law(P("_list"), 0.0)
    assert np.ptp(s) < 1e-4 and e.real.max() < 0.01
    s, e, st, where = R.law(P("_list"), 0.8)
    assert (s < 0).sum() == 1 and e.real.max() > 20 and set(where) == set(max(st, key=st.get))
    for r in D("_runaway"):
        assert (r["growth"] > 1) == (r["wrong_mass"] > 0)
        assert r["wrong_mass"] == 0 or r["steepest"] > 0.7


def test_mass_check_from_list_only():
    import toe_pass13160_level as V
    import toe_pass13160_runaway as R

    for flat, good in ((0.2, True), (0.4, False)):
        g, F, d = R.load(P("_list"), flat)
        s = V.masses(g.Y, g.T, g.t, g)
        assert (s[0] > 0) == good


def test_only_free_fall():
    for n in ("60_1_0.5", "60_3_0.3"):
        q = D("_moving_" + n)
        assert max(q["free fall"]) < 1e-10 and q["moved"] > 0.02
        for k in ("slows down", "bent sideways", "rest instead"):
            assert q[k][0] < 1e-9 and q[k][-1] > 4e-4


def test_no_lone_grain():
    from toe_pass13151_rule import sphere
    from toe_pass13160_balance import rules

    Y, T = sphere(80, 5)
    E, l, H, flat = rules(Y, np.sort(T, 1))
    C = np.zeros((80, len(E)))
    C[E[:, 0], np.arange(len(E))] = C[E[:, 1], np.arange(len(E))] = np.tan(l / 2)
    R = C @ H @ C.T
    s = np.sort(abs(np.linalg.eigvalsh((R + R.T) / 2)))
    assert flat < 1e-10 and abs(R @ Y).max() < 1e-9 and s[3] < 1e-9 and s[4] > 0.1


def test_strength():
    s = [D(f"_balance_{n}_1")["strength_against_Einstein"] for n in (150, 300, 600)]
    assert 0.89 < s[0] < s[1] < s[2] < 1 and abs((1 - s[0]) / (1 - s[2]) - 4 ** (2 / 3)) < 0.3


def test_weights_stay():
    for n in ("60_1", "90_2"):
        q = D("_live_" + n)
        assert abs(q["strength_of_4d_rule_over_8piG"] - 1) < 2e-6
        assert max(r["leftover"] for r in q["true"]) < 1e-9 and max(r["largest_error"] for r in q["true"]) < 1e-6
        assert min(q[k][-1]["leftover"] for k in ("no grain in the law", "double", "wrong sign")) > 0.01
        assert q["weight + 1 per cent after two ticks"][-1]["leftover"] > 1e-6


def test_places():
    q = D("_places")
    for N, p, a, b, c, d in q["fringes_left"]:
        assert abs(a - b) < 1e-12 and abs(c - d) < 1e-12
    assert 1e-34 < q["one_photon"] < 2e-34 and abs(q["least_mass_in_Planck_masses"][0][1] - 0.5) < 1e-9


def test_star():
    from toe_pass13160_star import bright

    k = 16 * 2**0.5 * (2 * np.pi - 3 * np.arccos(1 / 3))
    assert abs(bright(np.full(5, 0.40172875755), 1.0)).max() < 1e-8
    s = np.full(5, 1e5)
    g = bright(s, 0.0)
    assert abs(-g.sum() / (bright(s, 1.0) - g).sum() / k - 1) < 1e-3
    w = [r[1] for r in D("_star")["load"]]
    assert all(np.diff(w) > 0) and max(w) < k


def test_count():
    q = D("_count")
    assert abs(q["scalar_other_program"] / q["scalar"][-1][1] - 1) < 0.03
    assert 0.219 < q["electron"][-1][1] < 0.222 and 4.6 < q["spacing"] < 4.9


def test_worlds_stay_quiet():
    r = [D(f"_0.8m_small_5_{s}_0.1_slow") for s in (1, 2, 3, 4)]
    assert all(q["why"] == "time over" and all(x["mean_all"] < 1.05 for x in q["rows"]) for q in r)
    assert [q["texts"] for q in r] == [32, 31, 30, 19]
    assert D("_0.7_small_5_1_0.1_slow")["why"] == "loud"  # the slope alone was not enough
