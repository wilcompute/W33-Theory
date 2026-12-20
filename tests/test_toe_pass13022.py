"""Pass 13022: protection of equal family couplings, fixed-point families, factor 3."""
import json, os, subprocess, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p): return json.load(open(os.path.join(ROOT, p)))
def test_shape_table():
    d = load("data/toe_pass13022_protect.json")
    assert d["S"]["both"]["tolerance"] > 1 and d["i[a]x"]["down only"]["tolerance"] > 1
    assert d["|a|o"]["both"]["tolerance"] < 3e-4 and d["random Hermitian"]["both"]["tolerance"] < 1e-3
def test_fixed_point_invariants():
    sys.path.insert(0, os.path.join(ROOT, "analysis")); import toe_pass13022_fixed as F  # noqa: runs the counts
    d = load("data/toe_pass13022_fixed.json")
    assert d["psi(t) X(t2) phi(u)"] == 1 and np.allclose(d["universal_matrix"], np.eye(3))
    assert d["X X a Sigma(R-odd)"] == dict(n=1, eps=True, abs_eps=False, delta=False)
    assert d["X X a"]["abs_eps"] and d["X X a"]["delta"] and not d["X X a"]["eps"]
def test_charges():
    d = load("data/toe_pass13022_charges.json")
    assert all(d["required"].values()) and set(d["first_order"].values()) == {3}
    assert d["relative_size"]["psi X phi x at"] < 8e-5 / 50
def test_fits():
    c = load("research/flavour_check/clebsch_three.json")
    assert c["c=3.0,s=1.0"] < 3 and min(c[f"c={x},s={s}"] for x in (1.0, 1.5, 2.25) for s in (1.0, -1.0)) > 1000
    assert all(v > 1000 for _, v in c["diag_profile"])
    n = load("research/flavour_check/nonuniversal.json"); assert all(v > 10 for i, e, v in n["profile"] if abs(e) >= .1)
