"""Pass 13150: quick checks."""

import json
import pathlib

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13150_{n}.json"))


def test_balance_gives_einstein():
    import sympy as sp

    r, R, eta, rho, x = sp.symbols("r R eta rho x", positive=True)
    # sphere of radius sqrt(6/R): surface at fixed volume to first order
    a = sp.sqrt(6 / R)
    c = sp.symbols("c")
    V = 4 * sp.pi * a**3 * (x**3 / 3 - x**5 / 15)  # integral of sin^2, x = angle
    A = 4 * sp.pi * a**2 * (x**2 - x**4 / 3)
    s = r / a * (1 + c * r**2 * R)
    first = sp.series(sp.expand((V.subs(x, s) - 4 * sp.pi * r**3 / 3)), r, 0, 6).removeO()
    c0 = sp.solve(sp.simplify(first / r**5), c)[0]
    d = sp.simplify(sp.series(sp.expand(A.subs(x, s).subs(c, c0)), r, 0, 5).removeO() - 4 * sp.pi * r**2)
    assert sp.simplify(d + 4 * sp.pi * r**4 * R / 30) == 0
    dome = 2 * sp.pi * rho * sp.integrate(4 * sp.pi * x**2 * (r**2 - x**2) / (2 * r), (x, 0, r))
    sol = sp.solve(eta * d + dome, R)[0]
    assert sp.simplify(sol - 16 * sp.pi * rho / (4 * eta)) == 0


def test_bumpy_lists():
    v = [data(f"sum_{s}_0.15")["rows"][-1]["slope"] for s in (1, 2, 3, 4)]
    assert 1.05 < min(v) and max(v) < 1.2
    assert all(0.94 < r["slope"] < 0.98 for r in data("smooth_0.15")["rows"])


def test_greed_crumples():
    for s in (1, 2):
        q = data(f"greed_1_{s}")
        assert q["rows"][-1]["longest"] <= 4 and q["rows"][-1]["most_partners"] > 90
        assert data(f"greed_-1_{s}")["rows"][-1]["longest"] >= 7


def test_round_blocks_fail():
    q = data("round_600_0_0.2")
    assert q["law"] < 1e-12 and len(q["growing"]) == 690 and q["solutions"] == 1440
    assert data("round_40_1_0.2")["law"] > 1e-3


def test_edge_is_warm():
    q = data("glow")["rows"][0]
    assert 0.9 < q["still"] < q["moving"] < 1


def test_growth_ends_without_births():
    for w in ("matter and push", "push only"):
        q = [r for r in data("grow")["rows"] if r["world"] == w and r["size"] >= 1.5]
        assert q[0]["speed"] and q[-1]["speed"] is None
        assert all(abs(r["speed"] / r["smooth"] - 1) < 0.17 for r in q if r["speed"])


def test_flat_and_even_beats_entanglement():
    for s in (1, 2):
        q = {r["name"]: r["error"] for r in data(f"both_{s}")["rows"]}
        assert q["flat near equal"] < q["flat near steps"] < q["flat near entanglement"] < 0.15
