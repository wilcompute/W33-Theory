"""Pass 12738: flux = Q round five."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12738_round.json")))


def test_dirac_sea_flux_independent_and_cw_stiffness_unnatural():
    f = D["flux_action"]
    assert abs(f["dirac_sea_slope"]) < 1e-6 and f["kappa_over_c"] > 1e8


def test_desi_penalty():
    r = D["desi"]["rules"]
    assert 1.5 < r["flux = Q"]["dchi2_LCDM_vs_NOmin"] < 3 and r["Koide Q = 2/3"]["dchi2_LCDM_vs_NOmin"] < 0.2


def test_flux_rule_fails_on_all_blind_trios_but_fits_leptons():
    t = D["flux_rule_trios"]
    assert t["hits_1sigma"] == 0
    assert any(abs(x["mtau"] - 1776.967) < 0.01 for x in t["leptons"])


def test_prior_sensitivity_within_factor_three():
    p = D["prior_sensitivity"]["p_local"].values()
    assert max(p) / min(p) < 3
