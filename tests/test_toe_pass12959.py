"""Pass 12959 (Claude track): ledger refresh with 2026 data."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def test_ordering_factor_moves_down():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12959_ledger_refresh.json")))
    assert d["ordering_factor_new"][1] < d["ordering_factor_old"][1]
    assert 0.83 < d["ordering_factor_new"][0] <= d["ordering_factor_new"][1] < 0.87

def test_mu0_pdg2026_and_radion_scale():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12959_ledger_refresh.json")))
    assert 4e10 < d["mu0"]["mu0_PDG2026"] < 6e10 and abs(d["mu0"]["FUT_pull_sigma"]) < 1
    assert d["S6_micron_Mstar_GeV"] < 1

def test_ledger_ratio():
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    assert 1.1 < L["odds_A_Bprime"] < 1.5  # 1.21 at Pass 12959; 1.41 after Pass 12960 (consistent M_t rows)
