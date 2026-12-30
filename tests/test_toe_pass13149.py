"""Pass 13149: quick checks."""

import json
import pathlib

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13149_{n}.json"))


def test_blocks_two_waves_no_growth():
    for t in ("0.1", "0.25", "0.5"):
        for r in data(f"blocks_{t}"):
            assert (r["lengths"], r["pushes"], r["solutions"]) == (116, 32, 44)
            assert len(r["slow_waves"]) == 2 and r["on_circle"] == r["turning"] == 0 and r["gauge_error"] < 1e-12
            if r["k"] < 0.3:
                assert all(0.999 < x < 1 for x in r["slow_waves"])
    for s in (1, 2):
        r = data(f"untidy_40_{s}")
        assert len(r["slow_waves"]) == 2 and r["on_circle"] == r["turning"] == 0 and min(r["slow_waves"]) > 0.996


def test_hole():
    for n in ("6.5_1.2_2.6", "6.5_1.2_3.4", "8_1.6_2.6"):
        r = data(f"hole_{n}")
        assert abs(r["stop_radius"] / r["b"] - 1) < 4e-3 and abs(r["stop_area"] / r["exact_area"] - 1) < 0.025
    assert data("hole_6.5_1.2_2")["stop_radius"] is None
    assert all(abs(r["ratio"] - 1) < 0.015 for r in data("heat"))


def test_entropy_follows_list_not_metres():
    q = data("stretch")
    assert all(abs(r["S_ratio"] - 1) < 3e-3 for r in q["stretch"]) and max(r["area_ratio"] for r in q["stretch"]) > 1.7
    assert len(q["change"]) == 12 and all(r["balance"] < 1e-9 for r in q["change"])
    c = data("cap_read")
    a = np.array([r["S_round"] / r["surface_round"] for r in c])
    b = np.array([r["S_round"] / r["surface_flat"] for r in c])
    assert a.max() / a.min() < 1.03 and b[0] / b[-1] > 1.2


def test_lengths_do_not_settle_flat():
    for s in (1, 2):
        q = data(f"self_{s}")
        for r in q["runs"]:
            assert r["end"]["gap"] > 25 and r["end"]["error"] > 0.17


def test_dents_freeze():
    from scipy.integrate import solve_ivp

    ad = lambda a: np.sqrt((a - 1) ** 2 * (a + 2) / (3 * a))
    f = lambda t, y: [ad(y[0]), y[2] / y[0] ** 3, -8 * y[0] * y[1]]
    s = solve_ivp(f, (0, 30), [1.01, 1, 0], rtol=1e-9, atol=1e-11)
    assert s.success and abs(s.y[1, -1]) < 0.21
    assert abs(data("grow")[0]["final"] - 0.2) < 2e-3
