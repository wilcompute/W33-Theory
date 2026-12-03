"""Pass 12792."""
import glob, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_colour_class_sum_closed_form():
    T = L("explore_pass12792_torus.json")
    assert T["closed_form_max_err"] < 1e-12
    assert abs(T["A0"] * 240 - 247) < 1e-9 and abs(T["A1"] * 240 - 245) < 1e-9
    assert abs(T["refined_min"] - 1 / 120) < 1e-9 and T["exact_zeros_over_2pi"] == []
    n = T["named"]
    for k in ("Z=diag(1,w,w2)", "diag(1,-w,-w2)", "diag(-1,-w,w2)"):          # tr U^2 = 0 filters, centre-symmetric or not
        assert abs(n[k]["C_J"] - T["neutral_core"]) < 1e-9
    assert abs(n["diag(1,i,-i)"]["C_J"] - 1 / 120) < 1e-9
    assert abs(T["haar_torus_annealed"] - T["neutral_core"]) < 0.1 and T["haar_torus_quenched"] > 1.5


def test_spin1_rk_point_frustration_free():
    for p in glob.glob(os.path.join(ROOT, "data", "explore_pass12792_rk_S1_*_mu1.0_*.json")):
        assert abs(L(os.path.basename(p))["E0_per_plaq"]) < 1e-9


def test_spin1_coupling_and_polarisations():
    a = L("explore_pass12792_spinS_S1_U0.5_L6.json"); b = L("explore_pass12792_spinS_S1_U0.5_L8.json")
    assert 1.2 < a["g2"] < 1.6 and abs(a["g2_fw10"][0] - a["g2"]) < 2 * a["g2_err"][0]
    assert b["g2_by_q"][0] < b["g2_by_q"][-1]                                   # coupling weakens toward small q
    rat = [y / z for r in (a, b) for y, z in zip(r["Syy"], r["Szz"])]
    assert abs(sum(rat) / len(rat) - 1) < 0.1


def test_coupling_falls_with_spin():
    B = L("explore_pass12792_guidescan.json")["best_by_energy"]
    g = {int(k): v["g2"][0] for k, v in B.items()}
    assert g[1] > 1.2 and 0.6 < g[2] < 0.9 and g[3] < g[2] and g[4] < g[2]
    assert abs(g[2] - g[1] / 2) < 0.15                                           # ~1/S, not 1/S^2
