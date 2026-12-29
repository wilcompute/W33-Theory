import json, sys
from pathlib import Path

A = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "analysis"))
D = lambda n: json.loads((A / f"data/toe_pass13128_{n}.json").read_text())


def test_xi_unique():
    from toe_pass13128_higgs import sym
    a = sym(); assert a["identity_residual"] == "0" and a["solutions"] == ["1/6"]


def test_single_waves():
    assert all(.98 < q["ratio"] < 1.01 for q in D("higgs")["shells"]) and all(.992 < q["ratio"] < 1.01 for q in D("higgs")["shells"] if q["kR"] < 2.1)
    from toe_pass13128_higgs import shell
    assert all(abs(q["ratio" if 0 else "dS"] / (q["energy"] + q["field"]) - 1) < .01 for q in shell((0, 200, (12,), (1., 1.5), 0., 1e-3)))


def test_inventions():
    R = D("evolve"); f = lambda k, g, z, i: [r["history"][-1][i] for r in R if r["kind"] == k and r["start"] == g and r["wall_works" if k == "wall?" else "check_works"] == z]
    assert min(f("wall?", "polite", True, 1)) > .3 and max(f("wall?", "polite", False, 1)) < .01 and min(f("check?", "wall", True, 2)) > .8 and max(f("check?", "wall", False, 2)) < .08
    assert sum(r["history"][-1][1] > .8 and r["history"][-1][2] > .8 for r in R if r["kind"] == "both?") == 11


def test_climb():
    top = lambda m: sum(sum(h[6] for h in r["history"][-10:]) > .5 * sum(sum(h[1:7]) for h in r["history"][-10:]) for r in D("climb") if r["mode"] == m); assert [top(m) for m in ("none", "absolute", "contest", "check", "both")] == [1, 4, 11, 2, 6]


def test_witness_fails_surface_law():
    import numpy as np
    Ns = (300, 600, 1200, 2400); m = [np.mean([x["S"] for r in D("witness") if r["d"] == 3 and r["N"] == n for x in r["rows"] if x["rule"] == "all" and x["l"] == .7]) for n in Ns]; assert np.polyfit(np.log(Ns), np.log(m), 1)[0] > .8


def test_check_fresh():
    from toe_pass13128_evolve import one
    assert one(("x", "wallcheck", 1e-4, 1200, True, True, 7))["history"][-1][0] > .8 > .6 > one(("x", "wall", 1e-4, 4000, True, True, 7))["history"][-1][0]
