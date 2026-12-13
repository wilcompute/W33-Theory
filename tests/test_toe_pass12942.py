"""Pass 12942 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12942_round.json")))


def test_cold_reheating():
    assert max(v["T_rh_grav"] for v in D["pngb_inflaton"].values()) < 1e5


def test_radiative_threshold():
    assert 0.35 < D["radiative_PQ"]["y_min"] < 0.42 and not D["radiative_PQ"]["by_y"]["0.3"]["tachyonic"]


def test_forecast_and_ledger():
    f = D["forecast"]
    assert all(v["P_decisive_II"] == 0 for v in f.values()) and max(v["P_decisive_I"] for v in f.values()) < 0.4
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    k = [x for x in L if x.startswith("C-DM")][0]
    assert any("data posterior" in g["name"] for g in L[k]["factors"]) and 0.9 < L["odds_A_Bprime"] < 1.6
