"""Pass 13161: forces as error correction"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass13161_{n}.json")))


def test_message_is_exact():
    r = D("kick_60_1")
    assert len(r) == 6 and all(q["kicked"] == q["read"] and q["error"] < 1e-9 and q["elsewhere"] < 1e-9 and q["size_of_waves"] > 1 for q in r)


def test_charge_repairs():
    for q in D("charge"):
        assert q["uniform_field_leftover"] < 1e-13 and q["bent_way_charge_1"] < 1e-13 and q["free_way_charge_0"] < 1e-13
        assert q["bent_way_charge_0"] > 0.03 and q["free_way_charge_1"] > 0.03


def test_electric_law_from_scratch():
    """one step of the rule keeps the mass and is the turning of space and time by the field"""
    g = np.diag([-1.0, 1, 1, 1])
    F = np.random.default_rng(0).normal(size=(4, 4))
    F = 0.2 * (F - F.T)
    u, tau, e, m = np.array([1.25, 0.75, 0, 0]), 0.1, 0.7, 2.0
    c = e * tau / (2 * m)
    v = np.linalg.solve(g - c * F, (g + c * F) @ u)
    assert abs(v @ g @ v + 1) < 1e-12
    assert np.allclose(m * g @ (v - u), e * F @ (tau * (u + v)) / 2)


def test_prices():
    for n in ("300_1", "500_1", "500_2"):
        q = D("decode_" + n)
        assert 1 < q["electric"] < 1.12 and 0.9 < q["gravity"] < 1 and 1 < q["string"] < 1.06
        assert q["signs_electric"][1] == 0 and sum(q["signs_gravity"]) == q["N"] - 4
    q = D("price")
    for p, tol in (("2.0", 0.1), ("1.5", 0.1), ("1.3", 0.1), ("1.1", 0.12)):
        s = np.polyfit(np.log([3, 5, 7]), np.log(q[p]["pull"][:3]), 1)[0]
        assert abs(s - (2 - 2 * float(p))) < tol


def test_freedom():
    q = {r["grains"]: r["freedom"] for r in D("freedom")}
    assert q == {1: [], 2: [0], 3: [0], 4: [4], 5: [10], 6: [16], 7: [22]}


def test_lost_piece():
    r = D("lost_200_1")
    n = lambda g, e: sum(q["right"] for q in r if q["grains"] == g and q["noise"] == e)
    assert [n(1, 0.0), n(2, 0.0), n(1, 0.01), n(2, 0.01), n(1, 0.1), n(2, 0.1)] == [30, 30, 30, 30, 26, 15]
    assert max(q["lost"] for q in r) > 45


def test_pace():
    h = [D(f"pace_20_{t}")[0] for t in (0.2, 0.5, 0.8, 1.1)]
    assert [q["healthy"] for q in h] == sorted([q["healthy"] for q in h], reverse=True) and h[0]["healthy"] > 24 and h[3]["healthy"] < 3


def test_electric_price_is_positive_gravity_has_one_opposite_sign():
    for s in (1, 2):
        q = json.load(open(os.path.join(ROOT, f"data/toe_pass13161_decode_500_{s}.json")))
        assert q["signs_electric"] == [499, 0] and q["signs_gravity"] == [495, 1]
        assert q["electric"] > 0 and q["gravity"] > 0


def test_early_births_give_more_texts_at_the_same_time():
    def at(lag, s, t):
        q = json.load(open(os.path.join(ROOT, f"data/toe_pass13160_0.8m_small_5_{s}_{lag}_slow.json")))
        return max(r["texts"] for r in q["rows"] if r["t"] < t + 1e-9)

    for s, t in ((1, 0.3), (2, 0.3), (3, 0.3), (4, 0.22)):
        assert at("0.05", s, t) > at("0.1", s, t)
