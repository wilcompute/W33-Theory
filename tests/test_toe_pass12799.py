"""Pass 12799."""
import glob, json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_lattice_generalisation_alpha_sqrt_zp_over_4piS():
    o = L("explore_pass12799_lattices.json")
    c, d = o["cubic"], o["diamond"]
    assert abs(c["alpha_times_S"] - 1 / (2 * np.pi)) < 1e-4 and d["rings_per_cell"] == 4 and d["rings_through_A0"] == 12
    for r in (c, d):
        assert abs(r["A_G"] / r["c_geom"] - 1 / (4 * np.pi)) < 1e-4 and abs(r["alpha_times_S"] - np.sqrt(r["z_p"]) / (4 * np.pi)) < 1e-4


def test_link_dimension_tail_constant():
    o = L("explore_pass12798_linkdim.json"); best = {}
    for r in o["coupling"]:
        if r["S"] not in best or abs(r["E0"]) > abs(best[r["S"]]["E0"]): best[r["S"]] = r
    vals = [best[s]["g2_ST"] * s / 2 for s in best if s >= 1.5]
    assert len(vals) >= 7 and abs(np.mean(vals) - 0.987) < 0.015 and max(vals) - min(vals) < 0.05
    assert {6.0, 12.0, 16.0} <= set(best)


def test_induced_term_follows_phase_space_curvature():
    T = {t["label"]: t for t in L("explore_pass12799_curvature.json")["curvature_trichotomy"]}
    c, f, h16, h12 = T["compact S=16"], T["flat rotor"], T["hyperbolic k=16"], T["hyperbolic k=12"]
    assert h12["g2"] < h16["g2"] < f["g2"] < c["g2"]
    for t in (c, f, h16): assert abs(t["g2"] / t["pred_refined"] - 1) < 0.03
    assert abs(h12["g2"] / h12["pred_refined"] - 1) < 0.08


def test_spin1_coulomb_to_confined_and_spin_half_coulomb():
    o = L("explore_pass12799_curvature.json"); s1 = {r["U"]: r for r in o["spin1_strong_coupling_L6"]}
    for U in (0.5, 4.0, 8.0): assert abs(s1[U]["shape"][0] - 0.5) < 0.04          # linear S_T: Coulomb
    for U in (24.0, 40.0): assert abs(s1[U]["shape"][0] - 0.25) < 0.06            # quadratic S_T: confined
    h8 = [h for h in o["spin_half"] if h["L"] == 8][0]
    assert abs(h8["shape"][0] - 0.383) < 0.05 and h8["alpha_q1"] > 0.25          # spin-1/2 L=8 linear at alpha ~ 0.3


def test_d45_pure_ring_exchange_brackets_137():
    d = L("explore_pass12799_curvature.json")["d45"]
    assert 132 < d["inv_alpha_ST"] < 140 and 132 < d["inv_alpha_e2"] < 141 and abs(d["law"] - 138.23) < 0.01


def test_d44_and_d45_both_near_137():
    r44 = L("explore_pass12798_halfspin_S2_43_U0.0_b0.093_L6_V0.0_TF120.json")
    g = np.mean(r44["g2_by_q"]); assert abs(4 * np.pi / g - 137) < 4 and abs(4 * np.pi / (0.7954 / r44["e2_per_link"]) - 137) < 4
