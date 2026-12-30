"""Pass 13152: clocks and rest, waves, matter in curved blocks, blind search, births while waves pass."""
import glob
import json
import os
import sys

import numpy as np
import sympy as sp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda f: json.load(open(os.path.join(ROOT, "data", "toe_pass13152_" + f + ".json")))


def test_clocks_remove_growth_small_world():
    from toe_pass13152_time import dense, floor, share

    X, s, en, V, l, ids, h = floor(40, 3)
    m = len(l)
    H = dense(h, ids, m)
    P, d = share(en, l, 40)
    A = P.T @ H
    K = H - A.T @ np.linalg.pinv(A @ P, rcond=1e-10, hermitian=True) @ A
    assert (np.linalg.eigvalsh(H) > 1e-8).sum() == 39
    assert (np.linalg.eigvalsh((K + K.T) / 2) > 1e-8).sum() == 0
    assert abs(K @ P).max() < 1e-9
    L = P @ d.T @ d @ P.T
    for k in (0.3, 50):
        assert np.linalg.eigvals(K - k * L @ H).real.max() < 1e-7


def test_waves_two_per_direction_and_count():
    for n, seed in ((100, 1), (300, 2), (600, 3)):
        q = D(f"clocked_flat_{n}_{seed}")
        assert q["K_up"] == 0 and q["waves"] == q["pairs"] - 4 * n - 2
        assert q["group1"]["like_smooth"] > 0.98 and q["group2"]["like_smooth"] > 0.91
    q = D("clocked_round_120_1")
    assert q["waves"] == 250 and [g[0] for g in q["groups"][:2]] == [10, 24]
    assert D("time_round_120_1")["rows"][-1]["growing"] == 1


def test_growing_world_is_rule_without_memory():
    t, k = sp.symbols("t k", positive=True)
    # late time in Einstein's growing world, a = e^t (H = 1): shape wave
    f = 1 + k**2 / 2 * sp.exp(-2 * t)
    left = sp.diff(f, t, 2) + 3 * sp.diff(f, t) + k**2 * sp.exp(-2 * t) * f
    assert sp.simplify(left - k**4 / 2 * sp.exp(-4 * t)) == 0  # solved up to next order
    assert sp.limit(sp.diff(f, t) / (-(k**2) * sp.exp(-2 * t)), t, sp.oo) == 1
    # sizes: R_ij - R g/4 of g = (1 + 2 e s) delta is a pure push at first order
    x = sp.symbols("x1:4")
    s = sp.Function("s")(*x)
    lap = sum(sp.diff(s, q, 2) for q in x)
    for i in range(3):
        for j in range(3):
            R = -sp.diff(s, x[i], x[j]) - (lap if i == j else 0)
            S = R - (-4 * lap / 4 if i == j else 0)
            assert sp.simplify(S + sp.diff(s, x[i], x[j])) == 0


def test_matter_in_curved_blocks():
    for f in glob.glob(os.path.join(ROOT, "data", "toe_pass13152_mass_*_0.1_7_0.5.json")):
        q = json.load(open(f))
        s = np.array(q["links_all"])
        assert s[249] > 0.7 and s[250] < 0.12
        assert max(abs(np.array(q["size_vs_smooth"]) - 1)) < 0.02
        assert max(r[1] for r in q["growth"]["250"]) < 1


def test_blind_search():
    good, none, same = D("blind_120_1_0.05_2.0_right"), D("blind_120_1_0.05_0.0_right"), D("blind_120_1_0.05_2.0_same")
    assert good["gain"] > 100 and none["gain"] < 0.1 and same["gain"] < 0.1
    assert good["pair_own"][1] < 0 < good["trade_own"][0]


def test_births():
    a, b = D("tents_120_1_0.1_6_0_0_straight"), D("tents_120_1_0.1_6_20_0_straight")
    assert max(abs(p[1] - q[1]) for p, q in zip(a["rows"], b["rows"])) < 1e-9
    assert b["rows"][-1][6] == 140 and b["rows"][-1][8] == 250
    c = D("tents_120_1_0.04_12_6_4_straight")
    assert c["rows"][-1][8] == 250 + c["free"] and c["rows"][-1][9] < 1e-9 and c["pushes"] == [4]


def test_hidden_time_is_not_clock_time():
    assert D("front_8000_2")["power"] > 1.6 and abs(D("front_8000_2")["newton"] + 1) < 0.03


def test_joint_with_chord_ruler():
    for n, seed in ((60, 4), (100, 2), (150, 5)):
        q = D(f"joint_{n}_{seed}")
        g = {(r["ruler"], r["trade"], r["k"]): r["growing"] for r in q["rows"]}
        for k in (0.3, 10, 100):
            assert (g["arc", "plain", k], g["chord", "plain", k], g["chord", "weighted", k]) == (4, 1, 0)
        assert q["rows"][-1]["waves"] == q["pairs"] - 4 * n + 10
