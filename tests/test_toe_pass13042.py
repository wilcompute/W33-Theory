"""Pass 13042: quotient families give exact 3 : -1."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13042():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13042.json")))
    assert d["invariant"]["dimension"] == 3 and d["invariant"]["equals_K_plus3"] < 1e-10
    assert d["Delta_constant"]["main"] == "plus3" and all(abs(k - 3) < 1e-8 for k in d["Delta_constant"]["k_eff"])
    for key in ("D_odd_first", "D_odd_sourced"):
        r = d[key]; assert r["main"] == "A" and r["fractions"]["A"] > 1 - 1e-10 and all(abs(k + 1) < 1e-8 for k in r["k_eff"])
        assert max(r["sv"]) - min(r["sv"]) < 1e-8
    assert abs(d["ratio"] + 3) < 1e-8 and d["family_group_mod_phases"] == 27
