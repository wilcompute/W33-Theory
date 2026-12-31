"""Pass 13156: light rule for moving matter, quiet births, endings with an heir, order of repair."""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda f: json.load(open(os.path.join(ROOT, "data", "toe_pass13156_" + f + ".json")))


def test_moving_matter():
    for r in D("moving")["rows"]:
        assert r["together"] < 1e-12 and r["every_window_mean"] > 0.4 and r["other_solutions"] < 1e-9


def test_rest_state_is_stationary_directly():
    rng = np.random.default_rng(3)
    eta = np.diag([-1.0, 1, 1, 1])
    v = np.array([0.5, -0.2, 0.3])
    u = np.r_[1, v] / np.sqrt(1 - v @ v)
    g = rng.normal(size=(4, 4))
    g = g + g.T
    ul = eta @ u
    g -= np.outer(u, u) * (ul @ g @ ul)  # u.g.u = 0
    assert abs(ul @ g @ ul) < 1e-12
    assert abs(np.sum(eta @ np.outer(u, u) @ eta * g)) < 1e-12


def test_quiet_birth_for_all_waves():
    last = lambda f: np.array(D("grow_" + f + "_1000")["rows"][-1]["power"])
    none, best, own = last("0_1_0.01_32_0_best"), last("0_1_0.01_32_6_best"), last("0_1_0.01_32_6_own")
    assert abs(best[:10].mean() - none[:10].mean()) < 0.01 and abs(np.median(best) - np.median(none)) < 0.02
    assert best.min() > 0 and best.max() < 2 and own.max() > 1000
    for f in ("0_1_0.01_32_6_best", "0_4_0.01_24_6_best"):
        q = D("grow_" + f + "_1000")
        assert q["rows"][-1]["least_norm"] > 0.5 and q["births"] == 6 and q["illegal"] == 0 and max(q["rows"][-1]["power"]) < 2


def test_failures_have_known_causes():
    assert max(D("grow_0_2_0.01_24_6_best_1000")["rows"][-1]["pitch"]) * 0.01 > 2
    assert D("grow_0_3_0.01_24_6_best_1000")["unfinished"] > 0


def test_heir_keeps_everything():
    for s in (1, 4):
        q = D(f"grow_0_{s}_0.01_20_6_heir_spy_1000")
        assert abs(q["at_end"] - q["at_start"]) < 1e-8 and min(q["left"]) > 1 - 1e-8
        assert q["ended"] == q["inherited"] + q["waiting"] >= 1


def test_small_world_keeps_the_rules():
    q = D("grow_30_1_0.04_12_0_own_1000")
    assert q["births"] == 2 and q["rows"][-1]["error"] < 1e-9 and abs(q["rows"][-1]["least_norm"] - 1) < 1e-6


def test_nobody_has_to_meet():
    for f in ("400_1", "400_2", "1000_3"):
        q = D("meeting_" + f)
        assert q["order_early"] < 1.2 and q["order_late"] < 1.2
