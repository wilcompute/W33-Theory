import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass12999_{n}.json")))
def test_out_of_sample():
    p = load("triangle")["12_0_LHCb"]["pred"]["angles"]; assert 2.5 < (p["value"][0] - .710) / (p["err"][0] ** 2 + .011 ** 2) ** .5 < 4
def test_versions_split():
    d = load("triangle"); assert d["4_0_LHCb"]["obs"][1] - d["12_1_LHCb"]["obs"][1] > 3 and d["12_1_LHCb"]["chi2"] < d["4_0_LHCb"]["chi2"] < d["12_0_LHCb"]["chi2"]
    n = load("noalpha"); assert n["4_0"]["p"] > .15 > n["12_0"]["p"]
def test_pair_distance_monotonic():
    d = load("forces")["d13"]; assert all(a > b for a, b in zip(d, d[1:]))
