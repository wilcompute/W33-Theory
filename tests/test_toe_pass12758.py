"""Pass 12758."""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12758_round.json")))


def test_ame_existence_pattern():
    a = R["radix_economy"]["ame"]
    assert a["2"]["AME6_found"] and not a["2"]["AME4_found"] and a["3"]["AME4_found"] and a["5"]["AME4_found"]


def test_radix_agnostic_c_and_d3_optimal():
    c = R["radix_economy"]["codes"]
    for d in ("2", "5"):
        assert abs(c[d]["c_logd"] - c["3"]["c_logd"]) < 2 * math.hypot(c[d]["c_logd_err"], c["3"]["c_logd_err"])
    assert c["3"]["c_nats_over_d"] > c["2"]["c_nats_over_d"] and c["3"]["c_nats_over_d"] > c["5"]["c_nats_over_d"]


def test_islands_decode_after_page():
    for r in R["islands_big"]["rows"]:
        assert all(k > p for k, p in zip(r["decode_k"], r["page_k"]))


def test_golay():
    g = R["golay"]
    assert g["min_distance"] == 5 and g["perfect"] and g["dual_in_C"] and g["dual_min"] == 6
    assert g["weight_enumerator"] == {"0": 1, "5": 132, "6": 132, "8": 330, "9": 110, "11": 24}
    assert all(a["P_L"] <= b["P_L"] for a, b in zip(g["mc_golay"], g["mc_513"]))


def test_dna_and_sic():
    assert abs(R["dna"]["rows"]["1"]["capacity_bits"] - math.log2(3)) < 1e-9
    s = R["sic_mub"]
    assert abs(s["sic_offdiag_min"] - 0.25) < 1e-9 and abs(s["sic_offdiag_max"] - 0.25) < 1e-9 and s["mubs_ok"]
