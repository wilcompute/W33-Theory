import json, os, subprocess, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "research", "flavour_check"); sys.path.insert(0, D)
def load(n): return json.load(open(os.path.join(D, n + ".json")))
def test_loops_standard_model_control():
    import independent as I
    assert I.loops(True) == dict(u=dict(u=.5, d=-1.5), d=dict(u=-1.5, d=.5)); r = I.loops(); assert r["d"] == dict(u=-.5, d=.5) and r["e"] == dict(u=-.375, d=1.)
def test_invariants():
    import invariants as V
    a, b = V.main(False), V.main(True); assert np.allclose([a["down_from_45"][0], a["lepton_from_45"][0], a["up_from_10"][0]], [-.5, -.375, -1 / 6]) and np.allclose(b["down_from_45"], b["lepton_from_45"])
def test_project_uses_the_same():
    sys.path.insert(0, os.path.join(ROOT, "analysis")); src = open(os.path.join(ROOT, "analysis", "toe_pass13013_fit.py"), encoding="utf-8").read(); assert "d=dict(d=.5, u=-.5), e=dict(e=1., u=-.375)" in src
def test_fit():
    f = load("independent_fit"); assert len(f) >= 10 and max(c for c, _ in f[:10]) < 2.8
    p = f[0][1]; import independent as I
    assert abs((I.residuals(np.array(p["p"]), p["xu"], p["sp"])**2).sum() - f[0][0]) < .05
    c = [o for _, o in load("independent_freed") if o["free"] == "c"]; assert c and all(abs(o["extra"][0] - 3) < .03 for o in c)
def test_gamma_and_random(): r = {x[0]: x for x in load("leave_out")}; assert 63 < r["d"][2] < 65; q = load("independent_random"); assert q["data"] < 2 and sum(c < 5 for c in q["random"]) == 2 and len(q["random"]) == 400
def test_delta_fragile(): d = json.load(open(os.path.join(ROOT, "data", "toe_pass13016_cp.json"))); z = [o for o in d["1 d same"] if o["eta"] == .03][0]; assert 195 < z["delta"] < 210; assert max(abs(o["eta_B"]) for L in d.values() for o in L if o["chi2"] < 8) < .3
