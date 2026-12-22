"""Pass 13060: radial window location and absence of a symmetric minimum."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13060():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13060.json")))
    rows = [r for r in d["0.6666666666666666"] if r["ratio"] is not None]
    lo = max(r for r in rows if r["ratio"] < 0.25)["geff"] if False else max(r["geff"] for r in rows if r["ratio"] < 0.25)
    hi = min(r["geff"] for r in rows if r["ratio"] > 49 / 192)
    assert 3e3 < lo < 6e3 < hi < 8e3
    root = json.load(open(os.path.join(ROOT, "data", "toe_pass13060_root.json")))
    assert root == []
