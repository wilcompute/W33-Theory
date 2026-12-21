"""Pass 13025: Eisenstein family (Csaszar, G162, mod 12), twelve-flux torus, genus-formula arithmetic."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p): return json.load(open(os.path.join(ROOT, p)))
def test_family():
    d = load("data/toe_pass13025_eisenstein.json")
    assert d["csaszar_isomorphic_to_(2,1)"] and d["repo_csaszar_aut"] == 42 and d["(2, 1)"]["rotation_group"] == 42
    assert d["(3, 0)"]["rotation_group"] == 54 and d["profiles_match_(3,0)"] and d["U60_charpoly_(trace,det)_mod3"] == [1, 1]
    assert d["(2, 2)"]["vertices"] == 12 and d["(2, 2)"]["ring_units"] == 6
def test_flux12():
    d = load("data/toe_pass13025_flux12.json"); r = d["a1=0 at=0 rot=60"]
    assert r["half_periods"] == {"u": "v", "v": "uv"} and r["commutator_with_K"] < 1e-10 and r["normalises_qutrit_x_halfperiods"]
    s = load("data/toe_pass13025_sector.json"); assert s["plus_dim"] == 3 and s["group_mod_phases_on_K+3"] == 54
def test_ringel():
    d = load("data/toe_pass13025_ringel.json"); assert d["equal"] and d["eisenstein_norms_mod3"] == [0, 1] and d["torus_only_v7"] == [7] and not d["nine_allowed"]
