"""Pass 13056: nucleophobic exclusion, KM window, contact shifts, localisation kappa, isotropic dS scan."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13056():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13056.json")))
    n = d["nucleophobic"]; assert not n["left, PQ on partner 0"]["allowed"] and n["left, PQ on partner 0"]["F_sd"] < 1e10
    assert abs(d["km"]["1.0"]["ma_meV"] - 53) < 2 and abs(d["km"]["2.0"]["ma_meV"] - 105) < 3
    assert d["contact_shifts"][0] < 3e-3
    assert all(v is None or v["kappa"] > 1.0 for v in d["localisation"].values())
    s = json.load(open(os.path.join(ROOT, "data", "toe_pass13056_ds.json")))
    assert abs(s["control"]["energy"] - 1.00685e-3) < 1e-7 and not any(r["positive_min"] for r in s["isotropic_scan"]) and len(s["isotropic_scan"]) == 20
