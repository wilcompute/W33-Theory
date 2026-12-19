import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass12997_{n}.json")))
def test_loops_worsen_pattern():
    d = load("loops")
    for i in ("12", "4"):
        assert d[f"{i}_0.6_6.0e+16_1"]["chi2"] > 2 * d[f"{i}_0.6_6.0e+16_0"]["chi2"]
def test_loops_off_reproduce_12995():
    d = load("refit"); assert abs(d["12_0.6_6.0e+16_0"]["chi2"] - 5.67) < .05 and abs(d["12_0.6_6.0e+16_1"]["pred"][0] - 13.9) < .2
def test_background_and_action():
    v = load("vacuum"); assert abs(v["a"]["gF_over_gX"] - 4 * math.sqrt(6) / 5) < 1e-12
    B = 186.3468 / 6 / v["a"]["inv_rho_over_gX_MPl"] ** 2; assert abs(B - 129.4) < .2
def test_envelope_theorem():
    s = load("decay_scan"); slope = (s["1.01"][0]["B"] - s["0.99"][0]["B"]) / .02; b = s["1.0"][0]; T0 = load("vacuum")["T0"]
    assert abs(slope / (2 * math.pi ** 2 * b["a_wall"] ** 3 * T0 * math.exp(-4 * b["s_wall"])) - 1) < .005
