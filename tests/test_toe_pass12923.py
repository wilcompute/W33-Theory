"""Pass 12923 (Claude track): conformal-Higgs prediction of conjecture C."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12923_conformal.json")))


def test_band():
    lo, hi = D["Mt_range"]
    assert 172.45 < lo < 172.55 and 172.75 < hi < 172.85


def test_monotone_in_N():
    m = [r["Mt_0.118"] for r in D["conformal_rows"]]
    assert m == sorted(m) and D["conformal_rows"][0]["N"] == 1
