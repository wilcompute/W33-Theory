"""Pass 12981: localised spectrum, curve level matching, Yukawa selection rule, K12 classes."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = lambda n: json.load(open(os.path.join(R, "data", f"toe_pass12981_{n}.json"), encoding="utf-8"))

def test_no_localised_families_two_tracks_agree():
    s = J("spectrum"); assert not any("True" in k for k in s["E6_charged_twisted_states"]) and set(s["nine_multiplicity"].values()) == {8}      # 8 models, one 9 per point
    other = json.load(open(os.path.join(R, "analysis", "toe_20261218_sectors.json"), encoding="utf-8")); c = other["cases"]
    assert all(v["nonzero_E6_projection"] == 0 for k, v in c.items() if k not in ("1", "-1")) and c["1"]["nonzero_E6_projection"] == 9 and other["chi"] == 72

def test_curve_condition():
    c = J("curves"); assert c["constant_part_only"] == 535248 and c["fully_consistent"] == 164592 and set(c["degree_sums"]) == {"(0, 1)", "(2,)"}

def test_yukawa_rule():
    ok = [(a, b) for a in range(7) for b in range(7) if (a + 2 * b) % 9 == 3 and a + b <= 3]; assert ok == [(1, 1), (3, 0)]
    y = J("yukawa"); assert all(y[k]["with_T3"] == 40 == y[k]["pairs"] for k in ("osc 1", "osc -1")) and y["one_bulk_two_local"] == 324

def test_k12():
    c = J("yukawa")["classes"]; assert c["hit_by_norm10"] == c["hit_by_good"] == 252 and c["norm10_per_class"] == [[240, 252]] and not c["good_is_union_of_classes"]
