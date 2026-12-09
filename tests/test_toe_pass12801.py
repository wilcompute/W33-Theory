"""Pass 12801: W33-link bridge and paper."""
import json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_sm_running_targets():
    r = L("explore_pass12801_bridge.json")["running_inverse_couplings"]
    assert abs(r["MZ"]["aY"] - 98.37) < 0.05 and abs(r["MZ"]["a_em"] - 127.95) < 0.01
    assert abs(r["Mpl_reduced"]["aY"] - 57.23) < 0.05 and abs(r["GUT_1e16"]["aY"] - 63.21) < 0.05


def test_only_spin40_half_quantum_lands_in_physical_window():
    m = L("explore_pass12801_bridge.json")["matching_scale"]
    inside = [k for k, v in m.items() if v["physical_window"]]
    assert inside == ["S40_q0_0.5000"]
    v = m["S40_q0_0.5000"]
    assert abs(v["target_inv_aY"] - 80 * np.pi / 4) < 1e-9 and 15.9 < v["log10_mu_GeV"] < 16.4 and abs(v["inv_a2_there"] - v["inv_a3_there"]) < 2


def test_triality_compensated_hypercharge_half_integral():
    tri = L("explore_pass12801_bridge.json")["triality_compensation"]
    assert len(tri) == 7
    for v in tri.values():
        assert v["six_Y_mod6"] == v["rhs_mod6"] and v["Yhat_half_integral"] and v["Ytilde_integral"]


def test_paper_sources_present():
    p = os.path.join(ROOT, "papers", "couplings_from_geometry")
    tex = open(os.path.join(p, "couplings_from_geometry.tex"), encoding="utf-8").read()
    assert "\\begin{document}" in tex and "Triality-compensated hypercharge" in tex and tex.count("\\begin{") == tex.count("\\end{")
    for f in ("fig_link_law.pdf", "fig_curvature.pdf", "fig_bridge.pdf"): assert os.path.exists(os.path.join(p, "figs", f))
