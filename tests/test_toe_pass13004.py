import glob, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "data")
def load(n): return json.load(open(os.path.join(D, f"toe_pass13004_{n}.json")))
def test_powers_fail(): d = load("published_3"); assert d["powers"]["chi2"] > 35 and d["integer_test_0.0"][1] < 1e-4 and d["flux"]["chi2"] < 12
def test_version_12(): assert load("published_12")["flux"]["p"] > .1
def test_no_branch_near_180():
    d = [json.load(open(f)) for f in glob.glob(os.path.join(D, "toe_pass13004_delta_?.json"))]; assert len({tuple(x) for q in d for x in q["done"]}) == 96
    r = [m for q in d for m in q["minima"]]; assert len(r) > 80 and not any(110 < m[1] < 300 for m in r)
