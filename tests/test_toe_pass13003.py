import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13003_{n}.json")))
def test_four_integers():
    e = load("three_3")["exponents"]; v, s = e["value"][::2], e["err"][::2]; assert all(abs(a - n) < 1.2 * b for a, n, b in zip(v, (7, 2, 4, -2), s))
def test_all_eight_fail(): assert load("three_3")["q=3"]["chi2"] > 200 and load("three_12")["q=3"]["chi2"] > 200
def test_imposed(): d = load("point1"); assert abs(d["fit_6.0e+16"]["chi2"] - 16.2) < .2 and d["chance"]["all_bases_pairs_versions"] < 2e-3
def test_frozen(): p = load("freeze")["all"]["pred"]; assert abs(p["gamma"][0] - 63.56) < .05 and abs(p["delta_abs"][0] - 10.1) < .1 and abs(p["s23sq"][0] - .4716) < .001
