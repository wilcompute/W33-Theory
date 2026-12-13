"""Pass 12925 (Claude track): C-DM relic and ledger."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12925_cdm.json")))


def test_relic_trh_is_1e13_not_mu0():
    for r in D["relic"]:
        assert 1e13 < r["T_rh_thermal_only"] < 2e13 and r["M_GeV"] < 1e11


def test_beta_half():
    assert abs(D["beta_half"] - 0.01697) < 2e-4


def test_cdm_in_ledger():
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    ev = [v for k, v in L.items() if k.startswith("C-DM")][0]["evidence"]
    # band revised in Pass 12926 (inflationary production); only existence and A:B' are pinned here
    assert 0 < ev[0] < ev[1] < 0.1 and abs(L["odds_A_Bprime"] - 0.80) < 0.02  # A quality factor added in Pass 12937 (was 1.10)
