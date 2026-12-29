import json, sys
from pathlib import Path

import numpy as np

A = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "analysis"))
D = lambda n: json.loads((A / f"data/toe_pass13126_{n}.json").read_text())


def test_energy_only():
    for q in D("matter").values():
        assert all(abs(r["ratio"] - 1) < .003 for r in q if r["T"] == .01) and all(r["ratio"] < .7 for r in q if r["T"] == .15)


def test_light_fresh():
    from toe_pass13126_matter import light
    o = light((2, 250, (8,), (.012,))); assert abs((o["S", 8, .012] - o["S", 8, 0.]) / o["K", 8, .012] - 1) < .02


def test_quiet_state_alike_but_too_many_records():
    R = D("quiet"); b = np.array([[x[0] for x in r["bins"]] for r in R if r["kind"] == "travel" and not r["grid"]]).mean(0); t = np.array(R[0]["bins"])[:, 1]; assert (abs(b) / t < .15).all()
    f = lambda m: [np.mean([x["S"] for r in R if r["kind"] == "capacity" and r["d"] == 4 for x in r["rows"] if x["modes"] == m and x["l"] == l]) for l in (.4, .5, .6)]
    assert np.log(f("all")[2] / f("all")[0]) / np.log(1.5) > 3.5


def test_ledger(): d = D("ledger"); assert d["records_per_baryon_that_give_dark_energy"]["1000000000"] < 1e-21


def test_lock_and_heredity():
    R = D("lock"); assert all(r["exact_return"] for r in R if r["kind"] == "back"); g = lambda w: [r["history"][-1] for r in R if r["kind"] == "life" and r["wipe"] == w]
    assert min(g(.003)) > .7 and min(g(.01)) > .65 and max(g(.1)) == 0; q = [r for r in R if r["kind"] == "random" and r["wipe"] == .003]; assert all(r["history"][-1] > .5 and r["winners"][0][3] >= 14 for r in q)


def test_reversal_fresh():
    from toe_pass13126_lock import one
    r = one(("back", 11)); assert r["exact_return"] and r["cells_changed"] > 500


def test_manners_are_lost():
    R = D("lock"); assert all(r["history"][-1][2] < .005 for r in R if r["kind"] == "trait" and r["plan"] == "one")
