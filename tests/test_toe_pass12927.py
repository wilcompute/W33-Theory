"""Pass 12927 (Claude track): leptogenesis vs finite naturalness, selection test, inflation scan."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12927_round.json")))


def test_leptogenesis_conflict():
    l = D["leptogenesis"]
    assert l["M1_min_nonthermal"] > 1e11 and l["M1_max_finite_natural"] < 1e8 and l["vissani_shift_at_M1_min_over_mh2"] > 1e10


def test_selection_weak():
    s = D["selection"]
    assert 170.5 < s["M_crit"] < 171.5 and 0.01 < s["P_flat"] < 0.04 and s["BF_vs_flat"]["metastability"] < 6


def test_inflation_straddle():
    sc = D["inflation_scan"]
    assert sc["Starobinsky / alpha-attractor (alpha ~ 1), N=50"]["pull_SPA"] < -2 and sc["phi^(1/3), N=50"]["pull_SPA"] > 2
