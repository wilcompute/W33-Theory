"""Pass 13163: size as clock, price lists with time, galaxies, border flow"""
import glob
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass13163_{n}.json")))


def test_size_clock():
    from toe_pass13163_size import evolve

    r = D("size")["rows"]
    assert all(abs(q["norm"] - 1) < 1e-10 for q in r) and r[-1]["distance_from_stage"] < 0.003 < r[0]["distance_from_stage"]
    a, low = evolve(2 / 60, 60.0, 6.0, 1.0, 2.0, 60, "clock", 1)
    assert abs((abs(a) ** 2).sum() - 1) < 1e-10 and low > 0
    assert D("size")["wave_as_clock_negative_share"] > 0.9 and D("size")["pushed_world_lowest"] > 0


def test_free_loops_and_weights():
    from toe_pass13163_light import chi, free, weight

    f = free(6)
    assert abs(f[0] - 0.25 * (1 - 1 / 6**4)) < 1e-3  # a plaquette of free light costs 1/4 (half the number of directions over all)
    c = chi(free(8))
    assert abs(c[1] / c[0] - 0.3295) < 1e-3
    for p in (1, 1.5, 2):
        assert np.isfinite(weight(p, 0.6)).all()
    try:
        weight(4, 0.2)
        assert False
    except AssertionError as e:
        assert "negative" in str(e)


def test_free_side_for_every_list():
    for p in ("1", "1.5", "2", "0"):
        r = D(f"light_8_{p}_2")[0]
        assert abs(r["ratio"] - 0.3295) < 0.04 and 0.1 < r["alpha"] < 0.25


def test_flow_at_the_border():
    for p in "12":
        r = [q for n in glob.glob(os.path.join(ROOT, "data", f"toe_pass13163_flow_{p}_*.json")) for q in json.load(open(n))["rows"] if q["flow"] < 0.06]
        a = np.array([q["push"] / np.sqrt(q["flow"]) for q in r])
        assert len(a) >= 3 and abs(a / (1.5 * 1.195) - 1).max() < 0.06


def test_galaxies():
    q = D("galaxies")
    assert q["points"] > 2600 and abs(q["weak"]["slope"] - 0.5) < 2 * q["weak"]["error"]
    assert q["square measured"]["scatter"] > 0.4 > q["both measured"]["scatter"] > q["literature measured"]["scatter"]
    assert q["earth_orbit_extra_share"]["both"] > 1e-4


def test_turns():
    r = D("turns")
    assert [q["colours"] for q in r if q["weak_doublets_even"] and q["three_fit"]] == [3, 5]


def test_births_can_be_foreseen_a_little():
    q = D("foresee")
    f = [o["fair"] for o in q["others"]]
    assert len(f) == 6 and min(f) > 0.6 and max(f) < 0.85 and q["single"]["age difference"] < 0.35
    assert sum(q["attempts"]) == 1642
