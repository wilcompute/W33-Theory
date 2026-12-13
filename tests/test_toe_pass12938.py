"""Pass 12938 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12938_round.json")))


def test_dark_radiation():
    assert D["dark_radiation"]["sigma_excl_minimal"] > 8 and 9 < D["dark_radiation"]["nH_needed_for_DNeff_0p3"][0] < 13


def test_relics_and_couplings():
    assert D["modulus_relics"]["YB_max_nonthermal"] < D["modulus_relics"]["YB_obs"]
    assert all(v["alphaA_inv_U2"] > 27 for v in D["couplings_at_Ms"].values())


def test_ledger_reverted():
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    assert D["A_quality_factor"] == [1.0, 1.0] and abs(L["odds_A_Bprime"] - 1.10) < 0.02
