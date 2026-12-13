"""Pass 12936 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12936_round.json")))


def test_dfsz_closed():
    assert D["dfsz"]["Hu_Hd_charge"] == "[0]"


def test_string_scale_below_pole():
    assert D["Ms_range"][1] < D["pole_range"][0]


def test_window_and_quality():
    assert 172.4 < D["bino_lepto"]["Mt_max"] < 172.8
    assert min(D["A_quality"]["n_needed"].values()) >= 11 and D["A_quality"]["dim5_coefficient_max"] < 1e-45
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    k = [x for x in L if x.startswith("A-U1")][0]
    assert L[k]["evidence"][1] < 0.03 and abs(L["odds_A_Bprime"] - 0.80) < 0.02  # A quality factor added in Pass 12937 (was 1.10)
