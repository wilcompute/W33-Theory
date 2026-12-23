import json, math, os, sys
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
import toe_pass13102_ideas as I
load = lambda n: json.load(open(os.path.join(R, "research", "flavour_check", n)))
def test_gravity():
    for g in I.gravity(): assert .8 < g["G_ratio"] < .95 and 1.3e16 < g["M_X"] < 1.6e16 and abs(g["M_KK_R"] / (I.MP / g["alpha_inv"] / math.sqrt(4 * math.pi)) - 1) < 1e-9
def test_charges(): assert [I.charges(n) for n in (3, 4, 5, 6)] == [[], [], [], [3]]
def test_chance(): assert .15 < I.chance(.633, .682, 3) < .25
def test_gauge_coupling():
    O = load("gauge_xu.json")["runs"]; assert all(o["chi2"] < 3.2 for o in O if not o["k1"] and not o["equal2pi"]) and all(o["chi2"] > 100 for o in O if o["k1"]) and all(5 < o["chi2"] < 13 for o in O if o["equal2pi"])
def test_tau():
    for o in load("tau_bottom.json"):
        if o["tag"] in ("", "Xk1"): assert 1.13 < o["XR"]**2 / o["k"] < 1.17
        if o["tag"] == "notau": assert o["mtau_pred_over_obs"] > 2
def test_ledger():
    import build; assert build.check() == []
