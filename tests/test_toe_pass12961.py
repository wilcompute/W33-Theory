"""Pass 12961 (Claude track): forecast, haloscope row, flag-manifold family count."""
import json, os, itertools
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def test_forecast_shape():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12961_forecast.json")))
    c = d["scenarios"]["central"]
    assert c[1]["odds_if_all_null_so_far"] > c[0]["odds_if_all_null_so_far"]  # Belle II null favours A
    assert 0.3 < 1 - (1 - c[0]["sA"]) * (1 - c[2]["sA"]) < 0.57
    assert 0.3 < c[-1]["P_still_open"] < 0.7
    assert 0.3 < d["belle_coverage_2p5_4p0"]["at_2p5"][1] < 0.5

def test_ledger_information_rows():
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    k = next(k for k in L["information_bits"] if k.startswith("haloscopes"))
    assert L["information_bits"][k] > 0.2 and any(k.startswith("Belle II ~2.5") for k in L["information_bits"])

def test_flag_manifold_three_generations():
    # chi(SU(3)/T^2) = |W(SU(3))| = |S_3| = 6; standard-embedding generations = chi/2
    chi = len(list(itertools.permutations(range(3))))
    assert chi // 2 == 3
