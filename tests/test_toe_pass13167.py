import json, os, sys
import numpy as np
A = os.path.join(os.path.dirname(__file__), "..", "analysis"); D = os.path.join(A, "..", "data"); sys.path.insert(0, A)
J = lambda n: json.load(open(os.path.join(D, "toe_pass13167_" + n + ".json")))

def test_smallest_law_with_atoms():
    a = [(t["dim"], t["law"], tuple(x["charges"])) for t in J("life") for x in t["alive"]]
    assert min(a)[0] == 12 and {x[1] for x in a} == {"A2+A1", "A3"}
    assert (12, "A2+A1", ("0", "1", "1/3", "2/3")) in a

def test_families():
    f = J("families"); assert f["forces"]["SU2"]["most_families"] == 3
    s = f["second_order"]; ok = [n for n in range(1, 7) if s[f"SU2, {n} families"]["ties"] is False and s[f"SU3, {n} families"]["ties"] is True]
    assert ok == [3]
    l = f["ladder"]; assert [n for n in l if l[n]["tens"] == l[n]["five"] + l[n]["fivebar"] - (n == "E7")] == ["E7"] and l["E7"]["tens"] == l["E7"]["fivebar"] == 3

def test_mirror_worlds():
    for s in ("0.25", "0.5", "1", "2"): assert all(r["alive"] > .9 and 2.9 < r["mirrors_on"] < 3.1 for r in J(f"mirrors_{s}_0.05"))
    assert all(r["alive"] < .05 for r in J("mirrors_0_0.05"))

def test_adding_hands_repairs():
    import toe_pass13167_repair as r
    assert r.run(1, .2, 1, "faithful", L=12, steps=120)["share"] > .85
    assert r.run(0, .2, 1, "faithful", L=12, steps=240)["share"] < .2

def test_gas():
    g = J("gas"); assert .4 < g["ration"]["share_of_ration"] < .7 and all(x["heaviest_cloud_suns"] < .2 for x in g["rows"])
