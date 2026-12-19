import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13002_{n}.json")))
def test_identity():
    for d in load("tangent").values(): assert abs(d["zero_of_c"] - d["rule"]) < 1e-2 and abs(d["shift"]["0.01"]["oscillator"]) > 20 * abs(d["shift"]["0.01"]["tangent"])
def test_control(): d = load("summary"); assert d["n"] == 84 and d["as_good"] == 3 and d["delta_fraction_3"] < .02
def test_alpha(): d = load("alpha")["rhorho"]; assert abs(d["grid"][d["chi2"].index(min(d["chi2"]))] - 92) < 3
def test_octet(): assert load("octet")["all_three_tilted"] == 0
