"""Pass 12786."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_su2v_reflection():
    S = L("explore_pass12786_su2v.json")
    assert S["unpaired"] == ["e^c"] and S["logical_charge_flips"]
    assert not any(v["invariant_on_14_paired_sites"] for v in S["codes"].values())


def test_checks():
    C = L("explore_pass12786_checks.json")
    assert 0.3 < C["proton_thresholds"]["scan"]["1.0"]["frac_above_superK"] < 0.6
    weak = [r for r in C["gw"] if r["scale_over_T"] == 1.0]
    assert all(r["Omega_h2"] < 1e-10 for r in weak)
    assert C["lrsm_positivity"]["min_V4_over_norm4"] > 0
    for v in C["smf_validation"].values():
        assert abs(v["ground_energy"]) < 1e-10 and v["overlap_with_sqrt_pi"] > 0.999999
