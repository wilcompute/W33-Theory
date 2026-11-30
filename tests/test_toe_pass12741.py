"""Pass 12741."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12741_round.json")))


def test_qcd_axion_cannot_be_field_theory_coupled_component():
    o = D["one_axion"]
    assert min(o["overshoot"].values()) > 1e30
    assert all(r["omega_max"] < 1e-10 for r in o["hidden_alp"])
    assert o["theta_needed"]["0.5"]["theta_over_pi"] > 0.9


def test_light_axino_costs_evidence():
    a = D["light_axino"]
    assert a["m32_min_GeV"] > 1e6 and a["M_KSVZ_max_GeV"] < 1e5
    assert a["evidence_hybrid_axino"] < 0.01


def test_wave_suppression_off_s8_scales_and_fit_beats_lcdm():
    b = D["Bprime_light_boson_fit"]
    assert min(r["kJ_hMpc"] for r in b["jeans"]) > 100
    assert b["best"]["f=0.5"]["chi2"] < 4 < b["chi2_LCDM"]


def test_stream_tradeoff_has_survivors():
    assert any(p["f"] >= 0.5 for p in D["streams"]["joint_ok"])


def test_three_levels_window():
    s = D["levels"]["snr_needed_dB"]
    assert s["2"] < s["3"] < s["4"] and 0.94 < D["levels"]["gddr7_eff"] < 0.95
