"""Pass 12796."""
import glob, json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_loop_rule_gauge_invariant_and_corrections():
    o = L("explore_pass12796_loops.json")
    assert o["NT_invariance_max_dev"] < 1e-9 and o["torus_closed_form_max_dev"] < 1e-9 and abs(o["lepton_only_amplitude"] - 0.25) < 1e-12
    for d in o["delta27"]:
        if d["b"] != 0: assert abs(d["C_loop"] - 0.25) < 1e-9
    assert abs(o["haar_SU3_annealed"] - 0.51) < 0.02
    th = [r["C_ann"] for r in o["SU3_thermometer"]]
    assert all(b > a for a, b in zip(th, th[1:]))


def test_qcd_thermometer_two_transitions():
    o = L("explore_pass12796_qcdthermo.json"); R = {r["T_MeV"]: r for r in o["rows"]}
    assert R[174]["C_locked"] > 1.02 and R[348]["C_locked"] < 0.92
    assert all(abs(R[t]["C_generic"] - 0.511) < 0.005 for t in (174, 199, 232, 279, 348)) and R[697]["C_generic"] > 0.6
    assert abs(o["c_r"]["3"][0]) < 0.01 and abs(o["c_r"]["6"][0] - 0.512) < 0.01
