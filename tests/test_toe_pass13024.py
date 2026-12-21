"""Pass 13024: geometric origin of G162, CP needs all arrow components, Wilson-line counting."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p): return json.load(open(os.path.join(ROOT, p)))
def test_hexagonal_rotation_group():
    s = load("data/toe_pass13024_ss.json"); r = s["a1=0.500 at=0.500 rot=60"]; assert r["order"] == 6 and r["group_with_PQ"] == 162
    c = load("data/toe_pass13024_conj.json"); assert c["clifford_mod_phase"] == 216 and c["G162_mod_phase"] == c["geometric_mod_phase"] == 54 and c["conjugate"]
def test_square_control():
    r = load("data/toe_pass13024_rotation.json")["square tau=i, 90 deg"]; assert r["order_mod_phase"] == 4 and r["group_with_PQ"] == 108
def test_cp_needs_all_components():
    a = load("research/flavour_check/aligned.json"); assert a["free a"]["chi2"] < 3
    assert a["a=(0,a2,a3)"]["chi2"] > 1000 and a["a=(a1,0,a3)"]["chi2"] > 1000 and abs(a["a=(a1,0,a3)"]["gamma"]) < 1e-6
def test_wilson_line():
    w = load("data/toe_pass13024_wilson.json"); assert w["unbroken_dim (LR group has 8+3+3+1=15)"] == 15
    assert w["fixed points seen"]["1x2x2, B-L=0"] == 3 and w["fixed points seen"]["3x1x1, B-L=2/3"] == 1
def test_square_torus_excluded():
    s = load("data/toe_pass13024_square.json"); assert not s["chi(F)=1, Sigma absent"]["abs_eps"] and not s["chi(F)=1, Sigma absent"]["delta"]
