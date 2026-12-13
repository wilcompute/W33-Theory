"""Pass 12928 (Claude track): Higgs-dilaton dark-energy discriminant, ARS, polynomial attractors."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12928_round.json")))


def test_higgs_dilaton_forbids_desi_like_w():
    assert D["higgs_dilaton"]["N=55"]["one_plus_w0_max_2sigma"] < 0.01 and D["higgs_dilaton"]["DESI_like_1pw0_0p25"]["n_s"] < 0.5


def test_ars_and_attractors():
    assert all(t < 1e6 for t in D["ars_T_osc"].values())
    assert abs(D["polynomial_attractors"]["k=2, N=50"]["pull_SPA"]) < 1


def test_ledger_reads_12928():
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    assert any(k.startswith("C-DM") and "12928" in k for k in L) and abs(L["odds_A_Bprime"] - 0.80) < 0.02  # A quality factor added in Pass 12937 (was 1.10)
