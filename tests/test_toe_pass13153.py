"""Pass 13153: circling bodies, one judge of light, quiet births, unfinished partnerships, clock shifts with matter."""
import glob
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
P = lambda f: os.path.join(ROOT, "data", f)
D = lambda f: json.load(open(P("toe_pass13153_" + f + ".json")))


def test_circling_bodies_radiate_as_einstein_says():
    r = [json.load(open(f)) for f in glob.glob(P("toe_pass13153_orbit_800_*_7.0.json"))]
    x = np.array([q["ratio"] for q in r])
    assert len(x) == 12 and abs(x.mean() - 1) < 0.03 and 0.93 < x.min() and x.max() < 1.08
    assert max(q["fit_error"] for q in r) < 0.07
    for f in ("3000_1_7.0", "3000_2_10.0", "3000_4_7.0", "6000_3_9.0"):
        q = D("orbit_" + f)
        assert abs(q["ratio"] - 1) < 0.03
        a, b = np.array(q["track"])[:, 1], np.array(q["track_smooth"])
        assert abs(a[-1] / b[-1] - 1) < 0.03


def test_one_judge_of_light():
    s, e = D("light_120_1_0.05_0_both"), D("light_120_1_0.05_0_pairs")
    assert s["end"] < 0.01 * s["start"] and e["end"] > 5 * e["start"]
    ends = [D(f"light_120_1_0.05_{n}_both")["end"] * n**0.5 for n in (1000, 10000, 100000)]
    assert 0.8 < min(ends) and max(ends) < 1.3  # unrest that is left = 1 / sqrt(photons)


def test_births_at_fixed_size_are_even():
    q = D("quiet")["quiet"]
    for e, *p in q:
        assert max(p) / min(p) - 1 < 1e-6
    assert abs(q[-1][1] - 1) < 0.02
    # bound on gravity waves -> entanglement of the horizon: 16 / S < .036 * 2.1e-9
    assert 2.0e11 < 16 / (0.036 * 2.1e-9) < 2.2e11


def test_unfinished_partnership_has_negative_inertia_small_world():
    from scipy.spatial import ConvexHull
    from toe_pass13151_rule import sphere
    from toe_pass13153_inertia import inertia

    Y = sphere(40, 1)[0]
    assert inertia(Y, np.sort(ConvexHull(Y).simplices, 1))["wrong_sign"] == 0


def test_partner_law():
    a, b = D("friends_law_40"), D("friends_law_80")
    assert a["lists"] + b["lists"] == 44 and not any(a["hull_wrong"] + b["hull_wrong"])
    w = a["swapped_wrong"] + b["swapped_wrong"]
    assert w.count(1) == 41 and w.count(0) == 3
    for q in D("inertia"):
        assert q["wrong_sign"] == 0 or q["partners"] == "swaps"


def test_births_with_finished_partnerships_are_calm():
    for f in ("1_0.02_27_12", "2_0.03_20_12", "3_0.02_20_12"):
        q = D("friends_waves_" + f)
        r = q["rows"]
        assert q["births"] == 12 and q["wrong_sign"] == 0 and max(x[2] for x in r) < 0.002 and r[-1][3] < 0.17
        assert r[-1][5] == 250 + q["new_pairs"]
    assert D("friends_waves_1_0.04_15_12")["rows"][-1][2] > 1  # tick too long


def test_growth_sits_in_one_link_per_text():
    for f in ("0.01_0.05_13", "0.1_0.05_13", "0.1_0.025_25", "0.1_0.1_7"):
        q = json.load(open(P(f"toe_pass13152_mass_{f}_0.5.json")))
        v = q["links_all"]
        assert q["not_real_or_not_symmetric"] < 1e-7 and v[599] > 300 * v[600]
        assert max(r[1] for r in q["growth"]["600"]) < 1.08 and max(r[1] for r in q["growth"]["720"]) > 1.4
