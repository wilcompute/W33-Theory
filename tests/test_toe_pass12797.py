"""Pass 12797."""
import glob, json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_casimir_bound_and_renormalised_dip_in_pd_window():
    o = L("explore_pass12797_renorm.json")
    assert abs(o["casimir_Pstar"] - 0.342) < 0.002 and abs(o["locked_lower_bound"] - 0.4008) < 0.002
    for s in o["scan"]:
        if 0.24 < s["lnZ"] < 0.36: assert 232 <= s["T_best"] <= 348 and s["C_best"] < 0.45
    assert abs(o["delta6"][-1]) < 0.05 and abs(o["delta8"][-1]) < 0.05   # Casimir scaling of bare WHOT loops at 697 MeV


def test_frame_locking_crossover_and_isosbestic_point():
    R = L("explore_pass12797_locking.json")["rows"]
    c = lambda h, s: [r["C"] for r in R if r["h"] == h and r["sigma"] == s][0]
    assert c(0.0, 0.0) > 1.0 and abs(c(0.0, "haar") - 0.51) < 0.02 and 0.6 < c(0.0, 0.3) < 0.9
    assert abs(c(1.0, 0.0) - c(1.0, "haar")) < 0.05
    assert c(2.0, 0.0) < 0.62 < 0.95 < c(2.0, "haar")


def test_truncation_law_alpha_equals_one_over_2_pi_S_at_U0():
    for S, f in ((4, "explore_pass12793_jastrow_S4_U0.0_b0.5_Kl0.0_L6_V0.0_TF40.json"), (8, "explore_pass12793_jastrow_S8_U0.0_b0.25_Kl0.0_L6_V0.0_TF40.json")):
        r = L(f); g2 = np.mean(r["g2_by_q"])
        assert abs(g2 * S / 2 - 1) < 0.04 and max(r["g2_by_q"]) - min(r["g2_by_q"]) < 0.04 * S ** 0 and abs(r["shape"][0] - 0.5) < 0.05


def test_truncation_law_holds_with_bare_coupling():
    R = L("explore_pass12797_truncation.json")["rows"]
    good = [r for r in R if (r["S"], r["U"], r["b"]) in ((4, 0.125, 0.45), (8, 0.125, 0.28), (16, 0.125, 0.2), (2, 1.3333333333333333, 1.05), (3, 0.5, 0.75), (4, 0.5, 0.6), (40, 0.0648, 0.11))]
    assert len(good) >= 6
    for r in good: assert abs(r["g2"] / r["law_S2"] - 1) < 0.05


def test_link_dimension_fixes_alpha_and_debye_waller_speed():
    o = L("explore_pass12798_linkdim.json")
    for r in o["coupling"]:
        if r["S"] >= 1.5: assert abs(r["g2_ST"] / r["law"] - 1) < 0.05 and abs(r["g2_e2"] / r["law"] - 1) < 0.07
        if r["S"] == 0.5: assert 0.84 < r["g2_ST"] / r["law"] < 0.93 and abs(r["shape"][0] - 0.5) < 0.08   # spin-1/2 QLM: photon-like at L = 6
    for s in o["speed"]:
        assert all(abs(c / s["c_pred"] - 1) < 0.1 for c in s["c"]) and all(c < 0.85 * s["c_naive"] for c in s["c"])
    assert abs(o["S_for_137"] - 21.81) < 0.01


def test_e2_estimator_resolves_spin32_coupling():
    vals = []
    for f in ("explore_pass12793_jastrow_S32_U0.0392_b0.07_Kl0.0_L6_V0.0_TF200.json", "explore_pass12793_jastrow_S32_U0.0392_b0.09_Kl0.0_L6_V0.0.json",
              "explore_pass12793_jastrow_S32_U0.0392_b0.11_Kl0.0_L6_V0.0_TF200.json"):
        vals.append(0.7954 / L(f)["e2_per_link"])
    law = np.sqrt(0.0392 / 8 + 4 / 32 ** 2)
    assert max(vals) - min(vals) < 0.006 and abs(np.mean(vals) / law - 1) < 0.03
