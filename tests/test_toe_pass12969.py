"""Pass 12969 (Claude track): correction banner, front page, Belle-by-2028 effect."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def test_flag_verdict_reopened():
    s = open(os.path.join(ROOT, "analysis", "FLAG_ROUTE_VERDICT.md"), encoding="utf-8").read()
    assert "REOPENED" in s and "1411.0034" in s

def test_front_page_and_belle_2028():
    assert os.path.exists(os.path.join(ROOT, "analysis", "CLAUDE_TRACK_FRONT_PAGE.md"))
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12962_round.json")))["belle_vs_L"]
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))["odds_A_Bprime"]
    assert L / (1 - d["1.5 ab-1"][1]) > 1.2 * L
