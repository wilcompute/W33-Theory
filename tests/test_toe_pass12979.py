"""Pass 12979: Lefschetz bound, RG invariant, mod-27 anomaly, optimised flavour."""
import json, os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
J = lambda n: json.load(open(os.path.join(D, f"toe_pass12979_{n}.json"), encoding="utf-8"))

def test_symplectic_twist_cannot_give_three_families():
    s = J("lefschetz")["symplectic"]; assert s["max_net_27_like"] == 5 and s["max_complete_families"] == 1 and [9, 0, 0] not in s["allowed_characters"] and [3, 3, 3] in s["allowed_characters"]
    assert J("lefschetz")["non_symplectic"]["loci_with_numerical_solution"]

def test_invariant():
    r = J("invariant"); k = r["K_contributions"]; assert all(k[x] == "0" for x in ("gauge bosons", "one family", "H_L + H_R", "vector superfields", "family superfields", "Higgs superfields"))
    assert int(k["bidoublet (1,2,2)"]) + int(k["SU(2) triplets Delta_L + Delta_R"]) == 0        # why Pass 12975 found the same M_t for both contents
    m = [v["Mt"] for v in r["susy_scale"].values()]; assert max(m) - min(m) < .03 and 2e10 < r["scale_from_couplings"] < 4e10

def test_mod27():
    m = J("invariant")["mod27"]; assert m["violations"] == 0 and m["E6_compatible_reps_checked"] > 400 and all(int(x) % 27 for x in m["gaugino_sum_per_phase"])

def test_flavour():
    f = J("flavour_opt"); n, p = (v["P"] for v in f.values()); assert .27 < n < .34 and .06 < p < .11
