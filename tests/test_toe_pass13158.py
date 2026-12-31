"""Pass 13158: births fixed by the list alone, worlds on neighbours only, moves of place combed out, why matter turns light, births in bent space, ageing"""
import glob
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass13158_{n}.json")))


def test_neighbours_only():
    for s in (1, 3):
        whole, part = [np.array(D(f"world_{s}_{r}_0.01_32_6")["rows"][-1]["power"]) for r in (None, 1.4)]
        assert whole.max() < 2 and part.max() < 15
        assert part[:10].mean() < (3 if s == 1 else 1.3) and np.median(part) < 1.5 and abs(np.median(whole) - 1.17) < 0.02
        q = D(f"world_{s}_1.4_0.01_32_6")
        assert q["births"] == 6 and q["largest_repair"] < 1e-6 and all(k[1] < 0.4 * k[2] for k in q["known"])


def test_small_worlds_grow_further():
    for s, n in ((1, 35), (2, 31), (3, 28)):
        r = D(f"small_5_{s}_0.1_slow")["rows"]
        assert max(x["texts"] for x in r) >= 38 and max(x["texts"] for x in r if x["middle"] < 1.3) == n
        assert all(x["repair"] < 1e-6 for x in r if x["texts"] <= 35)


def test_turn():
    q = D("turn")
    assert q["lengths_only_error"] < 1e-12 and q["cone_error"] < 1e-12 and q["smooth_error"] < 1e-5
    assert [r["free_numbers"] for r in q["reactions"]] == [4, 2, 2, 1]


def test_exact_block_and_symmetry():
    import toe_pass13158_exact as E

    rng = np.random.default_rng(1)
    y = rng.normal(size=(4, 4)) * 0.4 + np.array([1, 0, 0, 0])
    y /= np.linalg.norm(y, axis=1)[:, None]
    up = np.r_[np.sinh(0.2), np.cosh(0.2) * y[3]]
    Z = np.r_[np.c_[np.sinh(0.1) * np.ones(4), np.cosh(0.1) * y], up[None]]
    a, b = E.exact(Z), E.old(((Z * E.CU.ETA) @ Z.T)[None])[0]
    assert abs(a - b).max() / abs(a).max() < 1e-10 and (a == a.T).all()


def test_birth_is_free_in_any_tide_but_partners_cost():
    import toe_pass13158_bent as B

    r = B.run("birth", 3, [0.2])[0]
    assert max(abs(z) for z in r["soft"]) < 1e-15 and abs(r["next"]) > 1
    a, b = D("bent_cross_2")["rows"]
    assert all(abs(p / q - 4) < 0.1 for p, q in zip(b["soft"], a["soft"]))


def test_age():
    q = D("age")
    assert q["waiting_max"] <= 5 and abs(q["slope_after_3_more_e"]) < 1e-4
