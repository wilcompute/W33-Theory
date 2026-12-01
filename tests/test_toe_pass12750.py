"""Pass 12750."""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12750_round.json")))
A = json.load(open(os.path.join(ROOT, "data", "explore_pass12750_ascombine.json")))


def test_ame63_perfect():
    e = R["ame63"]["cut_entropies"]
    assert len(e) == 10 and all(abs(x - 3 * math.log2(3)) < 1e-9 for x in e)
    assert abs(R["ame63"]["erasure_threshold_tree"] - (1 - (1 + math.sqrt(13)) / 6)) < 1e-6


def test_rn_small_charge_is_ln5():
    r = [x for x in R["rn_qnm"]["rows"] if x["Q"] == 0.01 and x["sign"] == 1][0]
    assert abs(r["mean"] - math.log(5)) < 1e-3


def test_roadmap_monotone():
    s = [x["S_dB_1e2"] for x in R["qudit_roadmap"]["rows"]]
    assert all(a < b for a, b in zip(s, s[1:])) and 9.5 < [x for x in R["qudit_roadmap"]["rows"] if x["d"] == 4][0]["S_dB_1e2"] < 10.5


def test_as_discrimination_needs_fcc():
    rows = {(r["M_VL_GeV"], r["scenario"]): r for r in A["rows"]}
    assert rows[(1740.0, "today")]["sigma_y_for_3sigma_abs"] is None and rows[(1740.0, "fcc")]["sigma_y_for_3sigma_abs"] > 0.01


def test_wide_late_coupling_matches_but_not_beats_w0wa():
    B = json.load(open(os.path.join(ROOT, "data", "explore_pass12749_joint_Blate2.json")))
    W = json.load(open(os.path.join(ROOT, "data", "explore_pass12747_joint_w0wa.json")))
    assert B["chi2_best"] < 1397.07 and B["chi2_best"] > W["chi2_best"] - 1.0
