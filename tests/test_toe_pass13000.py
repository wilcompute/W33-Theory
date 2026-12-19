import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13000_{n}.json")))
def test_equal_sizes_excluded(): d = load("audit"); assert d["12_0"]["chi2"] - d["12_1"]["chi2"] > 12 and d["4_1"]["p_excess"] < 1e-3
def test_relations_not_significant(): assert sum(abs(v["pull"]) < .25 for v in load("audit")["relations"].values()) <= 2
def test_survivors():
    c = {i: load(f"joint_{i}")[f"{i}_center2_free"]["chi2"] for i in (12, 3, 4, 11, 8)}; assert max(c[12], c[3]) < 15 < 25 < min(c[4], c[11], c[8])
def test_version_0(): assert 18 < load("zero")["chi2"] < 21
def test_flux_rule():
    d = load("flux")
    for i in ("12", "3"): assert d[i]["flux_chi2"] - d[i]["free_chi2"] < 1 and abs(d[i]["rule_angle"] - d[i]["free_angle"]) < d[i]["free_err"]
def test_no_rest_position(): a, b = load("forces")["laplacian_times_V"]; assert abs(a - 1) < 1e-2 and abs(b - 1) < 1e-2
