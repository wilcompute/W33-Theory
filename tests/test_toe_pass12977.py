"""Pass 12977: exact parity flavour, E8 family bound and A8 class, local anomaly audit, top test."""
import json, os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
J = lambda n: json.load(open(os.path.join(D, f"toe_pass12977_{n}.json"), encoding="utf-8"))

def test_flavour_seesaw_limit_was_the_problem():
    f = J("flavour"); P = {k: v["P"] for k, v in f.items()}; null = next(v for k, v in P.items() if k.startswith("null")); see = next(v for k, v in P.items() if "seesaw" in k)
    d = next(v for k, v in P.items() if "direct" in k); assert .15 < null < .23 and see < .003 and .01 < d < .04 and all(v["scanned"] <= 3150 for v in f.values())

def test_family_splitting_twist_is_the_A8_twist():
    e = J("e8_families"); t = e["all_twists"]; assert sum(r["count"] for r in t) == 3 ** 8
    assert [r for r in t if r["class_of_X"] == "A8" and r["chiral_modes"] == 27] == [dict(class_of_X="A8", anomaly_class=1, chiral_modes=27, family_weights_used=3, count=480)]
    assert e["X_class"] == {"n": 480, "norm_mod6_and_VW_mod3": {"(2, 0)": 480}} and e["bound"]["N_max_split"] == "1"

def test_heterotic_spectrum_consistent():
    h = J("e8_families")["heterotic"]; assert h["cubic_anomalies"] == [0, 0, 0] and sorted(h["net"].values()) == [12, 12, 12]
    assert all(len({round(float(x), 3) + 0. for x in v}) == 1 for v in h["q_SU3i_mixed"].values())

def test_local_audit():
    a = J("audit")["audit"]; good = [k for k, v in a.items() if v["zero_modes_of_10s"] == 0 and not any(v["gauge"]) and all(set(x) <= {"R2"} for x in v["lorentz"])]
    assert good == ["10s at phase 1"]

def test_top():
    s = J("audit")["top_test"]["scenarios"]; assert s["today"]["separation_sigma"] < 1 < 3 < s["FCC-ee, Tera-Z alpha_s"]["separation_sigma"]
