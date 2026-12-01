"""Pass 12773."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", f"explore_pass12773_{n}.json")))
R, PH, PO, DI = L("round"), L("phase"), L("portal"), L("diff")


def test_matter_onsite_is_weight7():
    m = R["matter_onsite"]
    assert m["conjugate_logical_min_weight"] == 7 and m["n_min_weight_reps"] == 20
    assert 60 < m["C_m_float"] < 70 and all(v > 0.28 for v in m["g_over_Delta_at_crossover"].values())


def test_gstar_proportional_to_J():
    v = [x["gstar_over_J"] for x in PH["gstar"].values()]
    assert len(v) == 4 and max(v) - min(v) < 0.1 and 2.2 < sum(v) / 4 < 2.5


def test_selection_rule_holomorphic_top():
    for k, s in R["selection_rule"].items():
        c = s["classes"]
        assert c["169/32"] == {"charged": 0, "neutral": 4} and c["49/12"]["neutral"] == 0 and c["27/8"]["neutral"] == 3


def test_copy_resolved_portal():
    assert abs(PO["sanity_equal_kappa_0p02"]["copy_resolved"] - PO["sanity_equal_kappa_0p02"]["pass12769"]) < 1e-4
    lo, hi = PO["band_1sigma"]
    assert -0.06 < lo < -0.05 and 0.05 < hi < 0.06
    lo2, hi2 = PO["band_2sigma"]
    assert -0.085 < lo2 < -0.075 and 0.078 < hi2 < 0.088


def test_differential_vanishes_by_symmetry():
    for r in DI["rows"]:
        assert r["delta_spread"] < 1e-10
    m = {(r["h"], r["A"]): r["mean_over_12J"] for r in DI["rows"]}
    assert abs(m[(0.3, 1)] - 1) < 0.01                                   # symmetric combination: no +7 % shift
