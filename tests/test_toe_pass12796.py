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


def test_rk_approach_speed_and_coupling_share_sqrt_law():
    pts = [(0.0, 1.75, 5.5)]
    for V in (2.0, 3.2, 3.6):
        f = glob.glob(os.path.join(ROOT, "data", f"explore_pass12796_omega_S1_U0.0_V{V}_b*_L8.json"))[0]
        q = json.load(open(f))["q"][0]; pts.append((V / 4.0, q["g2"], q["c"]))
    x = np.log([1 - m for m, _, _ in pts])
    eg = np.polyfit(x, np.log([g for _, g, _ in pts]), 1)[0]; ec = np.polyfit(x, np.log([c for _, _, c in pts]), 1)[0]
    assert 0.35 < eg < 0.65 and 0.4 < ec < 0.7
    r = [g / c for _, g, c in pts]; assert max(r) / min(r) < 1.5


def test_alpha_1_over_137_at_spin32():
    r = L("explore_pass12793_jastrow_S32_U0.0392_b0.09_Kl0.0_L6_V0.0.json")
    assert abs(4 * np.pi / r["g2"] - 137.0) < 5 and max(r["g2_by_q"]) - min(r["g2_by_q"]) < 0.005 and abs(r["shape"][0] - 0.5) < 0.03
    r8 = L("explore_pass12793_jastrow_S32_U0.0512_b0.1_Kl0.0_L6_V0.0.json"); r40 = L("explore_pass12793_jastrow_S40_U0.0648_b0.11_Kl0.0_L6_V0.0.json")
    assert r["g2"] < r8["g2"] < r40["g2"] < 0.112


def test_dynamical_charges_screen_with_qed_sign():
    g = lambda k, kc: L(f"explore_pass12796_matter_S1_U0.5_M4.0_k{k}_Kc{kc}_L6_nw200.json")
    c0, c2, c1 = g("0.0", "1.0"), g("2.0", "1.0"), g("1.0", "1.0")
    assert max(c0["g2_by_q"]) - min(c0["g2_by_q"]) < 0.15
    assert c2["g2_by_q"][0] < c0["g2_by_q"][0] - 0.25 and c2["g2_by_q"][2] - c2["g2_by_q"][0] > 0.3
    assert c2["shape"][0] > c0["shape"][0] and abs(c1["E0_per_plaq"] - (c0["E0_per_plaq"] - 0.25)) < 0.03
