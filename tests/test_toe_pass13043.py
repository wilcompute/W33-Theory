"""Pass 13043: self term, Weyl no-go, Green-Schwarz scan, checks on arXiv:2612.30255."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13043():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13043.json")))
    assert 6 in d["self_term"]["mu_allowed"] and 5 not in d["self_term"]["mu_allowed"]
    assert d["weyl"]["flip_BL_keep_SU2s"] == 0 and d["weyl"]["flip_all_three"] == 0
    assert d["gs_role_scan"] == []
    p = json.load(open(os.path.join(ROOT, "data", "toe_pass13043_paper.json")))
    assert abs(p["CS_period"]["value"][0] + 1 / 3) < 1e-4 and p["bifundamental"]["regular"]
    assert p["nil_flux"]["N=4,n=3"] == 12
