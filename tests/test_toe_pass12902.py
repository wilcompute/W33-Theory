"""Pass 12902: pseudo-Goldstone SO(10) hybrid thresholds, E6 650+78 proton decay / erratum / exotics, A's ordering odds."""
import json
import math
import os

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda f: json.load(open(os.path.join(ROOT, "data", f), encoding="utf-8"))


def test_so10_point_recomputed():
    src = open(os.path.join(ROOT, "analysis", "toe_pass12902_so10.py"), encoding="utf-8").read()
    head = src.split("g_dep = [")[0]
    G = {"__file__": os.path.join(ROOT, "analysis", "toe_pass12902_so10.py"), "__name__": "t12902"}
    exec(head, G)
    o = G["res"]["pass12717_point"]
    assert o["zero_modes"] == 30 and o["n_vec"] == 33
    assert o["chk_chi"] < 1e-9 and o["chk_vec"] < 1e-9
    stored = J("toe_pass12902_so10.json")["pass12717_point"]
    assert abs(o["shift"] - stored["shift"]) < 1e-9 and o["delta"] > 1.0     # the 12717 benchmark itself fails


def test_so10_scan_claims():
    s = J("toe_pass12902_so10.json")["scan"]
    assert s["n"] == 3000
    assert 0.5 < s["frac_abs_delta_lt_0p5"] < 0.7
    assert s["frac_ok_SK_allowed_HK_visible"] == 0.0
    assert s["tau_min_with_abs_delta_lt_0p5"] > 1e35
    assert s["delta_of_HK_visible"][2] < -0.5                                  # every Hyper-K-visible point misses unification


def test_lepto_odds():
    d = J("toe_pass12902_lepto.json")
    odds = [r["odds_NO_to_IO"] for r in d["rows"]]
    assert min(odds) > 1 and max(odds) > 100
    assert d["future_coverage_IO"]["LEGEND-1000 (9-21 meV)"]["frac_above_pessimistic"] > 0.95
    assert d["success"]["IO (m3 = 0)|Lambda = f_a"] > d["success"]["NO (m1 = 0)|Lambda = f_a"]


def test_e6_erratum_and_proton():
    p = os.path.join(ROOT, "data", "toe_pass12902_e6.json")
    if not os.path.exists(p):
        pytest.skip("E6 certificate not present")
    d = J("toe_pass12902_e6.json")
    cor = d["erratum_12901"]["corrected"]
    assert np.allclose(cor["D"], [0.2, 0, 0.5]) and np.allclose(cor["u^c"], [0.8, 0, 0.5])
    assert len(d["rows"]) == 23 and len(d["survivors"]) == 3
    assert all(r["tau_p"] > 0 for r in d["rows"])


def test_27_weights_sum_to_index_three():
    SMW = lambda d3, d2, y: (0.6 * d3 * d2 * y * y, d3 * (0.5 if d2 == 2 else 0.0), d2 * (0.5 if d3 == 3 else 0.0))
    # 27 = Q + u^c + e^c + d^c + L + nu^c (16) + D + D^c + Hu + Hd (10) + S
    parts = [SMW(3, 2, 1 / 6), SMW(3, 1, -2 / 3), SMW(1, 1, 1), SMW(3, 1, 1 / 3), SMW(1, 2, -1 / 2), SMW(1, 1, 0),
             SMW(3, 1, -1 / 3), SMW(3, 1, 1 / 3), SMW(1, 2, 1 / 2), SMW(1, 2, -1 / 2), SMW(1, 1, 0)]
    assert np.allclose(np.sum(parts, axis=0), 3)
