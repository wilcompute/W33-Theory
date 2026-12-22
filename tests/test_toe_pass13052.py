"""Pass 13052: non-Hermitian structured S fails the fit; rotation-breaking shift scale."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13052():
    g = json.load(open(os.path.join(ROOT, "research", "flavour_check", "nonherm_global.json")))
    assert g["hermitian_global"] < 4 and g["free_angles"][0] > 500
    assert all(g[f"draw{k}"]["chi2"] > 500 for k in range(4))
    for s in ("1", "2"):
        d = json.load(open(os.path.join(ROOT, "research", "flavour_check", f"nonherm_{s}.json")))
        assert d["hermitian_tree"] < 4 and min(x["chi2"] for x in d["draws"]) > 500
    b = json.load(open(os.path.join(ROOT, "data", "toe_pass13052.json")))
    assert 8 < b["grad_Z2"] < 9.5 and 20 < b["k_p"] - b["k_3"] < 28
