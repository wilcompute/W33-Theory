import glob, json, os, sys
A = os.path.join(os.path.dirname(__file__), "..", "analysis"); D = os.path.join(A, "..", "data"); sys.path.insert(0, A)
J = lambda n: [r for p in glob.glob(os.path.join(D, "toe_pass13168_" + n + ".json")) for r in json.load(open(p))]

def test_erased_records():
    from toe_pass13168_erase import table
    import numpy as np
    low = lambda r, a, b: (1 - np.diag(table(r)[0]))[a:b].min()
    assert abs(low("length", 0, 40) - 1 / 19) < 1e-12 and abs(low("length", 40, 76) - 2 / 29) < 1e-12 and low("none", 0, 40) > low("none", 40, 76)
    busy = [r for r in J("erase_length_0.95*") if not r.get("cooled_to")]; assert sum(r["tetrahedron"] for r in busy) == 18 and len(busy) == 20
    cool = J("erase_length_0.98_*_cool"); assert len(cool) == 12 and sum(r["tetrahedron"] for r in cool) == 10
    n = lambda k: (sum(r["tetrahedron"] for r in J(k)), len(J(k)))
    assert n("erase_all_0.9[58]_1") == (0, 20) and n("erase_none_0.9[58]_1") == (11, 20) and n("erase_all_*_cool") == (1, 12) and n("erase_none_*_cool") == (3, 12)

def test_four_directions():
    R = J("own_*"); small = [r for r in R if r["eps"] == .003]
    assert all(r["round_the_world"] > .8 for r in small if r["d"] == 4) and all(r["round_the_world"] < .1 for r in R if r["d"] == 3)
    from toe_pass13168_gauge import run
    assert run(2, 4, 6, 2, .002, 60, 5, own=1)["round_the_world"] > .8 > .3 > run(2, 3, 12, 2, .002, 250, 5, own=1)["round_the_world"]

def test_first_patch():
    s = {r["s"]: [q for q in J("seed_*") if q["s"] == r["s"]] for r in J("seed_*")}
    first = {k: min([q["places"] for q in v if q["grew"] >= 4], default=None) for k, v in s.items()}
    assert first == {.25: None, .5: 389, 1.0: 38, 2.0: 17}

def test_families():
    r = J("families"); assert {(q["extras_GeV"], q["families"]) for q in r if q["healthy_to_Planck"]} == {(1e3, n) for n in range(1, 5)} | {(1e10, n) for n in range(1, 6)}
    assert max(q["families"] for q in r if q["weak_free_at_end"]) == 3

def test_store():
    r = J("store"); b = max(r, key=lambda x: x["bits"] / x["carriers"]); assert b["law"] == "A1" and b["ties"] == "none"
