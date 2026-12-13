"""Pass 12967 (Claude track)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12967_round.json")))

def test_two_loop_baseline_and_fix():
    assert -5.6 < D["two_loop_baseline"]["mismatch"] < -4.6 and 1e16 < D["two_loop_baseline"]["M23"] < 3e16
    best = D["two_loop_octet_triplet_best_MGUT_ge_1e16"][2]
    assert best["M23"] >= 1e16 and abs(best["mismatch"]) < 1.0

def test_flavon_null_and_top():
    assert D["flavon_texture_P_all7"] < 0.01
    assert D["top_yukawa_estimate"]["eps=0.3"]["y_t_c3"] < D["top_yukawa_needed_closure"]

def test_mssm_B33_formula():
    # B_33 = -6*9 + 2*3*6 + 4*(Q: 3 gens * S3=1 * C3=4/3 + u,d: 6 * 1/2 * 4/3)
    assert -54 + 36 + 4 * (3 * 1 * 4 / 3 + 6 * 0.5 * 4 / 3) == 14
