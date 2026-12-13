"""Pass 12950 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12950_round.json")))


def test_A_content_worsens():
    assert D["A_content"]["a1mis"] > 3 and D["A_content"]["c"] < 1.15 and abs(D["A_content"]["btau"] - 0.71) < 0.05


def test_btau_structural():
    s = D["scan_spread"]
    assert D["n_hits"] == 0 and s["btau_range"][1] < 0.8 and D["btau_at_MSS"] < 0.85


def test_proton_safe():
    assert D["proton_baseline"]["tau_yr"] > 1e35
