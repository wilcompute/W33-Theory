"""Pass 12740."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12740_round.json")))


def test_coupled_component_must_be_light():
    b = D["Bprime_second_component"]
    assert b["GeV_fermion_overshoot"] > 1e40 and 0.005 < b["naturalness"][1]["m_max_eV"] < 0.05


def test_axino_improves_hybrid_but_not_above_A():
    h = D["hybrid_axino"]
    assert h["evidence_bino_W15"] < h["evidence_axino_W15"] < h["A_escape_W15"]


def test_axion_targets():
    a = D["axion_targets"]
    assert 55 < a["freq_GHz"] < 56.5 and a["g_eff_KSVZ"] < a["g_KSVZ"]
