import json
import math
import sys
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / "analysis"))
D = R / "data"


def load(n):
    return json.load(open(D / f"toe_pass13151_{n}.json"))


def test_every_round_list_rests_and_rule_has_no_growth():
    from toe_pass13151_rule import World, sphere

    X, T = sphere(40, 7)
    w = World(T, 40)
    i, j = w.E.T
    l = 2 * np.arcsin(np.linalg.norm(X[i] - X[j], axis=1) / 2)
    assert abs(w.gap(l)).max() < 1e-10
    H = w.second(l)
    assert abs(H - H.T).max() < 1e-7
    # finite difference of the gap
    d = np.zeros(w.m)
    d[3] = 1e-6
    assert np.allclose((w.gap(l + d) - w.gap(l - d)) / 2e-6, H[:, 3], atol=1e-4 * abs(H).max())
    for n, s in ((120, 1), (100, 2), (150, 5)):
        f = D / f"toe_pass13151_rule_{n}_{s}_0.0.json"
        q = json.load(open(f))
        assert q["S_flat"] == 3 * n - 6 and q["S_up"] == n - 5
        assert q["rule"][0]["up"] == n - 5 and all(r["up"] == 0 for r in q["rule"][1:4])


def test_settle():
    q = load("settle_120_1_0.08")["runs"]
    assert q[0]["start"] > 0.1 and q[0]["end"] < 1e-10
    assert all(r["end"] is None or r["end"] > 1e-3 for r in q[1:])


def test_matter():
    for n in ("150_1", "200_2"):
        q = load("matter_" + n)
        assert q["rule_up"] == 0 and q["end"][1] < 1e-10 and q["end"][2] < 1e-10 and q["deepest_at_matter"]


def test_curved_blocks():
    q = load("curved_120_1_0.1_28_-0.05")
    assert q["blocks_are_spacetime"] and q["waves"] == q["two_per_text"] == 720 - 480 + 10
    r = [x for x in q["rings"] if x[0] < 1.8]
    assert all(max(abs(g[0]) for g in x[2:]) < 1 for x in r)
    lim = math.acosh(math.sqrt(2 / (1 - math.cos(math.pi / 5))))
    first = next(x[0] for x in q["rings"] if x[1] > 1e6)
    assert lim < first < lim + 0.11
    q = load("curved_60_1_0.02_31_0.5")
    assert max(x[1] for x in q["growth"]) < 12


def test_yardstick():
    a = [load(f"missing_thrown_{s}_0.15")["rows"][-1]["slope"] for s in range(1, 9)]
    y = load("area_0.15_900")["rows"][0]["slope"]
    e = np.std(a, ddof=1) / 8**0.5
    assert abs(np.mean(a) - y) < 2 * e and e < 0.03


def test_ball_formula():
    # surface at fixed content on a round world of any dimension: 1 - R r^2 / (2 D (D + 2)), R = D (D - 1)
    from scipy.integrate import quad

    for d in (3, 4, 5):
        x = 0.05
        v = quad(lambda t: math.sin(t) ** (d - 1), 0, x)[0]
        r = (d * v) ** (1 / d)
        c = (1 - (math.sin(x) / r) ** (d - 1)) / r**2
        assert abs(c / (d * (d - 1) / (2 * d * (d + 2))) - 1) < 3e-3


def test_four_and_birth():
    for s in (1, 2):
        r = load(f"four_4000_{s}")["rows"]
        a = [x for x in r if x["texts"] >= 480]
        assert max(x["per_true"] for x in a) / min(x["per_true"] for x in a) < 1.012
        assert a[0]["per_flat"] / a[-1]["per_flat"] > 1.5
    for s in (2, 3, 4):
        r = load(f"birth_100_{s}_5")["rows"][-1]
        assert r["texts"] == 100 and r["rest"] < 1e-9 and r["places_fit"] < 1e-6 and r["most"] <= 18
