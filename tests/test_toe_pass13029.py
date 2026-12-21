"""Pass 13029: alignment suffices for strong CP; clock-orbit partners are aligned; composite multiplicities."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p): return json.load(open(os.path.join(ROOT, p)))
def test_alignment():
    d = load("data/toe_pass13029_aligned.json")
    assert max(v for k, v in d.items() if k.startswith("aligned")) < 1e-15 and min(v for k, v in d.items() if k.startswith("control")) > 1e-9
def test_orbit_and_composite():
    d = load("data/toe_pass13029_orbit.json")
    assert d["generic_point"]["offdiag"] < 1e-10 and d["equal_first_two"]["offdiag"] < 1e-10 and d["equal_first_two"]["mismatch"] < 1e-6
    assert d["circulant_offdiag_in_Fourier"] < 1e-10
    c = d["composite_multiplicities"]; assert c["chi(D)=1, chi(R)=1"] == {"in_S2": 1, "in_Lambda2": 0}
