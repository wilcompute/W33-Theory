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
    assert "\\begin{document}" in tex and "Colour-compensated hypercharge" in tex and "withdrawn" not in tex.lower() and tex.count("\\begin{") == tex.count("\\end{")
    for f in ("fig_link_law.pdf", "fig_curvature.pdf", "fig_bridge.pdf"): assert os.path.exists(os.path.join(p, "figs", f))


def test_desi_dr2_bao_fit():
    r = L("explore_pass12801_desi_fit.json")["results"]
    assert abs(r["LCDM"]["Om"] - 0.2975) < 0.003 and abs(r["LCDM"]["h_rd"] - 101.54) < 0.5
    assert r["hilltop_best"]["chi2"] < r["LCDM"]["chi2"] - 1.0


def test_qutrit_clock_and_tensor_blocks():
    o = L("explore_pass12801_centre_gravity.json")
    assert o["clock_identity"] and o["collective_clock_identity"]
    for b in o["blocks"]: assert b["spectrum_matches"] and abs(b["gap"] - b["gap_pred"]) < 1e-9 and abs(b["h_max"] - b["sqrtS"]) < 1e-9
    assert 60 < o["a_over_lp_S40"] < 66


def test_two_loop_mu_star_and_rank27_consequence():
    o = L("explore_pass12802_twoloop.json")
    m1, m2 = o["mu_star"]["1loop"], o["mu_star"]["2loop"]
    assert abs(m1["log10_mu_star"] - 16.15) < 0.02 and abs(m2["log10_mu_star"] - m1["log10_mu_star"]) < 0.3
    assert abs(m2["inv_a2"] - m2["inv_a3"]) / m2["inv_a3"] < 0.02
    n = o["link_label_required"]["2loop"]; assert 26.5 < n["inv_a3"] < 28 and 26.5 < n["inv_a2"] < 28.5
    p = o["prediction_if_rank27"]["2loop"]
    assert abs(p["sin2thetaW_MZ"] / 0.23122 - 1) < 0.03 and abs(p["alpha_s_MZ"] / 0.118 - 1) < 0.05 and abs(p["inv_alpha_em_MZ"] / 127.951 - 1) < 0.01


def test_so5_vector_ferromagnet_and_w33_27_subgraph():
    o = L("explore_pass12802_so5_rotor.json")
    for r in o["so5_ferromagnet"]:
        assert r["ground_is_harmonic"] and abs(r["gap"] - r["laplacian_gap"]) < 1e-8
    w = o["w33"]
    assert w["n_points"] == 40 and w["valency"] == 12 and w["spectrum"] == {"-4.0": 15, "2.0": 24, "12.0": 1}
    assert w["n_noncollinear"] == 27 and w["subgraph27_valency"] == [8] and abs(w["subgraph27_laplacian_gap"] - 6) < 1e-9


def test_rigorous_gap_bound_and_thresholds():
    o = L("explore_pass12803_gap_thresholds.json")
    assert all(c["bound_holds"] for c in o["small_graph_checks"])
    assert 0.17 < o["w33_27"]["gap_lower_bound"] < 0.19 and o["w33_27"]["conjectured_exact"] == 6.0
    t = o["thresholds"]; assert abs(t["delta2"] - 0.913) < 0.01 and abs(t["delta3"] - 0.275) < 0.01
    e6 = t["E6_27_exotics_closure"]; assert 1e14 < e6["MD_GeV"] < 1e16 and 1e11 < e6["MH_GeV"] < 1e13


def test_su3_link_family():
    o = L("explore_pass12803_su3_link.json")
    m = o["multiplets"]["2"]; assert abs(m["top_C2"] - 12.0) < 1e-8 and m["dim"] == 175 and m["min_flux_casimir"] < 1e-10
    for f in o["ferromagnet"]: assert abs(f["ratio"] - 0.5) < 1e-8
    assert {f["ground_deg"] for f in o["ferromagnet"]} == {175, 980} and 25 < o["n_required_for_SM_alpha3_at_mu_star"] < 27


def test_colour_plane_link_and_predictions():
    o = L("explore_pass12803_colour_plane.json")
    g = o["incidence_graph"]; assert g["n_vertices"] == 26 and g["degree"] == [4] and abs(g["laplacian_gap"] - (4 - 3 ** 0.5)) < 1e-9
    assert g["spectrum"] == {"-4.0": 1, "-1.732051": 12, "1.732051": 12, "4.0": 1}
    p = o["prediction"]
    assert abs(p["sin2thetaW"] / 0.23122 - 1) < 0.03 and abs(p["alpha_s"] / 0.118 - 1) < 0.05 and abs(p["inv_alpha_em"] / 127.951 - 1) < 0.01


def test_gap_reduction_trace_sector_margin():
    o = L("explore_pass12804_gap_brauer.json")
    for r in o["rows"]: assert abs(r["gap"] - r["lambda2"]) < 1e-8 and r["margin"] > 1.5
    for c in o["complete_graph_all_n"]: assert c["trace_sector_gap"] >= c["gap_formula"]


def test_unified_hamiltonian_graphs():
    o = L("explore_pass12804_unified_hamiltonian.json")
    assert o["n_edges"] == 240 and o["edge_classes"] == {"perp-perp": 24, "perp-affine": 108, "affine-affine": 108}
    assert o["n_plane_lines"] == 13 and o["points_per_plane_line"] == [4] and o["isotropic_plane_lines"] == 4 and o["incidence_edges"] == 52
    g = o["graphs"]; assert all(v["components"] == 1 for v in g.values())
    assert abs(g["W33"]["lambda2"] - 10) < 1e-9 and abs(g["affine27"]["lambda2"] - 6) < 1e-9 and abs(g["incidence26"]["lambda2"] - (4 - 3 ** 0.5)) < 1e-9


def test_e6_threshold_spectrum():
    o = L("explore_pass12804_e6_thresholds.json")
    assert 0.8 < o["MV_over_mu"] < 1.0 and 10 < o["mu_over_MH"] < 200


def test_proton_lifetime_estimate():
    o = L("explore_pass12804_proton_decay.json")
    assert o["tau_years"] > o["superK_bound"] and 1e34 < o["tau_years"] < 1e37


def test_w33_is_the_trinification_geometry_of_e6():
    o = L("explore_pass12805_e6_trinification.json")
    assert o["n_roots"] == 72 and o["n_A2"] == 120 and o["n_A2cubed"] == 40 and o["A2_in_how_many_triples"] == [1]
    assert o["srg_by_relation"]["root_overlap_0"] == [40, 12, [2], [4]] and o["overlap_histogram"] == {"0": 240, "6": 540}
    assert o["n_lines_4cliques"] == 40 and o["max_clique"] == 4 and o["every_line_partitions_72_roots"]
    assert o["nonneighbour_shared_root_pattern"] == [[2, 2, 2]] and o["coordinates_cover_3cubed"] and o["neighbours_lie_in_coset_54"]
    assert [list(x) for x in o["vacuum_weyl_orbits"]] == [[1, "p"], [12, "collinear"], [27, "non-collinear"]]


def test_lines_through_vacuum_and_colour_block():
    o = L("explore_pass12805_e6_trinification.json")
    normals = sorted(tuple(s["affine_plane_normal"]) for s in o["lines_through_p_split_affine"])
    assert all(s["class_sizes"] == [9, 9, 9] for s in o["lines_through_p_split_affine"])
    assert normals == sorted([(1, 1, 1), (1, 2, 2), (1, 2, 1), (1, 1, 2)])
    assert o["perp13_edges"] == 24 and abs(o["perp13_gap"][0] - 1) < 1e-9 and o["perp13_gap"][1] == 1 and abs(o["doubled26_gap"][0] - 2) < 1e-9


def test_matter_27_and_universal_carrier():
    o = L("explore_pass12806_e6_matter.json")
    b = o["adjoint_branching_A5A1"]; assert b["A5A1_roots"] == 32 and b["adjoint_part_dim"] == 38 and b["doublet_components"] == [20, 20]
    assert o["weight_class_sizes"] == {"0": 9, "1": 9, "2": 9} and o["weights_are_axis_lines"] and o["distinct_weight_lines"] == 27
    d = o["w33_collinear_lines_per_direction"]; assert sum(d.values()) == 36 and {k for k, v in d.items() if v} == {"(1, 1, 1)", "(1, 1, 2)", "(1, 2, 1)", "(1, 2, 2)"}


def test_selfconsistent_thresholds():
    rows = {r["r"]: r for r in L("explore_pass12806_selfconsistent_thresholds.json")["rows"]}
    for r in (0.5, 1.0, 1.5):
        assert rows[r]["residual"] < 1e-8 and 15.5 < rows[r]["log10_mu_star"] < 16.1 and 0.75 < rows[r]["MV_over_mu"] < 1 and 30 < rows[r]["mu_over_MH"] < 300


def test_r_equals_one_landau_vacuum_and_family_s3():
    o = L("explore_pass12807_vacuum_family.json")
    assert abs(o["trace_ratio_coset_over_78"]["min"] - 0.75) < 1e-9 and abs(o["trace_ratio_coset_over_78"]["max"] - 0.75) < 1e-9
    for irrep in o["landau"].values():
        assert abs(irrep["F_max"] - irrep["F_at_point_direction"]) < 1e-6 and irrep["max_overlap_with_point_directions"] > 0.9999
    assert o["weyl_group_order"] == 216 and all(l["induced_group_order"] == 6 and l["contains_3cycle"] for l in o["lines_through_p_actions"])


def test_z3_wilson_lines_are_the_w33_points():
    o = L("explore_pass12808_z3_wilson.json")
    assert o["centraliser_size_histogram"]["18"] == 80 and o["trinifications_realised"] == 40 and o["elements_per_trinification"] == [2]


def test_650_has_two_singlets_per_trinification():
    o = L("explore_pass12808_higgs650.json")
    assert o["dim_650_zero_weight"] == 20 and o["trinification_invariant_dims"] == [2] and o["n_triads"] == 45


def test_koide_z3_circulant():
    o = L("explore_pass12808_koide.json")
    assert abs(o["Q_minus_2over3"]) < 1e-5 and abs(o["ratio_b_over_a"] - o["one_over_sqrt2"]) < 1e-5 and abs(o["phase_mod_2pi_over_3"] - 2 / 9) < 1e-4


def test_lines_are_z3xz3_wilson_groups_and_quark_circulants():
    w = L("explore_pass12809_wilson_group.json"); assert w["lines_are_2dim_subspaces"] and w["n_vectors"] == 80
    q = L("explore_pass12809_quark_circulants.json")["sectors"]
    assert abs(q["leptons_pole"]["r2"] - 0.5) < 1e-4 and q["down_MZ"]["r2"] > q["leptons_MZ"]["r2"] and q["up_MZ"]["r2"] > q["down_MZ"]["r2"]
    assert abs(q["down_MZ"]["phase"] / q["leptons_pole"]["phase"] - 0.5) < 0.1 and abs(q["up_MZ"]["phase"] / q["down_MZ"]["phase"] - 0.5) < 0.1


def test_phase_ratios_and_seesaw():
    o = L("explore_pass12810_phases_seesaw.json")
    lo, mid, hi = o["ratio_down_over_lepton"]; assert lo < 0.5 < hi
    lo, mid, hi = o["ratio_up_over_down"]; assert lo < 0.5 < hi
    assert 0.2 < o["seesaw"]["M_H"]["y_for_atm"] < 0.6 and o["seesaw"]["M_V"]["y_for_atm"] > 1
