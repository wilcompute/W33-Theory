"""Pass 12795."""
import glob, json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_photon_frequency_saturates_fsum_and_is_linear():
    for f, c0 in (("explore_pass12795_omega_S1_U0.5_b1.5_L6.json", 5.5), ("explore_pass12795_omega_S2_U0.5_b0.9_L6.json", 4.3)):
        q = L(f)["q"]
        for d in q: assert abs(d["omega_fit"] / d["omega_SMA"] - 1) < 0.08
        assert abs(q[0]["c"] - q[1]["c"]) / q[0]["c"] < 0.1 and abs(q[0]["c"] - c0) < 0.5


def test_static_coulomb_matches_dynamic_at_L8():
    rs = [json.load(open(p)) for p in glob.glob(os.path.join(ROOT, "data", "explore_pass12794_coulomb_S1_U0.5_r*_L8_s*.json"))]
    E = {}
    for r in rs: E.setdefault(r["r"], []).append(r)
    m = {k: (np.mean([x["E_total"] for x in v]), v[0]["G0_minus_Gr"]) for k, v in E.items()}
    ue = np.mean([2 * (m[k][0] - m[0][0]) / m[k][1] for k in (2, 4)])
    om = L("explore_pass12795_omega_S1_U0.5_b1.5_L6.json")["q"][0]
    assert abs(ue - om["g2"] * om["c"]) < 4.0


def test_spin32_alpha():
    r = L("explore_pass12793_jastrow_S32_U0.0648_b0.12_Kl0.0_L6_V0.0.json")
    assert 0.10 < r["g2"] < 0.125 and max(r["g2_by_q"]) - min(r["g2_by_q"]) < 0.02 and abs(r["shape"][0] - 0.5) < 0.05


def test_winding_rules():
    W = L("explore_pass12794_disclination.json")["winding"]
    for w in W["90 deg (square, odd degree)"]: assert (w["C_J"] < 0.01) == (w["n"] % 2 == 1)
    for w in W["60 deg (triangular, degree 5/7)"]: assert (w["C_J"] > 4) == (w["n"] % 3 == 0)
