"""Pass 12931 (Claude track): beyond-the-edge jump, SI n_s, metastability boundaries, prescription-blind lifetime."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12931_round.json")))


def test_boundaries_match_literature():
    s = D["selection"]
    assert 170.8 < s["M_stability"] < 171.2 and 177.5 < s["M_lifetime"] < 179.0 and 0.2 < s["P_within_gap_uniform"] < 0.3


def test_jump_order_loop():
    j = [v["jump_over_loop"] for v in D["beyond_the_edge"].values()]
    assert 1.4 < min(j) and max(j) < 4


def test_lifetime_prescription_blind_and_si_ns():
    assert all(v["delta_S"] < 0.5 for v in D["prescription_lifetime"].values())
    assert D["si_plateau"]["55"]["pull_SPA_DESI"] < -2.5
