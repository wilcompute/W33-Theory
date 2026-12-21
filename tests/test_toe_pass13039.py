"""Pass 13039: triple overlaps, sourced odd profile, quartic anomaly."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13039():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13039.json")))
    t = {(r["candidate"], r["profile"]): r for r in d["triple_overlap"]}
    f0 = t[(0, "1")]["fractions"]; assert f0["B"] < 1e-6 and f0["C"] < 1e-6
    assert t[(1, "1")]["fractions"]["B"] > 0.999
    assert abs(d["mixing"]["weight_plus3"] - (math.sqrt(3) - 1) / 2) < 1e-5
    L = d["source_profile"]["links_from_plus3"]; assert L["A"] > 1 and max(L["plus3"], L["B"], L["C"]) < 1e-10
    c = d["anomaly"]["coefficients"]; assert c["16"][0] == -1.0 and c["45"][0] == 2.0 and c["54"][0] == 18.0
    assert d["anomaly"]["mismatch"] == -1.0 and d["hyper_count"]["H0"] == 142
