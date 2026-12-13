"""Pass 12932 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12932_round.json")))
C = json.load(open(os.path.join(ROOT, "data", "toe_pass12932_critical_scan.json")))


def test_critical_sliver():
    win = [p for p in C["points"] if 0.967 <= p[0] <= 0.98]
    low = [p for p in win if p[1] < 0.036]
    assert len(win) > 100 and 1 <= len(low) < 20 and D["critical"]["fraction_fine"] < 0.02


def test_bf_hinges_on_desi():
    b = D["prescription_BF"]
    assert 0.5 < b["CMB-SPA"]["total"] < 2 and b["CMB-SPA+DESI"]["total"] > 10


def test_susy_and_gravity():
    s = D["intermediate_susy"]
    assert abs(s["pull_ibanez"]) < 1 and s["pull_higgsino"] > 0.8
    g = D["grav_bounce"]
    assert abs(g["172.8, xi=-0.167"]["S"] - 2233) < 5 and g["172.8, xi=0.000"]["S"] > g["172.8, xi=-0.167"]["S"]
    assert abs(D["top_combination"]["0.3"]["Mt"] - 172.71) < 0.01
