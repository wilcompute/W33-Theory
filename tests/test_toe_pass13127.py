import json, sys
from pathlib import Path

import numpy as np

A = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "analysis"))
D = lambda n: json.loads((A / f"data/toe_pass13127_{n}.json").read_text())


def test_confirmation_removes_surplus():
    q = [x for r in D("confirm") if r["d"] == 2 and r["N"] == 1200 for x in r["rows"] if x["l"] == .7]; a, b = np.mean([x["S_uncut"] for x in q]), np.mean([x["S"] for x in q]); assert b < .04 * a and b > .5


def test_mass_weight(): assert all(abs(r["c"] - 1.5) < .08 for r in D("mass") if r["mR"] <= .13) and all(1.35 < r["c"] < 1.56 for r in D("mass"))


def test_mass_fresh():
    from toe_pass13127_mass import one
    a = sum(one((-k, 140, (6,), (.012,), .02 * z))[6, .012] for k in (1, 2, 3) for z in (1, -1)); assert abs((a[0] - a[1]) / a[2] - 1.5) < .08


def test_page_worlds():
    R = D("page"); assert R[0]["collisions"] == 0 and R[0]["states"] > 8e6; f = lambda t: [sum(r["history"][-1][4:]) / sum(r["history"][-1][1:]) for r in R if r["kind"] == "learn" and r["task"] == t]
    assert min(f(True)) > .4 and max(f(False)) < .13 and all(r["history"][-1] > .7 and r["winners"][0][2] >= 14 for r in R if r["kind"] == "fixed")


def test_injective_fresh():
    from toe_pass13127_page import injective
    a, b = injective(2, 4); assert a > 1e6 and b == 0


def test_wall_needs_accuracy():
    f = lambda m, e: [r["history"][-1] for r in D("manners") if (r["mode"], r["pore"], r["errors"]) == (m, 40, e)]
    assert min(f("wall", 1e-5)) > .55 and max(f("restraint", 1e-5)) < .01 and max(f("wall", 1e-4)) < .05 and min(f("restraint", 0.)) > .9
