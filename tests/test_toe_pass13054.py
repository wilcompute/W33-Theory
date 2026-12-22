"""Pass 13054: loop coefficient, step uncertainties, neutrino reductions, axion window, dark dimension."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13054():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13054.json")))
    assert abs(d["radiative"]["MX_over_S0"] - 0.534) < 0.01 and abs(d["radiative"]["f_at_MX_eq_S0"] - 2) < 1e-9
    assert all(float(v) > 1e12 for v in d["NB_freeze_T"].values())
    assert 7.0 < d["axiogenesis_window_meV"]["8e+08"] < 7.2
    assert d["Ms_dark_dimension_gs1.0"] < 1e8
    s = json.load(open(os.path.join(ROOT, "data", "toe_pass13054_steps.json")))
    assert abs(s["1"]["center"] - 6.269) < 0.01 and abs(s["1"]["sigma"] - 0.025) < 0.005 and abs(s["2"]["sigma"] - 0.027) < 0.005
    n = json.load(open(os.path.join(ROOT, "data", "toe_pass13054_nu.json")))["summary"]
    assert n["fix0"]["best"] > 50 and n["fix1"]["best"] > 8 and n["fix2"]["best"] > 100
