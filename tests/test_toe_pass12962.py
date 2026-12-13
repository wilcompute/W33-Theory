"""Pass 12962 (Claude track)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12962_round.json")))

def test_flag_quotients_break_three_families():
    q = D["flag"]["quotient_generations"]
    assert q["1"] == 3 and all(v != 3 for k, v in q.items() if k != "1")

def test_27_shifts_equal():
    assert D["27_beta_shift"]["delta_b_each_group_chiral_superfield"] == 3.0

def test_belle_weak_L_dependence_and_q_range():
    b = D["belle_vs_L"]
    assert 0.25 < b["1.5 ab-1"][1] < b["2.5 ab-1"][1] < b["3.5 ab-1"][1] < 0.55
    lo, hi = D["haloscope_q"]["q_range"]
    assert 0.25 < lo < 0.35 and 0.6 < hi < 0.75
