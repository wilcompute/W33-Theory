"""Pass 12955 (Claude track): top-loop rank-1 selection, degenerate-pair theorem, full-chain failure."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n):
    return json.load(open(os.path.join(ROOT, "data", n)))

def test_top_loop_selects_rank_one():
    d = load("toe_pass12955_top_loop_vacuum.json")
    big = [r for r in d["shape_scan"] if r["kap_over_lam"] >= 1]
    assert big and all(r["s2"][1] < 1e-6 and r["T_over_c2"] > 0.93 for r in big)
    assert d["shape_scan"][0]["s2"][0] > 0.7

def test_degenerate_light_pair():
    d = load("toe_pass12955_square_wilson_scaling.json")
    assert d["s3_over_s2_range"][0] > 0.85
    assert 0.9 < d["exponent_s2_median"] < 1.15 and 0.85 < d["exponent_s3_median"] < 1.1

def test_full_chain_fails_but_cp_generic():
    d = load("toe_pass12955_full_chain.json")
    assert d["P_all7_within_0.5dex"] == 0 and d["best"]["max_miss"] > 1.0
    import numpy as np
    assert np.median([abs(r["J"]) for r in d["chain"]]) > 1e-5
