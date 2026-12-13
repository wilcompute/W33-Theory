"""Pass 12926 (Claude track): C-DM round 2."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12926_cdm2.json")))


def test_lambda_threshold_negligible():
    assert all(abs(v) < 1e-30 for v in D["gravity_only_lambda_threshold"]["values"].values())


def test_relic_trh_low():
    for r in D["relic"]:
        assert 5e6 < r["Chung"]["T_rh"] < 1e9 and r["overproduction_at_T_1p2e13"] > 1e4


def test_inflation_and_stability():
    assert 0.958 < D["inflation"]["C-DM central"]["n_s"] < 0.962 and D["inflation"]["r_lower_bound_from_He_10m"] < 1e-4
    assert max(D["stability_min_operator_dim"].values()) >= 9


def test_ledger_three_model_info():
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    b = L["information_bits_three_models"]
    assert abs(L["odds_A_Bprime"] - 0.80) < 0.02 and min(v for k, v in b.items() if k.startswith("FCC-ee")) < 0.3  # A quality factor added in Pass 12937 (was 1.10)
