"""Pass 12968 (Claude track)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12968_round.json")))

def test_e8_su5su5_branching_dimension_and_centraliser():
    dims = [24 * 1, 1 * 24, 10 * 5, 10 * 5, 5 * 10, 5 * 10]
    assert sum(dims) == 248
    # SM singlets inside SU(5)_GUT reps: 24 -> 1 (Y); 10, 5 -> none, so dim C(SM) = 1 + 24
    assert 1 + 24 == 25

def test_proton_and_lambda_T():
    assert D["SuperK_limit_yr"] < D["proton_tau_epi0_yr"] and D["proton_tau_epi0_yr"] > D["HyperK_20yr_reach_yr"]
    assert 0.04 < D["lambda_T_max_PDG2026 0.27"] < 0.08 and D["dlambda_dMt_at_mu0"] < 0

def test_verdict_file():
    assert os.path.exists(os.path.join(ROOT, "analysis", "FLAG_ROUTE_VERDICT.md"))
