"""Pass 13027: three-plane triplet, tetrahedron spectrum, SU(2)_L centre Wilson line, self term."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def test_structure():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13027_structure.json")))
    assert all(d["planes_lattice_automorphisms"].values()) and d["psi_lambda_phi_invariants"] == 1 and d["identity"]
    s = d["spectra"]["K4 (tetrahedron, = K on E[2])"]; assert s.count(3.0) == 1 and s.count(-1.0) == 3
    assert d["wilson_vs_SU2_casimir"] == {"+1": [0.0], "-1": [0.75]}
    assert abs(d["refit"]["self_term_eps"]) < 2 * d["refit"]["self_term_sigma"]
