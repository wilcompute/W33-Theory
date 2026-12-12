"""Pass 12909 (Claude track): bulk-54 retraction, A audit, A vs B' outcomes, final hybrid number."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_round():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "analysis", "toe_pass12909_round.py")], capture_output=True, text=True, timeout=900)
    assert out.returncode == 0, out.stderr[-2000:]
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12909_round.json")))
    b = d["bulk54"]; assert b["Q_dirs"] == 12 and min(b["proj"]) > 0.5 and all(v["m_Q"] > 1e14 for v in b["m_Q"].values())
    a = d["A_audit"]; assert 1.3 < abs(a["dlog10mu0_dMt"]) < 1.5 and 0.02 < a["A_new"][0] < a["A_new"][1] < 0.04
    assert 0.25 < a["mesogenesis_share"]["1.4e-7"] < a["mesogenesis_share"]["0.5e-7"] < 0.4
    o = {x["outcome"][:20]: x["odds_A_to_Bprime"] for x in d["A_vs_Bprime"]["outcomes"]}
    assert 0.9 < d["A_vs_Bprime"]["odds_today"] < 1.3
    h = d["hybrid_final"]; assert h["kappa_generic"][1] < 0.005 < h["kappa0_exact"]


def test_note():
    t = open(os.path.join(ROOT, "analysis", "NOTE_A_VS_BPRIME_2030S.md"), encoding="utf-8").read()
    assert "top-partner search is the only decisive" in t
