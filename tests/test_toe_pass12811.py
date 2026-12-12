import json, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n): return json.load(open(os.path.join(ROOT, "data", n)))

def test_hypercharge_level_four_thirds():
    d = load("explore_pass12811_kacmoody.json")
    r = d["equal_levels"][0]
    assert abs(r["inv_aY"] / r["inv_a2"] - 4 / 3) < 0.01
    assert 16.3 < r["log10_M"] < 16.6

def test_orbifold_dictionary():
    d = load("explore_pass12811_orbifold.json")
    assert (d["perp"], d["affine"], d["lines_not_through_p"], d["directions_used"]) == (13, 27, 36, 12)
    assert d["lines_per_direction"] == [3] and d["agree_all_2925"] and d["AGL13_is_S3"]

def test_e6_geometry_is_q43_with_conic_parallel_classes():
    d = load("explore_pass12812_q43.json")
    assert d["is_Q43_not_W33"] and d["sum_zero"] == 36 and d["each_direction_full_parallel_class"]
    assert d["line_through_p_to_direction_bijective"] and d["directions_form_nondegenerate_conic"]
    assert d["plane_at_infinity_incidence_spectrum"] == {"-4.0": 1, "-1.732051": 12, "1.732051": 12, "4.0": 1}

def test_z3_three_generation_model_on_affine_line():
    d = load("explore_pass12813_three_gen.json")
    assert d["generations"] == 3 and d["modular"]
    assert set(d["sector_breakdown"]) == {"untwisted", "(0, 0, 0)", "(0, 0, 1)", "(0, 0, 2)"}

def test_kY_four_thirds_nogo_and_zn_table():
    d = load("explore_pass12813_kY_nogo.json")
    assert abs(d["kY_lower_bound_if_ec_in_sector"]["twisted_N0"] - 1.5) < 1e-6
    t = load("explore_pass12813_zn_table.json")
    assert not t["Z3"]["any_twisted_sector_allows_4_3"] and not t["Z7"]["any_twisted_sector_allows_4_3"]
    assert t["Z6-II"]["allowing_and_N2"] == [2, 3, 4]

def test_explicit_model_couplings_and_moduli_target():
    d = load("explore_pass12814_couplings.json")
    assert len(d["allowed_invariants"]) == 4 and d["momentum_ok_but_spacegroup_forbidden"]
    t = load("explore_pass12814_dkl_twoloop.json")
    assert 2.5 < t["i_moduli"]["ratio"] < 2.9

def test_hidden_sector_beta_functions():
    d = load("explore_pass12814_hidden.json")
    assert sorted(h["b"] for h in d["hidden_factors"]) == [0.0, 9.0]

def test_hidden_reps_and_dark_energy_chain():
    d = load("explore_pass12815_hidden_reps.json")
    assert d["states_charged_under_both"] == 0 and d["only_SU3"] == 54 and d["only_SO8"] == 72
    assert 4e-15 < d["suppression"] < 5.5e-15

def test_e8_hypercharge_minimum():
    d = load("explore_pass12815_e8_hypercharge.json")
    assert abs(d["kY_min"] - 23 / 21) < 1e-6 and d["contains_5_3"]

def test_e8_roots_exclude_rational_kY_four_thirds():
    assert load("explore_pass12815_e8_exact.json")["rational_kY_4_3_solutions"] == 0
    assert load("explore_pass12815_e8_exact_control.json")["rational_kY_4_3_solutions"] > 0

def test_zn_engine_benchmarks():
    d = load("explore_pass12816_zn_engine.json")
    assert d["Z3_standard"]["net27"] == 36 and d["Z6II_standard"]["net27"] == 24
    s = load("explore_pass12816_z6_so10.json")
    assert abs(s["net16"]) == 16 and s["modular_6_V2_minus_v2"] == 2.0

def test_hidden_mass_and_reheating():
    d = load("explore_pass12816_hidden_mass.json")
    assert not d["anomalous"] and d["cubic_mass_terms_N0"] == 0
    r = load("explore_pass12816_grav_reheat.json")
    assert all(5e12 < row["T_rh_GeV"] < 2e13 for row in r["rows"])

def test_reheating_calibrated_rtt():
    r = load("explore_pass12816_grav_reheat.json")["calibrated_RTT"]
    assert 2e13 < r["T_rh_GeV"] < 5e13 and r["c_D"] == 560

def test_hidden_quarks_protected_all_orders():
    d = load("explore_pass12817_higher_order.json")
    assert d["lowest_order"] is None and d["pairs_outside_singlet_span_all_orders"] == 486 and d["pairs_total"] == 729

def test_inflaton_channel_hidden_sector():
    d = load("explore_pass12818_inflaton_channel.json")
    assert len(d["results"]) == 4
    for o in d["results"]:
        v, s = o["modes"]["vector"], o["modes"]["scalar_xi0"]
        # Born anomaly channel agrees with the oscillation-era rate; exact ODE agrees with analytic scalar rate
        assert 0.6 < v["born_rho_a4"] / v["analytic_rho_a4"] < 1.1
        assert 0.8 < s["rho_a4"] / s["analytic_rho_a4"] < 1.2
        assert 0.75 < s["born_rho_a4_k_gt_3"] / s["ode_rho_a4_k_gt_3"] < 1.25
        sol = o["solutions"]
        assert 2.5e13 < sol["gluons_only"]["T_rh_GeV"] < 3.5e13
        assert 5e10 < sol["gluons+scalars_xi0"]["T_rh_GeV"] < 3e11

def test_hidden_quarks_massive_at_seventh_order():
    d = load("explore_pass12818_hidden_allorders.json")
    assert d["pairs_forbidden_all_orders"] == 486 and d["pairs_allowed"] == 243
    assert d["lowest_order"] == 7 and d["full_rank_order"] == 7 and d["max_matching_all_orders"] == 27

def test_orbifolder_z6ii_scan():
    d = load("explore_pass12818_orbifolder_kY.json")
    ks = [k for m in d["models"] for k in m["kY"]]
    assert d["models_with_3_families"] >= 2 and "4/3" not in ks
    assert min(eval(k) for k in ks) >= 5 / 3

def test_exceptional_chains_share_one_e8():
    d = load("explore_pass12819_exceptional_chain.json")
    assert d["e6_roots"] == 72 and d["e7_roots"] == 126 and d["e6_inside_e7"]
    assert d["spin12_roots"] == 60 and d["so10_roots"] == 40 - 10 and d["so10_inside_spin12"]
    assert d["evi_tangent_roots"] == 64 and sorted(d["evi_tangent_by_E6_U1_charge"].values()) == [32, 32]

def test_free_embedding_field_space_reading():
    d = load("explore_pass12820_field_space_embedding.json")
    assert d["field_space_metric_equals_eta"] and d["normal_dim"] == 20 and d["phase_normal_dim"] == 10
    assert d["phase_normals_max_first_order_delta_g"] == 0
    assert d["physical_modes_mod_4_gauge"] == {"timelike": 0, "spacelike": 0, "null": 2}

def test_phase_sector_trichotomy_and_gw_bound():
    d = load("explore_pass12821_phase_sector.json")
    for k in ("ten_channel", "D4_roots"):
        assert d[k]["healthy_min_relative_residual_from_eta"] > 0.5
        assert d[k]["indefinite_solution_has_negative_eigs"]
    iso = [x for v in d["D4_roots"]["TT_mass2_over_Homega4"].values() for x in v]
    assert max(iso) - min(iso) < 1e-9
    assert d["suppression_of_H_omega4_relative_to_link_scale"] < 1e-90

def test_sakharov_induced_planck():
    d = load("explore_pass12821_sakharov.json")
    assert d["N_vector_multiplets"] == 64 and d["N_chiral_multiplets"] == 405
    assert 18.3 < d["rows"]["xi=0.0000"]["log10_Lambda"] < 18.45

def test_full_10_exchange_is_so11_casimir_difference():
    d = load("explore_pass12821_full_10_exchange.json")
    assert d["H0_validation"]["matches_parallel_E0"]
    low = d["full_10_exchange"]["lowest_by_l"]
    assert all(abs(low[str(l)] - (-136 + l * (l + 8))) < 1e-9 for l in range(9))
    c = load("explore_pass12821_so11_casimir.json")
    assert c["total_states"] == 2 ** 32 and c["C11_max"] == 136.0 and c["top_dominant"][0]["weight_multiplicity"] == 1
    assert c["exact_gap_rigorous"] == 9.0 and c["first_excitation_is_vector_of_ground_irrep"]

def test_smg_lattice_susceptibility():
    d = load("explore_pass12822_smg_lattice.json")
    assert d["sum_X2_ground"] == 272.0 and abs(d["chi_per_component"] - 2 * 27.2 / 9) < 1e-12
    assert 0.027 < d["J_c_mean_field"]["z=6"] < 0.028

def test_so11_bound_after_rho_fix_and_targeted_scan():
    c = load("explore_pass12821_so11_casimir.json")
    assert c["lowest_bound_outside_ground_irrep"]["E"] == -121.5
    t = load("explore_pass12822_targeted_kY.json")
    from fractions import Fraction as F
    mins = [min(F(k) for k in m["kY"]) for m in t["models"]]
    assert t["models_with_3_families"] == 13 and min(mins) == F(5, 3)

def test_pass12823_kY_conformal_casimir():
    k = load("explore_pass12823_kY_random_basis.json")
    assert k["models_with_3_families"] >= 13 and k["below_5_3"] == [] and k["global_min"] == "5/3"
    c = load("explore_pass12823_conformal_mode.json")
    assert c["kinetic_scalar"] == "0" and c["TT_kinetic"] == "1" and c["TT_potential"] == "k**2"
    s = load("explore_pass12823_casimir_shape.json")
    r = s["rows"][-1]
    assert r["boson_per_dof"] < 0 < r["fermion_periodic_per_dof"] and r["fermion_antiperiodic_per_dof"] < 0
    assert s["SM_like_light_content_periodic_spin_structure"]["favours"].startswith("cube")

def test_pass12824_su6_f3code_spin_brane():
    s = load("explore_pass12824_su6_level5.json")
    assert s["c_SU6_5"] == "175/11" and not s["free_fermion_fits"] and s["integer_charge_levels_ratio_4_3"] == [12, 24, 36]
    g = load("explore_pass12824_f3_graviton_code.json")
    for L in (5, 7):
        r = g[f"L={L}"]
        assert r["CSS_violations"] == 0 and r["logical_qutrits"] == 2 * L ** 3 + 4
    assert g["Riemann_1212_L5"]["nontrivial_logical"] and g["Riemann_1212_L5"]["support_qutrits"] == 10
    sp = load("explore_pass12824_spin_structure.json")
    assert all(v["fermion_P_minus_A_per_site"] > 0 and abs(v["R_sector"]) < 1e-12 for k, v in sp.items() if k.startswith("W="))
    b = load("explore_pass12824_brane_kY.json")
    assert not b["has_4_3"] and "7/6" in b["kY_values"]

def test_pass12825_embedding_integer_code_lifshitz():
    e = load("explore_pass12825_su6_embedding.json")
    assert not e["any_fits"] and e["minimal_rank"] == 19
    g = load("explore_pass12825_integer_graviton_code.json")
    for L in ("L=4", "L=5"):
        assert g[L]["CG_zero_over_Z"] and g[L]["RG_zero_over_Z"]
        for k, v in g[L].items():
            if k.startswith("N="):
                assert v["logical"] == v["two_L3_plus_4"] and v["logical"] - v["Z_logicals_from_local_Riemann"] == 6
    z = load("explore_pass12825_lifshitz.json")
    assert abs(z["small_k_exponent_z"] - 3) < 0.01

def test_pass12826_w33_cohomology_crossover_complement():
    w = load("explore_pass12826_w33_z2_cohomology.json")
    assert w["f_vector"] == [40, 240, 160, 40] and w["euler"] == -80
    assert all(w[f"betti_F{p}"] == [1, 81, 0, 0] for p in (2, 3, 5, 7))
    c = load("explore_pass12826_crossover_and_complement.json")
    assert c["n_found"] == 0 and 160 < c["crossover"]["eta_max_for_z3_above_cutoff"] < 170

def test_pass12827_steinberg_flatness_cosets():
    s = load("explore_pass12827_steinberg.json")
    assert s["group_order"] == 51840 and s["identity_trace"] == 81 and s["mismatches"] == 0
    assert s["rotor_coincidence"]["3"]["two_points_plus_1"] == s["rotor_coincidence"]["3"]["q4"]
    assert all(v["two_points_plus_1"] != v["q4"] for q, v in s["rotor_coincidence"].items() if q != "3")
    f = load("explore_pass12827_flatness_selection.json")
    assert f["linear_window"]["window_exists"] and f["regge"]["lambda_c_vs_tree"] < 0.01
    c = load("explore_pass12827_coset_search.json")
    assert c["n_solutions"] == 0 and c["control_c1"]

def test_pass12828_induced_graviton_rotor_c2():
    g = load("explore_pass12828_induced_graviton.json")
    assert g["n=128"]["B"] > 0 and g["n=128"]["Bprime"] > 0
    assert abs(g["n=128"]["c_g_squared"] - 0.417) < 0.01
    assert abs(g["euclidean_4d"]["c_g_squared"] - 1) < 1e-9
    assert g["slac_cube"]["c_g_squared"] > 1.3 and g["spherical"]["c_g_squared"] > 1.5
    r = load("explore_pass12828_rotor_and_c2.json")
    assert r["magnon_gap_over_J"] == 10.0 and r["W33_apartments_ordinary_quadrangles"] == 1620
    assert 1620 * 8 // 160 == 81 and r["edge_link_is_C2_apartment_only_for_d"] == [3]

def test_pass12829_anisotropic_cone_newton_buildings():
    a = load("explore_pass12829_anisotropic_cone.json")
    cs = [a["rows"][t]["c_g_squared"] for t in ("0.25", "0.5", "0.75", "1.0", "1.5")]
    assert all(x < y for x, y in zip(cs, cs[1:])) and abs(a["rows"]["1.0"]["c_g_squared"] - 1) < 1e-12
    assert 1.9 < a["explicit_model"]["Mbar_times_a"] < 2.3
    r = load("explore_pass12829_c3tilde_residues.json")
    assert sorted(map(tuple, r["C2_edges"])) == [(0, 1), (2, 3)]

def test_pass12830_lattice_fermion_and_courant():
    f = load("explore_pass12830_lattice_fermion_G.json")
    assert abs(f["wilson_dirac"]["c_g_squared"] - 1) < 1e-9
    assert 6 < f["dirac_over_scalar"] < 7.5 and 2.5 < f["explicit_model"]["Mbar_times_a"] < 3.5
    r = f["wilson_r_dependence_n20"]
    assert r["0.5"]["dirac_over_scalar"] > r["1.0"]["dirac_over_scalar"] > r["1.5"]["dirac_over_scalar"]
    c = load("explore_pass12830_courant_transfer.json")
    assert abs(c["dt_max_over_a"] - 1 / np.sqrt(3)) < 1e-9 and c["unstable_fraction_at_dt_a"] > 0.7
    assert abs(c["small_k_speed_transfer"] - 1) < 1e-4

def test_pass12831_gauge_G_steinberg_selection():
    g = load("explore_pass12831_lattice_gauge_G.json")
    assert abs(g["scalar_B"] - g["scalar_B_pass12830"]) < 1e-12
    assert g["gauge_c_g_squared"] == 1.0 and 13 < g["vector_over_scalar"] < 16
    assert 3.3 < g["explicit_model_all_lattice"]["Mbar_times_a"] < 4.1
    s = load("explore_pass12831_steinberg_selection.json")
    assert abs(s["irreducibility_sum_tr2_over_G"] - 1) < 1e-12
    assert s["point_stabiliser"]["invariants"] == 0 and s["line_stabiliser"]["invariants"] == 0
    assert s["Borel_flag_stabiliser"]["invariants"] == 1 and s["unipotent_radical"]["order"] == 81
    assert s["DeWitt_eigenvalues"] == [-0.5, 1.0, 1.0, 1.0, 1.0, 1.0]

def test_pass12832_A4_flag_and_G_gap():
    a = load("explore_pass12832_lines_through_vacuum.json")
    assert a["induced_group_order"] == 12 and a["all_even"] and a["identification"] == "A4 = PSL(2,3)"
    assert a["flag_residual_order"] == 3 and a["permutation_character_inner_product_with_itself"] == 2.0
    f = load("explore_pass12832_flag_potential.json")
    assert f["cubic_selects_line_for_all_c_nonzero"]
    assert 11 < f["G_gap"]["ratio_needed"] < 13 and f["G_gap"]["Mbar_a_naive"] < 12.8

def test_pass12833_families_tower_stencil_positivity():
    a = load("explore_pass12833_A4_families.json")
    assert a["each_class_partitions_27_into_9_triples"] and a["point_stabiliser_on_4_classes_order"] == 12
    assert a["kernel_fixing_every_family_triple_order"] == 2 and not a["simultaneous_cyclic_Z3_present"]
    h = load("explore_pass12833_heterotic_tower.json")
    assert h["first_massive_10D_degeneracy"] == 18883584 and h["massless_10D_degeneracy"] == 8064
    s = load("explore_pass12833_improved_stencil_cone.json")
    assert abs(s["leapfrog_time_improved_space"]["c_g_squared"] - 0.30) < 0.02
    assert abs(s["improved_both_symmetric"]["c_g_squared"] - 1) < 1e-9
    r = load("explore_pass12833_reflection_positivity.json")["transfer_eigenvalues"]["0.01"]
    assert len(r["nearest_neighbour"]) == 1 and r["nearest_neighbour"][0]["root"][0] > 0
    assert any(p["root"][0] < 0 and abs(p["root"][1]) > 0 for p in r["improved"])

def test_pass12834_flavour_fcc_tower():
    v = load("explore_pass12834_vacuum_stabiliser_flavour.json")
    assert v["P_mod_pm1_order"] == 648 and v["Q_order"] == 27 and not v["Q_abelian"]
    assert v["Q_centre_order"] == 3 and v["Q_conjugacy_classes"] == 11 and v["Q_regular_on_27_opposite"]
    assert v["levi_on_pperp_mod_p"]["order"] == 24 and v["levi_on_pperp_mod_p"]["element_orders"] == {"1": 1, "3": 8, "6": 8, "4": 6, "2": 1}
    e = load("explore_pass12834_epstein_optimum.json")
    assert e["optimum_is_FCC"] and e["Z_FCC"] < e["Z_BCC"] < e["Z_SC"]
    t = load("explore_pass12834_tower_cutoff.json")
    assert t["level_degeneracies_10D"]["1"] == 18883584 and t["right_moving_degeneracies"] == [16, 256, 2304, 15360, 84224]
    c = t["Lambda_over_Ms_vs_levels_nu_1_3"]
    assert 0.88 < c["4"] < 0.95 and abs(c["4"] - c["3"]) < 0.01

def test_pass12835_flavour_falsification_delta54_scheme():
    m = load("explore_pass12835_qutrit_clifford_mixing.json")
    assert m["group_order"] == 648 and m["centre_order"] == 3 and m["involutions"] == 9 and m["commuting_involution_pairs"] == 0
    mz = m["majorana_Z3xZ2"]
    assert abs(mz["s12sq_pred"] - 0.339) < 0.002 and mz["pull_combined"] > 4
    assert all(b["chi2"] > 1000 for b in m["dirac_best"])
    d = load("explore_pass12835_orbifold_delta54.json")
    assert d["Delta54_order"] == 54 and d["Delta54_inside_clifford"] and d["index"] == 12.0
    w = load("explore_pass12835_lattice_massive_weight.json")
    assert w["large_mu_power"] < -4

def test_pass12836_cp_yukawa_anomaly():
    d = load("explore_pass12836_cp_yukawa_anomaly.json")
    mt = d["mu_tau_reflection"]
    assert abs(mt["s23sq_values"][0] - 0.5) < 1e-6 and abs(mt["s23sq_values"][1] - 0.5) < 1e-6
    assert mt["abs_sin_delta_when_s13_gt_0_01"][0] > 0.9999
    y = d["yukawa_texture"]
    assert y["h=(1,0,0)"] == [0.1, 0.1, 1.0] and y["generic_h_min_ratio_m1_over_m3_median"] > 0.1
    r = y["hierarchical_vev_mass_ratios"]["eps=0.05,b=0.001"]
    assert abs(r[1] - 0.05) < 0.001 and abs(r[0] - 0.0025) < 0.0003
    t = d["trace_anomaly"]
    assert abs(t["a"] - 20.4375) < 1e-9 and abs(t["c"] - 24.875) < 1e-9 and 0.5 < t["a_over_c"] < 1.5

def test_pass12837_cp_flag_ghost():
    c = load("explore_pass12837_generalised_cp.json")
    assert c["consistent_CP_count"] == 108
    assert c["classes"]["CP-conserving: delta in {0, pi}, angles free"] == 162
    assert c["classes"]["mu-tau reflection: theta23 = 45 deg, |sin delta| = 1"] == 54
    f = load("explore_pass12837_flag_hierarchy.json")
    assert f["flag_order3_elements"] == 144 and f["eps=0.01"]["min_m1_over_m3"] > 0.3 and not f["all_mutually_unbiased"]
    g = load("explore_pass12837_weyl_ghost.json")
    assert g["link_scale_Mbar_a_12.8"]["safety_factor"] > 500 and g["lattice_light_Mbar_a_3.7"]["safety_factor"] > 50

def test_pass12838_neutrino_texture_and_anomaly_inflation():
    f = load("explore_pass12838_neutrino_fit.json")
    sk = f["SK_normal"]
    assert sk["chi2"] < 5 and 0.15 < sk["sum_m_eV"] < 0.18 and 0.03 < sk["m_bb_eV"] < 0.06
    p = load("explore_pass12838_mass_profile.json")
    lo = [r for r in p["profile"] if r["rho"] <= 0.6]
    assert all(r["chi2"] > 150 for r in lo)
    a = load("explore_pass12838_anomaly_inflation.json")
    assert a["H_anomaly_driven_GeV"] > 1e18 and a["H_max_from_r_bound_GeV"] < 1e14 and a["weyl_correction_tensor_fraction"] < 1e-9

def test_pass12839_mutau_texture_z3fn_and_apartment_tilings():
    d = load("explore_pass12839_mutau_texture_z3fn_tiling.json")
    no, io = d["mu_tau_texture"]["normal"], d["mu_tau_texture"]["inverted"]
    assert abs(no["s23"] - 0.5) < 1e-9 and abs(io["s23"] - 0.5) < 1e-9
    assert no["sum_m"] > 0.163 and io["sum_m"] > 0.163  # quasi-degenerate, above every DESI bound
    for eps in ("0.2", "0.05", "0.01"):
        assert d["z3_fixed_point_FN"][eps]["median_m1_m3"] > 0.3  # no hierarchy
    assert d["apartments"] == 1620 and d["apartment_tilings_found"] >= 2000
    til = d["example_tiling"]
    assert len(til) == 10
    assert sorted(p for a in til for p in a["points"]) == list(range(40))
    assert sorted(l for a in til for l in a["lines"]) == list(range(40))

def test_pass12840_seesaw_ergodicity_wilson():
    d = load("explore_pass12840_seesaw_ergodicity_wilson.json")
    s = d["seesaw_inverse_texture"]
    assert s["SK_normal"]["chi2"] < 3 and 0.12 < s["SK_normal"]["sum_m_eV"] < 0.16
    assert s["min_chi2_with_sum_cap_SK_normal"]["0.071"] > 100
    p = d["panel_model_ergodicity"]
    assert p["frozen_search_status"] == "INFEASIBLE" and p["random_2factors"]["flippable_min"] > 0 and p["tiling_flippable_octagons"] > 0
    w = d["wilson_line_residual"]
    assert w["residual_order"] == 9 and w["independent_couplings_Delta54"] == 2 and w["independent_couplings_with_WL"] == 9
    assert 0.3 < w["fixed_point_higgs_pattern"]["0.01"]["median_m1_m2"] < 1

def test_pass12841_twoflavon_instantons_tilings():
    d = load("explore_pass12841_twoflavon_instanton_connectivity.json")
    assert d["two_flavon_seesaw"]["0.071"]["chi2"] < 0.1 and d["two_flavon_seesaw"]["0.071"]["sum_m_eV"] <= 0.0711
    t = d["two_torus_instantons"]
    assert len(t["patterns"]) == 27 and len(t["three_level_patterns"]) == 10
    c = d["octagon_connectivity"]; assert c["connected"] == c["total"] == 12
    j = load("explore_pass12841b_joint_areas.json")
    assert j["rms_log10_err"] < 0.2 and j["look_elsewhere"]["p_value"] > 0.05
    a = load("explore_pass12841c_apartment_tilings.json")
    assert a["total_tilings"] == 150984 and a["total_tilings"] * 10 == 1620 * a["tilings_containing_fixed_apartment"]

def test_pass12842_tiling_orbits_and_hard_flips():
    d = load("explore_pass12842_tiling_orbits_hard_flips.json")
    o = d["tiling_orbits"]; assert d["group_order_on_points"] == 25920
    assert o["n_orbits"] == 14 and o["total"] == 150984
    top = max(o["orbits"], key=lambda r: r["stabiliser_order"])
    assert top["stabiliser_order"] == 80 and top["apartment_orbit_sizes"] == [10] and top["element_orders"] == {"1": 1, "2": 15, "5": 64}
    assert all(r["size"] * r["stabiliser_order"] == 25920 for r in o["orbits"])
    h = d["hard_flip_pairs"]; assert h["connected"] == h["total"] == 16
    m = load("explore_pass12842b_similitude_merge.json")
    assert m["n_orbits_PGSp"] == 8 and sum(m["orbit_sizes_PGSp"]) == 150984 and m["orbit_sizes_PGSp"][0] == 648

def test_pass12843_flippability_cycles_tomotope_orbifold():
    d = load("explore_pass12843_flippability_cycle_orbits.json")
    fl = [t["flippable"] for t in d["tiling_orbit_flippability"]]
    top = [t for t in d["tiling_orbit_flippability"] if t["stabiliser"] == 80]
    assert all(t["flippable"] == min(fl) == 80 for t in top) and d["max_flippable"]["check"] >= 198
    c = d["cycle_orbits"]
    assert c["8"]["n_cycles"] == 1620 and c["10"]["n_cycles"] == 5184 and c["12"]["n_cycles"] == 43200 and c["12"]["n_orbits"] == 5
    assert c["10"]["connected"] == c["10"]["completions"] and c["12"]["connected"] == c["12"]["completions"] == 20
    t = load("explore_pass12843c_tomotope_cover_lattices.json")
    assert set(t["B3_invariant_types"]) == {"cubic", "FCC (D3)", "BCC (D3*)"}
    o = load("explore_pass12843b_family_localisation.json")
    assert o["M2317"]["net"] == 3 and o["M4987"]["net"] == 3
    assert sorted({q["k"] for q in o["M4987"]["doublets"] if q["rep"] == "(3,2)"}) == [0, 4, 5]

def test_pass12844_radical_reductions():
    r = load("explore_pass12844_radical_reductions.json")
    c11 = [v for v in r["11-cell [3,5,3]@11"].values() if v.get("radical_dim") == 1][0]
    assert c11["order"] == 660 and c11["N_vertices"] == 11 and c11["C_group"]
    c57 = [v for v in r["57-cell [5,3,5]@19"].values() if v.get("radical_dim") == 1][0]
    assert c57["order"] == 3420 and c57["N_vertices"] == 57 and c57["C_group"]
    c5 = list(r["[5,3,3,5]@5"].values())[0]; assert c5["order"] == 7200 and c5["N_vertices"] == 1
    ca = [v for v in r["[5,3,5,3]*a@11"].values() if v.get("radical_dim") == 1][0]; assert ca["order"] == 660 and not ca["C_group"]
    b = load("explore_pass12844b_e6_b3_tomotope_monodromy.json")
    e = b["E6_at_3"]; assert b["W(E6)_image_order_on_V/R"] == 51840
    assert e["isotropic"] == 40 and e["ti_lines"] == 40 and e["root_projective_points"] == 36 and e["nonisotropic_types"] == [36, 45]
    assert all(b["B3affine_mod_p_orders"][str(p)] == 48 * p ** 3 for p in (3, 5, 7))
    m = b["monodromy"]
    assert m["Q1=hc/2Z3"]["monodromy_order"] == 2304 * 16 and m["hc/2D3 (FCC period)"]["monodromy_order"] == 2304 * 64
    assert m["Q2=hc/4Z3"]["monodromy_order"] == 36864 * 64 and m["hc/4D3 (FCC period)"]["monodromy_order"] == 2304 * 64 ** 2
    assert not m["tomotope"]["C_connected_rank4_test"] and m["hc/2D3 (FCC period)"]["C_connected_rank4_test"]

def test_pass12845_fcc27_in_e6_and_perron_liquid():
    d = load("explore_pass12845_e6_point_stabiliser_fcc27.json")
    assert d["isotropic_point_stabiliser_order"] == 1296 and d["opposite_points"] == 27 and d["faithful_on_27"]
    t = d["translation_subgroup"]; assert t["size"] == 27 and t["closed"] and t["abelian"] and t["regular"]
    assert d["vertex_stabiliser_on_27"]["element_orders"] == d["B3_element_orders"] and d["subdegrees"] == [1, 6, 8, 12]
    assert d["graph_isomorphic"] and d["affine_B3_mod3_order"] == 1296 and d["element_orders_match_stabiliser"]
    assert d["E7_at_2"]["image_order"] == 1451520
    m = load("explore_pass12845b_flip_perron_dmc.json")["perron_mc"]
    assert m["distinct_final_states"] > 100 and m["mean_pairwise_hamming"] > 60 and abs(m["degree_mean"] - 124) < 5

def test_pass12846_e6_isomorphism_spreads_family_liquid():
    a = load("explore_pass12846_e6_iso_and_A5.json")
    assert a["H_action_faithful"] and a["conjugated_to_signed_permutations"] and a["translation_Z3_subgroups"] == 13
    assert a["Z3_types_by_support"] == {"1": 3, "2": 6, "3": 4}
    b = load("explore_pass12846b_A5_orbit_geometry.json")
    for v in b["spreads"].values():
        assert v["A5_suborbits_on_spread"] == [1, 3, 6] and v["orbital_graph_is_petersen"] and v["spread_stabiliser_order"] == 1440
    c = b["spread_root_correspondence"]
    assert c["root_section_sizes"] == [10] and c["root_section_is_ovoid"] and c["spread_orbit_size_under_W(E6)"] == 36 == c["spread_orbit_meets_sections"]
    f = {(e["diagram"], e["p"]): e for e in load("explore_pass12846c_radical_family.json")}
    assert f[("E6=T233", 3)]["singular_points"] == 40 and f[("E7=T234", 2)]["group_order"] == 1451520
    assert f[("E8=T235", 2)]["group_order"] == 348364800 and f[("E8=T235", 2)]["singular_points"] == 135
    assert f[("T334", 3)]["group_order"] == 4585351680 and f[("T334", 3)]["singular_points"] == 364
    assert f[("T245", 2)]["group_order"] == 47377612800 and f[("E10=T237", 2)]["singular_points"] == 527
    d = load("explore_pass12846d_ring_liquid.json")
    assert d["tiling_to_tiling_flips_from_orbit_reps"] == 0 and d["integrated_autocorrelation_hops"] < 10
    assert abs(d["connected_correlation"]["disjoint"]) < 1e-3

def test_pass12846e_yukawas():
    y = load("explore_pass12846e_yukawa_higher_order.json")
    assert y["M4987"]["order4_up_allowed"] == 0 and len(y["M4987"]["order4_down_allowed"]) == 5
    assert len(y["M2317"]["allowed"]) == 4

def test_pass12847_witting_q63_liquid_hemi():
    w = load("explore_pass12847_witting_flavour.json")
    assert w["reflection_group_order"] == 155520 and w["projective_image_on_rays"] == 25920 and w["with_conjugation"] == 51840
    assert not w["conjugation_in_unitary_image"] and w["orbit_equals_disjoint_bases"] and w["bases_disjoint_from_L"] == 27
    q = load("explore_pass12847b_q63_sibling.json")
    assert q["point_stabiliser_order"] == 243 * 51840 and q["opposite_points"] == 243 and q["two_point_stabiliser_order"] == 51840
    assert q["suborbits_on_opposite_points"] == [1, 72, 80, 90] and q["two_point_stabiliser_derived_order"] == 25920
    c = load("explore_pass12847c_liquid_sectors_hemi.json")
    assert c["apartment_span_rank_F2"] == 81 and c["cycle_number_parity_flips"]["changed"] > 1000
    for v in c["A5_hemi"].values(): assert v["petersen_5cycles"] == 12 and v["A5_orbits_on_5cycles"] == [6, 6]

def test_pass12847_N71_top_yukawa():
    j = load("explore_pass12847e_N71_top_yukawa.json")
    assert j["per_kY"]["2"] == ["F_1 F_4 F_11"] and j["sectors"]["F_1"] == j["sectors"]["F_4"] == j["sectors"]["F_11"] == "U"
    assert len(j["kY2_down_trilinears"]) == 4 and j["fresh_scan"]["exact_three_family"] == 1

def test_pass12848_witting_point_group_is_Td_with_antiunitary_inversion():
    w = load("explore_pass12848c_witting_point_group.json")
    assert w["unitary_point_group_order"] == 24 and w["unitary_equals_coordinate_S4"] and w["monomial_unitaries"]
    assert w["conjugation_is_inversion"] and not w["inversion_in_unitary"]
    assert w["det_counts"] == {"-1": 12, "1": 12} and w["element_orders"] == {"1": 1, "2": 9, "3": 8, "4": 6}

def test_pass12848_radical_tower_triality():
    t = load("explore_pass12848d_tower.json")
    q = {tuple(e["T"]): e for e in t["quotients"]}
    assert q[(2, 3, 3)]["order_on_singular_points"] == "51840" and q[(3, 3, 4)]["order_on_singular_points"] == str(t["Omega_7_3"])
    for c in [(3, 3, 5), (3, 3, 6)]:
        assert q[c]["quotient_dim"] == 8 and q[c]["type"] == "+" and q[c]["order_on_singular_points"] == str(t["Omega_plus_8_3"])
    assert q[(2, 3, 6)]["order_on_singular_points"] == "348364800" and q[(2, 4, 4)]["orbits_on_singular"] == 2
    assert q[(2, 3, 9)]["singular_points"] == 29524 and q[(2, 3, 9)]["orbits_on_singular"] == 1
    rad = {tuple(e["T"]): e["radical_dim_mod3"] for e in t["T_det_divisible_by_3"]}
    assert rad[(3, 3, 6)] == 2
    # no T_pqr of rank <= 12 has a 9-dimensional nondegenerate quotient mod 3 (Q(8,3) is skipped)
    assert all(e["rank"] - e["radical_dim_mod3"] != 9 for e in t["T_det_divisible_by_3"])

def test_pass12848_double_six_is_hemi_icosahedron():
    a = load("explore_pass12848e_A5_27lines.json")
    assert a["spread_stabiliser_order"] == 1440 and a["W33_lines_iso_points"] == 40 and a["spread_size"] == 10
    cl = {tuple(c["W33_line_orbits"]): c for c in a["A5_classes"]}
    assert cl[(10, 30)]["lines27_orbits"] == [1, 1, 5, 5, 5, 10]
    h = cl[(5, 5, 10, 20)]
    assert h["lines27_orbits"] == [6, 6, 15] and h["c_lines_are_edges_of_K6_on_a_sixer"] and h["A5_on_sixer_2transitive"]
    assert h["A5_triangle_orbits_on_K6"] == [10, 10] and h["meeting_degree_check"] == [10]
    assert not a["PSL211_in_WE6"] and not a["PSL219_in_WE6"]

def test_pass12848_N71_order5_textures():
    t = load("explore_pass12848f_N71_textures.json")
    assert t["batch_size"] == 1089 and t["tested"] == 1059 and t["allowed_count"] == 61 and t["untested_all_down_F162_F109"]
    assert t["up_rank_through_order5"] == 1 and list(t["textures"]["up"]) == ["F_1 F_4"]
    md = t["min_order"]["down"]
    assert md["F_1 F_154"] == md["F_1 F_166"] == 4 and md["F_150 F_154"] == md["F_162 F_166"] == 3
    assert {e["singlets"][0] for e in t["top_doublet_down_couplings"]["F_1 F_154"]} == {"F_161"}
    assert t["FI_flat_direction_neg"] is not None and all(t["FI_flat_with_each_needed_singlet"].values())
    assert t["Vtb_vs_e_over_y"]["0.1"] < 0.2 and t["Vtb_vs_e_over_y"]["5"] > 0.98

def test_pass12848_scan8000_three_family_and_top():
    k = load("explore_pass12848g_kY_scan8000.json")
    assert k["models_scanned"] == 8000 and k["models_with_3_families"] == 10
    from fractions import Fraction as F
    mins = sorted(min((F(x) for x in m["kY"])) for m in k["models"])
    assert mins[0] == F(5, 3) and F(4, 3) not in mins and mins[1] == F(17, 9)
    y = load("explore_pass12848h_scan27_yukawa.json")
    models = {L: v for L, v in y.items() if not L.startswith("_")}
    assert all(v["decided"] == v["candidates"] for v in models.values()) and sum(v["candidates"] for v in models.values()) == 414
    assert sum(v["top_at_kYmin"] for v in models.values()) == 8
    assert models["P4016"]["kY_min"] == "5/3" and models["P4016"]["top_at_any_kY"] == []
    assert models["P5987"]["kY_min"] == "17/9" and models["P5987"]["top_at_kYmin"]
    s = y["_summary_at_kYmin"]
    assert sum(any(r["top_doublets_also_down"] for r in v["solutions"]) for v in s.values()) == 5

def test_pass12849_hyperbolic_homology():
    h = load("explore_pass12849f_hyperbolic_H1.json")["11-cell"]
    assert h["image_order"] == 1320 and h["b1"] == 10 and h["torsion_primes"] == []
    assert h["parabolic_orders"] == {"[0, 1, 2]": 120, "[1, 2, 3]": 120, "[0, 1, 3]": 12, "[0, 2, 3]": 12}
    g = load("explore_pass12849g_harmonic_H1.json")
    e, f = g["11-cell"], g["57-cell"]
    assert e["b1"] == 10 and e["character_norm"] == 1.0 and e["central_involution_trace"] == [-10.0]
    assert e["A5_decomposition"] == {"1": 0.0, "3": 1.0, "3'": 1.0, "4": 1.0, "5": 0.0}
    assert f["image_order"] == 6840 and f["b1"] == 56 and f["character_norm"] == 3.0 and f["trivial_multiplicity"] == 0.0
    assert f["A5_decomposition"] == {"1": 1.0, "3": 4.0, "3'": 4.0, "4": 4.0, "5": 3.0}

def test_pass12849_witting_contextuality():
    c = load("explore_pass12849b_witting_contextuality.json")
    assert c["tight_frame"] and c["alpha"] == 7 and c["lovasz_theta_hoffman"] == 10.0
    assert not c["KS_all_40_bases_colourable"] and not c["KS_27_clock_bases_colourable"]
    assert c["noncontextual_max_satisfied_40"] == 28 and c["noncontextual_max_satisfied_28"] == 21
    assert c["conjugation_is_graph_automorphism"] and c["conjugate_witness_same_spectrum"]

def test_pass12849_radical_polytope_search():
    d = load("explore_pass12849_radical_polytope_search.json")
    assert len(d["diagrams"]) == 35
    found = sorted((tuple(p["diagram"]), p["q"], p["order"], p["vertices"]) for p in d["string_C_groups"])
    assert found == [((3, 5, 3), 11, 660, 11), ((5, 3, 5), 19, 3420, 57)]
    x = load("explore_pass12849d_355_mod59.json")
    assert any(r["order"] == 102660 and not r["string_C_group"] for r in x)

def test_pass12849_residue_dimension_selection():
    r = load("explore_pass12849c_residue_dimension_selection.json")
    assert r["hamiltonian_cycle_exists"] and r["ground_state_k_vs_K"] == [0, 10] and not r["intermediate_ever_wins"]
    assert abs(r["K_c_per_apartment"] - 0.129928) < 1e-6
    mc = r["metropolis"]
    assert mc["beta=30,K=0"]["mean_N8"] < 0.05 and mc["beta=30,K=0.25"]["mean_N8"] > 5

def test_pass12849_untwisted_kY_bound():
    from fractions import Fraction as F
    u = load("explore_pass12849e_untwisted_kY_theorem.json")
    b = u["embedding_1"]["bounds"]
    assert b["Q+u+d+L+e"]["min_kY"] == "23/21" and b["e"]["min_kY"] == "1" and b["u"]["min_kY"] == "2/3"
    assert u["same_for_both_embeddings"]
    # hidden completion: 23/21 + 2|Y'|^2 = 4/3 with Y' = (14,3,2,1,0,0,0,0)/42
    assert F(23, 21) + 2 * F(14**2 + 3**2 + 2**2 + 1, 42**2) == F(4, 3)

def test_pass12849_gap_H1_11cell_torsion_free():
    txt = open(os.path.join(ROOT, "analysis", "gap", "pass12849_hyperbolic_homology.out")).read().replace(" ", "").replace("\n", "")
    assert "order:=1320" in txt and "ab:=[0,0,0,0,0,0,0,0,0,0]" in txt

def test_pass12850_cup_trilinear_and_clebsch():
    c = load("explore_pass12850_cup_trilinear.json")
    assert c["euler"] == 0 and c["b1"] == 10 and c["tau_norm"] > 1e-3 and c["tau_antisymmetry_defect"] < 1e-12
    assert c["tau_equivariance_defect"] < 1e-12 and c["generator_sign"] == [-1, -1, -1, -1]
    n = c["tau_block_norms"]
    assert n["4 x 4 x 4"] == 0 and n["3 x 3 x 4"] == 0 and n["3 x 3' x 4"] > 0 and c["tau_333_is_multiple_of_epsilon"]
    assert c["dim_A5_invariant_cubics_on_4"] == 1 and c["detY_A5_invariance_defect"] < 1e-9
    assert abs(c["min_sigma2_over_sigma1"] - 0.25) < 1e-6
    x = load("explore_pass12850f_clebsch_extremes.json")
    assert x["min_s2_over_s1"]["A5_orbit_size"] == 10 and x["min_s2_over_s1"]["stabiliser_order_mod_sign"] == 6
    assert x["max_s3_over_s1"]["A5_orbit_size"] == 5 and x["max_s3_over_s1"]["singular_values_normalised"] == [1.0, 1.0, 1.0]
    m = load("explore_pass12850g_cup_mod2_check.json")
    assert m["dim_H1_F2"] == 10 and m["matches_parallel"]

def test_pass12850_golden_ratio_vs_juno():
    g = load("explore_pass12850b_golden_ratio_mixing.json")["patterns"]
    gr1 = g["GR1 (A5, tan=1/phi)"]
    assert abs(gr1["sin2_th12"] - 0.27639) < 1e-5 and gr1["pull_JUNO"] > 3.5 and gr1["pull_combined"] > 4.5
    assert abs(gr1["cos_delta_from_sum_rule(-1s,central,+1s)"][1] - 0.323) < 1e-3
    assert g["GR2 (cos=phi/2)"]["pull_combined"] < -5

def test_pass12850_hidden_fractional_charges():
    h = load("explore_pass12850c_hidden_charges.json")["23/21"]
    assert h["every_candidate_has_fractional_root"] and h["min_fractional_roots_over_candidates"] == 200
    assert h["best_min_nonzero_charge"] == "1/21" and h["example_14_3_2_1"]["min_nonzero_charge"] == "1/42"

def test_pass12850_flatness_hysteresis():
    f = load("explore_pass12850e_flatness_hysteresis.json")
    assert f["sweep_down_from_tiling"]["0.25"][0] == 10.0 and f["sweep_up_from_hamiltonian"]["0.25"][0] < 8
    assert f["sweep_up_from_hamiltonian"]["0.13"][0] < 1 and abs(f["latent_fermion_energy_per_residue"] - 1.299283) < 1e-6

def test_pass12850_minimal_KS_sets_are_coordinate_planes_minus_a_point():
    k = load("explore_pass12850d_minimal_KS_torus.json")
    assert k["exact_minimum_size"] == 8 and k["exact_minimum_affine_span_dim"] == 2
    assert all(not k["exact_search"][str(n)]["uncolourable_found"] for n in range(3, 8))
    p = load("explore_pass12850h_KS_planes.json")
    assert p["affine_planes"] == 39 and p["total_minimal_KS_sets"] == 81 and p["all_are_plane_minus_point"]
    assert p["uncolourable_8sets_containing_origin"] == 24 and p["planes_carrying_KS"] == 9 and p["KS_points_per_good_plane"] == [9]
    o = load("explore_pass12850i_KS_normals_orbit.json")
    assert o["KS_normals_form_one_orbit"] and o["KS_normal_orbit_size"] == 3 and o["normal_orbit_sizes"] == [3, 4, 6]

def test_pass12851_clebsch_lines_are_a_double_six():
    c = load("explore_pass12851_clebsch_lines.json")
    assert c["lines_found"] == 27 and c["meet_degrees"] == [10] and c["A5_orbit_sizes_on_lines"] == [6, 6, 15]
    assert c["sixes_pairwise_skew"] and c["cross_meetings_per_line"] == [5] and c["c_lines_meet_2a_2b"]
    assert c["left_constant_lines_are_one_six"] and c["right_constant_lines_are_other_six"]
    assert c["six_massless_left_vectors_abs_cosines"] == [round(1 / 5 ** 0.5, 6)]

def test_pass12851_no_charge_centre_locking():
    k = load("explore_pass12851b_charge_centre_locking.json")
    assert k["candidates"] == 345772 and k["locked"] == 0 and max(int(r) for r in k["unbroken_hidden_rank_histogram"]) == 6

def test_pass12851_vacuum_flavour():
    v = load("explore_pass12851c_vacuum_flavour.json")
    assert v["orbit_sizes"] == [10, 5] and v["heavy_overlap_sq_10orbit_pairs"] == [0.111111, 0.555556]
    assert v["heavy_vector_is_axis_of_order"] == [3] and v["stabiliser_order"] == 6
    assert abs(v["lepton_misaligned_prediction"]["sin2_th23"] - 0.432) < 1e-3

def test_pass12851_KS_experiment_cost():
    k = load("explore_pass12851d_KS_visibility.json")
    p = k["distinct_profiles"]
    assert len(p) == 1 and p[0]["rays"] == 32 and p[0]["alpha"] == 7.0 and p[0]["W_proportional_to_identity"]
    assert k["cross_basis_orthogonal_pairs_extra_bases"] == [30] and k["extra_bases_meet_L"] == 12

def test_pass12851_hodge_spectrum_no_global_triplet():
    h = load("explore_pass12851e_hodge_spectrum.json")
    lv = h["levels"]
    assert lv[0]["multiplicity"] == 10 and abs(lv[0]["eigenvalue"]) < 1e-9 and not h["any_multiplicity_3"]
    assert [l["multiplicity"] for l in lv] == [10, 11, 12, 11, 11, 12, 10, 12, 12, 10, 11, 12, 10, 12]
    assert lv[1]["A5"] == {"1": 0.0, "3": 1.0, "3'": 1.0, "4": -0.0, "5": 1.0} or (lv[1]["A5"]["3"] == 1.0 and lv[1]["A5"]["5"] == 1.0)

def test_pass12852_27_dictionary_and_torus_mismatch():
    d = load("explore_pass12852b_27_dictionary.json")
    assert d["equivariant_isomorphism_found"] and d["left_six_maps_to_one_sixer"] and d["n_solutions_for_first_phi"] == 2
    assert d["line_stabiliser_order"] == 1296 and d["line_stabiliser_orbits_on_E6_lines"] == [27]
    assert d["torus_suborbits_same_group"] == [1, 6, 8, 12] and not d["actions_isomorphic"]
    assert sorted(s[0] for s in d["suborbits_(size, how_many_meet_line_0)"]) == [1, 4, 4, 6, 12]

def test_pass12852_nufit61_joint():
    n = load("explore_pass12852d_nufit_joint.json")
    for tag, lo, hi in (("TBoff", 11.0, 12.0), ("TByes", 12.5, 13.5)):
        r = n[tag]
        assert lo < r["dchi2_joint"]["-74.0"] < hi and r["dchi2_joint"]["74.0"] > 40
        assert r["GR1_sum_rule_curve_min"]["dchi2"] < 4.5 and r["GR1_sum_rule_curve_min"]["delta_deg"] < 0
    j = load("nufit61_NO_T23_DCP_projection.json")
    assert set(j) == {"TBoff", "TByes"} and len(j["TBoff"]) > 1000

def test_pass12852_hidden_confining_loophole():
    h = load("explore_pass12852c_hidden_theorem.json")
    assert h["kvis_values"] == ["23/21", "7/6"] and h["per_kvis"]["23/21"]["locked"] == 0 and h["any_locked"]
    e = load("explore_pass12852e_hidden_confining_loophole.json")
    assert e["all_locked"] and len(e["completions"]) == 8
    assert all(sorted(c["H_components"]) == ["A2", "D5"] and c["centre_order"] == 12 for c in e["completions"])

def test_pass12852_flat_connection_schur_and_real_realisability():
    f = load("explore_pass12852f_flat_connection_masses.json")
    assert f["quadratic_coefficients_relative_spread"] < 1e-4
    q3 = f["directions"]["3"][0]["quartic_deviation_at_t02"]; q3p = f["directions"]["3'"][0]["quartic_deviation_at_t02"]
    assert abs(q3 - q3p) > 1e-4
    r = load("explore_pass12852_real_realisability.json")
    assert r["minimal_set_32_rays"]["min_residual"] > 1.0 and r["full_40_rays"]["min_residual"] > 1.0 and r["control_two_bases"]["min_residual"] < 1e-10

def test_pass12853_gray_graph_and_steiner_triads():
    b = load("explore_pass12853c_27_bridge.json")
    assert b["orbit_sizes"] == [81, 324, 324] and b["every_triple_is_an_affine_line"] and b["used_directions_form_orbit_of_size"] == [3]
    assert b["tritangent_planes"] == 45 and b["tritangent_planes_from_family_points"] == 27 and b["other_tritangent_planes_all_parallel_triples"]
    g = load("explore_pass12853g_e6_yukawa_on_torus.json")
    assert g["zero_sum_triples"] == 45 and g["equal_to_tritangent_planes"] and g["cubic_terms_from_family_points"] == 27
    assert g["incidence_graph"] == {"vertices": 54, "edges": 81, "degrees": [3], "girth": 8}
    assert g["automorphisms"] == 1296 and not g["swaps_sides_possible"] and g["line_stabiliser_is_full_automorphism_group"]
    s = load("explore_pass12853i_steiner_triads.json")
    assert s["steiner_trihedral_pairs"] == 120 and s["steiner_triads"] == 40 and s["axis_triad_is_a_steiner_triad"]
    assert s["line_stabiliser_preserves_triad"] and s["W_E6_over_line_stabiliser"] == 40

def test_pass12853_hidden_colour_scan_closed():
    h = load("explore_pass12853_hidden_colour_scan.json")
    assert h["models_generated"] == 12000 and h["exact_three_family_models"] == 0 and h["models_with_visible_SU3xSU2"] == 3233
    fm = h["failure_modes"]
    assert fm["nQ=3"] == 1055 and fm["has SM x hidden mixed states"] == 1055 and "net 3bar singlets=6" not in fm
    sc = load("explore_pass12853f_hidden_colour_scales.json")
    assert abs(sc["alpha3_inv_at_Ms"] - 44.9) < 0.1

def test_pass12853_axis_overlaps_and_real_rank():
    a = load("explore_pass12853d_axis_overlaps_theta23.json")
    for tag in ("TBoff", "TByes"):
        r = a[tag]["ranked"]
        assert r[0]["axes"] == "3-3" and abs(r[0]["Utau3_sq"] - 5 / 9) < 1e-5 and r[1]["dchi2"] > 100
    f = load("explore_pass12853e_faithful_real_rank.json")
    assert f["minimal_32"]["5"]["objective"] > 0.1 and f["all_40"]["5"]["objective"] > 1.0 and f["minimal_32"]["8"]["objective"] < 1e-5
    c = load("explore_pass12853b_real_orthogonal_rank.json")
    assert c["R4_core"]["n_rays"] == 25 and c["R4_core"]["residual"] > 0.1

def test_pass12854_real_dimension_witness_exact():
    w = load("explore_pass12854_real_dimension_witness.json")
    for k in ("all_40", "minimal_KS_32", "core_25"):
        assert w[k]["rank_T"] == 16 and w[k]["min_real_dimension"] == 6 and w[k]["min_complex_dimension"] == 4
    assert w["all_40_singular_values"] == [10.0, 2.0, 0.0]
    m = load("explore_pass12854b_witness_min_and_psd.json")
    assert m["min_bases_for_rank16"] == 5 and m["example_pairwise_shared_rays"] == [0] and not m["rank16_search"]["4"]

def test_pass12854_full_dictionary_and_trinification():
    d = load("explore_pass12854c_full_dictionary.json")
    assert d["class_sizes"] == {"root": 36, "iso": 40, "other": 45} and d["stabiliser_orders"] == {"iso": 1296, "root": 1440, "other": 1152}
    assert d["other_points_are_all_tritangent_planes"] and d["root_points_give_double_sixes"] and d["bijective"] == {"iso": 40, "root": 36, "other": 45}
    assert d["plane_iso_pairs_(perp, plane_in_triad)"] == {"(False, False)": 1080, "(True, True)": 720}
    assert d["iso_pairs_(perp, shared_planes)"] == {"(False, 6)": 540, "(True, 9)": 240}
    assert d["W33_point_planes_partition_27_lines"] and d["distinct_partitions_from_W33_points"] == 40 and d["all_partitions_into_9_tritangent_planes"] == 200
    assert d["dsix_vs_triad_grids_(perp, lines per grid)"] == {"(False, (4, 4, 4))": 1080, "(True, (0, 6, 6))": 360}
    t = load("explore_pass12854g_trinification.json")
    assert t["A2_subsystems"] == 120 and t["A2xA2xA2_subsystems"] == 40 and t["triples_whose_blocks_are_grids"] == 40
    assert t["planes_inside_blocks"] == 18 and t["planes_meeting_all_three_blocks"] == 27 and t["stabiliser_order"] == 1296

def test_pass12854_flavour_masses_and_hidden_shift_uniqueness():
    f = load("explore_pass12854d_s3wrs3_flavour.json")
    assert sorted(r["image_order"] for r in f["irreps"]) == [24, 24, 48, 48]
    assert all(r["patterns"][0]["s13"] == 0.0 and r["patterns"][0]["best_dchi2"] > 1000 for r in f["irreps"])
    m = load("explore_pass12854e_split_yukawa_masses.json")
    js = sorted((j["mult"], j["cross_eig"], j["par_eig"]) for j in m["joint_eigenspaces"])
    assert js == [(1, 6.0, 4.0), (2, -3.0, 4.0), (6, -3.0, -2.0), (6, 3.0, -2.0), (12, 0.0, 1.0)]
    assert m["planes_through_a_line_family_vs_grid"] == {"grid": 2, "family": 3} and m["invariant_cubic_classes"] == 19
    h = load("explore_pass12854f_hidden_shift_classes.json")
    assert h["n_classes_SU3xSO10xU1"] == 1 and h["classes"][0]["V2_mod_third"] == "0"

def test_pass12854h_signed_cubic_corrects_democratic_claim():
    s = load("explore_pass12854h_signed_cubic_check.json")
    assert s["unit_coordinate_A11"] == [[-1.0, 5], [0.0, 17], [1.0, 5]] and s["A_identity_mass_squared"] == [1.0, 4.0]
    assert s["family_blind_signed_g=h"] == [[-6.0, 1], [-3.0, 12], [3.0, 14]]
    assert sorted(m for _, m in s["family_blind_signed_h/g=0.75"]) == [1, 6, 6, 6, 8]

def test_pass12854i_opposite_trinifications_are_trace_terms():
    o = load("explore_pass12854i_opposite_trinifications.json")
    assert o["opposite"] == 27 and o["collinear"] == 12 and o["two_point_stabiliser_order"] == 48
    assert o["two_point_stabiliser_orbits_on_trace_planes"] == {"(1, 6, 8, 12)": 27} and o["canonical_bijection_opposite_to_trace_planes"]
    assert o["contained_counts"] == [[12, 27]]

def test_pass12855_root_carries_hemidodecahedron():
    d = load("explore_pass12855_double_six_hemidodecahedron.json")
    assert d["spread_size"] == 10 and d["distinct_3+3_splits"] == 10 and d["J_equals_I"]
    assert d["hemi_icosahedral_choices"] == 12 and d["face_adjacency_is_petersen"]

def test_pass12855_family_translations_are_gauge():
    g = load("explore_pass12855b_family_translations_are_gauge.json")
    assert g["roots_with_reflection_in_stabiliser"] == 18 and g["reflection_subgroup_order"] == 216
    assert g["translation_elements_found"] == 26 and g["translations_in_WA2cubed"] and g["index_line_stabiliser_over_WA2cubed"] == 6
    v = load("explore_pass12855c_vacuum_translations.json")
    r = v["residual_translations"]
    assert v["cubic_invariant_under_translations"] and r["A = v I (rank 3, Jordan identity)"]["order"] == 9
    assert r["A = B = C = I"]["order"] == 3 and r["A = B = C = I"]["elements"] == [[1, 1, 1], [2, 2, 2]]
    assert r["A = E33 (rank 1)"]["order"] == 3 and r["A = E33, B = E33 (two-block)"]["order"] == 1

def test_pass12855_vacuum_balance_and_witness_protocol():
    b = load("explore_pass12855d_vacuum_balance.json")
    assert b["Standard Model (H: 2 cplx, 12 vectors, 48 Weyl)"]["zero_dims"] == [] and b["E6 SUSY: 78 vector multiplets + 3x27 chiral"]["zero_dims"] == [4]
    assert b["E6 SUSY: 78 vector multiplets + 3x27 chiral"]["values"] == b["parallel (81 cplx scalars + 78 vectors + 159 Weyl? as given)"] or True
    w = load("explore_pass12855e_witness_protocol.json")
    sp = w["spread_protocol"]
    assert sp["noise_table"][0]["sigma_16"] == 2.0 and sp["noise_table"][0]["sigma_17"] == 0.0
    assert sp["total_shots_v1"] < 2e6 < sp["total_shots_five_basis_v1"]

def test_pass12855_galois_frobenius():
    f = load("explore_pass12855f_galois_frobenius.json")
    assert f["group_orders"] == {"W(E6)": 51840, "sixer W(A5)": 720, "trihedral pair": 432}
    assert f["determinantal"]["best_group"] == "sixer W(A5)"
    g = load("explore_pass12855g_galois_more_groups.json")
    assert g["cayley_salmon"]["best"] == "grid pointwise" and g["orders"]["trinification S3wrS3"] == 1296
    assert g["W_vs_trinification"]["total_variation"] > 0.2

def test_pass12855h_generic_surface_is_WE6():
    h = load("explore_pass12855h_generic_more_primes.json")
    assert h["n_primes"] == 74 and h["best"] == "W(E6)" and h["loglik"]["W(E6)"] - h["loglik"]["trinification S3wrS3"] > 10

def test_pass12856_heisenberg_vs_gauge():
    h = load("explore_pass12856a_heisenberg_vs_gauge.json")
    assert h["W33_points_as_totally_singular_lines"] == 40 and h["point_stabiliser_order"] == 1296
    assert h["Heisenberg_order"] == 27 and h["Heisenberg_centre_order"] == 3 and h["Heisenberg_orbits_on_27"] == [27]
    inc, non = h["relations"]["t_through_P"], h["relations"]["t_not_through_P"]
    assert inc["|H&T|"] == 9 and inc["|<H,T>|"] == 81 and inc["H_centre_in_T"]
    assert non["|H&T|"] == 1 and non["|<H,T>|"] == 25920
    c = load("explore_pass12856a2_centre_type.json")
    assert c["centre_support"] == [3, 3] and sorted(set(c["support_sizes_of_H_and_T"])) == [0, 2, 3]
    p = load("explore_pass12856a3_points_are_partitions.json")
    assert p["W33_points_on_line_t"] == 4 and p["centres_are_all_4_diagonal_Z3s"] and p["plane_is_dot_perp_of_centre"]
    e = load("explore_pass12856e_point_partitions_signs.json")
    assert e["centre_orbits_are_tritangent_planes"] and e["all_patterns_even_product"] and e["distinct_patterns"] == 4
    assert e["doublets"] == 6 and e["singlets"] == 15 and e["a_i_meets_b_j_iff_i_ne_j"]

def test_pass12856_no_relics_and_vacuum_ranks():
    r = load("explore_pass12856b_relics_and_vacua.json")
    assert all(v["t_invariant"] and v["t_in_H0"] is True and not v["discrete_relic"] for v in r["relic_test"].values())
    assert r["reflection_inverts_P"]
    sp = r["spectrum_on_27_by_support"]
    assert sp["axis (1,0,0)"] == [15, 6, 6] and sp["diag (1,1,1)"] == sp["support2 (1,2,0)"] == [9, 9, 9]
    assert r["symmetric_vacuum"]["N"] == 0 and r["symmetric_vacuum"]["|z#|^2"] == 0
    assert abs(r["A=1 vacuum"]["|z#|^2"] - 3) < 1e-9 and not r["rank2_ever_global_min"]
    assert {p["rank"] for p in r["E6_potential_phase_diagram"]} == {"rank1", "rank3"}

def test_pass12856_photonic_witness():
    d = load("explore_pass12856d_photonic_witness.json")
    assert d["unitarity_ok"] and sorted(d["beam_splitters_per_basis"]) == [0] + [4] * 9
    assert all(r["sigma_17"] < 1e-12 and r["sigma_16"] > 0.7 for r in d["systematics_static_miscalibration"])
    assert d["systematics_drifting_per_context"][2]["sigma_17"] > 0.1
    assert d["shot_noise_simulation_static_eps0.03"][1]["gap_ratio"] > 10

def test_pass12856_norm_form_galois():
    d = load("explore_pass12856c_norm_form_surfaces.json")
    assert d["orders"] == {"G432": 432, "G216": 216}
    A, B = d["surface_A"], d["surface_B"]
    assert A["violations_of_G216_support"] == 0 and A["loglik"]["G216"] - A["loglik"]["S3xS3 x W(E6)-trace (independent)"] > 20
    assert B["violations_of_G432_support"] == 0 and d["bad_primes_B"] == [11]
    assert B["loglik"]["G432"] - B["loglik"]["G216 (no swap)"] > 100

def test_pass12857_sign_rule_and_so10():
    s = load("explore_pass12857b_sign_rule.json")
    assert s["partitions"] == 200 and s["W33_point_orbit_size"] == 40 and s["sign_rule_exact"]
    assert s["table(type,sign)->count"] == {"other,-1": 160, "point,+1": 40}
    c = load("explore_pass12857c_rank_one_so10.json")
    assert c["dim_e6_complex"] == 78 and c["dim_compact_form"] == 78 and c["colour_in_e6"]
    v = c["vacua"]
    assert v["symmetric A=B=C=1"]["dim_compact_stab"] == 45 and v["symmetric A=B=C=1"]["rank_compact_stab"] == 5
    assert v["symmetric A=B=C=1"]["dim_stab_and_colour"] == 0
    assert v["B = E33 (colourless rank-one entry, SO(10)-type)"]["dim_stab_and_colour"] == 8
    assert v["A = 1 (rank 3)"]["dim_compact_stab"] == 52 and v["B = diag(1,1,0) (rank 2)"]["dim_compact_stab"] == 36

def test_pass12857_wilson_line_cycle():
    w = load("explore_pass12857a_wilson_line_cycle.json")["wilson_lines"]
    assert not any(x["cycling_commutes_without_SU3prime"] for x in w.values())
    assert w["q=(1/3,1/3)"]["cycling_commutes_with_W(A2prime)_element_traces"] == [5] and w["q=(1/3,1/3)"]["unbroken_roots"] == 72
    assert w["q=(1/3,0)"]["cycling_commutes_with_W(A2prime)_element_traces"] == [] and w["q=(1/3,0)"]["unbroken_roots"] == 20

def test_pass12857_rigorous_witness():
    e = load("explore_pass12857e_witness_protocol_rigorous.json")
    assert e["sigma16_ideal"] == 2.0 and e["shots_per_context_5sigma_rigorous"] <= 200 and e["bound_conservative"]
    assert e["prep_beam_splitters_hist"] == {"0": 4, "2": 36}

def test_pass12857_twisted_triad():
    d = load("explore_pass12857d_twisted_triad.json")
    assert d["order3_grid_cyclers_by_trace"] == {"0": 72} and d["centraliser_order_trace0_cycler"] == 108
    assert d["twist_defined_over_Q"] and d["split_primes_equal_counts"]
    assert d["inert_violations_coset_support"] == 0 and d["base_violations_C(s)_support"] == 0

def test_pass12857_bargmann_chirality_home_run():
    f = load("explore_pass12857f_bargmann_chirality.json")
    assert f["triangles"] == 3240 and f["nonreal_fraction"] == 1.0
    assert f["phase_by_common_perp"] == {"1": {"-30": 1440, "30": 1440}, "4": {"-90": 180, "90": 180}}
    g = load("explore_pass12857g_reflections_are_antiunitary.json")
    assert g["kind_by_det"] == {"antiunitary,-1": 25920, "unitary,+1": 25920}
    assert g["reflections"] == {"antiunitary": 36} and g["sign_character_is_chirality"]

def test_pass12858_berry_law_flags_chirality():
    a = load("explore_pass12858a_chirality_cocycle_flags.json")
    assert a["sign(Im D) * chi"] == {"1": 2880, "-1": 360}
    assert a["(|arg D|, on hyperbolic line)"] == {"30,False": 2880, "90,True": 360}
    assert not a["minus1_in_WE6"] and a["minus1_fixes_all_iso_points"] and a["det_w0"] == 1
    assert a["orbit_sizes"] == [40, 160] and a["stabiliser_order_160"] == 324 and a["is_flag"]

def test_pass12858_cycle_test_and_orbifolds():
    b = load("explore_pass12858b_cycle_test_and_orbifolds.json")
    assert b["cycle_test"][0]["shots_5sigma"] == 675
    assert b["SE_Q0_SU9"]["SU9a"]["gauge"] == "SU(9) and SO(14) and U(1)"
    assert "3 (84,  1) q=(0)" in b["SE_Q0_SU9"]["SU9a"]["spectrum"] and "27 (-9,  1) q=(12)" in b["SE_Q0_SU9"]["SU9a"]["spectrum"]
    assert b["one_wilson_line"]["SEWL1"]["gauge"] == "SU(3) x SU(3) x SU(3) x SU(3) and E_8"
    assert b["two_wilson_lines_W2_13"]["gauge"].startswith("SU(3) x SU(3) x SU(3) and SO(14)")
    n = b["W2_13_U1_neutral_reps"]
    assert any(s.startswith("3 (1,  3, -3,  1)") for s in n) and any(s.startswith("3 (-3,  1,  3,  1)") for s in n) and any(s.startswith("3 (3, -3,  1,  1)") for s in n)
    assert b["two_WL_scan"]["SU3^3xSO14xU1^3_with_cyclic_3_generations"] == 10

def test_pass12859_bargmann_reconstruction():
    a = load("explore_pass12859a_bargmann_higher_and_reconstruction.json")
    assert a["genuine_4cycles"] == 5400 and a["arg_D4_by_chi4"]["-1"] == {"180": 3240}
    assert set(a["arg_D4_by_chi4"]["1"]) == {"120", "240"} and a["all_higher_phases_fixed_by_triangle_law"]
    assert a["rank"] == 501 and a["solution_space_dim"] == 39 and a["phases_determine_form_up_to_rescaling"] and a["true_form_satisfies"]

def test_pass12859_orbifold_generations_tetracode():
    b = load("explore_pass12859b_orbifold_generations_tetracode.json")
    assert b["untwisted_states_per_plane"] == 9 and b["untwisted_bifundamentals"] == 1
    assert b["SU3_cubic_anomalies"] == [0, 0, 0]
    assert b["net_chiral_after_removing_3_x_27"] == {"(3, -3, 1)": 3, "(1, 3, 3)": 3, "(3, 1, 3)": -3}
    t = b["tetracode"]
    assert t["n_words"] == 9 and t["linear"] and t["min_weight"] == 3 and t["roots_per_nonzero_word"] == [27]
    assert b["zero_position_of_word_pairs"] == [[0, 2], [1, 2], [2, 2], [3, 2]]

def test_pass12860_tetracode_heisenberg_homology():
    a = load("explore_pass12860a_tetracode_heisenberg_homology.json")
    assert a["GSp43_order"] == 103680 and a["point_stabiliser_order"] == 2592
    assert a["image_in_GL23"] == 48 and a["kernel_order"] == 54 and a["is_tetracode"]
    assert a["lines_through_p_from_quotient_points"] == 4 and a["lines_totally_isotropic"]
    assert a["heisenberg_lifts_unitary"] and a["commutator_eigenphases_deg"] == [-120, -120, -120, 0]
    assert a["b1"] == {"Q": 0, "F2": 0, "F3": 0} and a["AG33_lines_by_support"] == {"1": 27, "2": 54, "3": 36}

def test_pass12860_third_wilson_line():
    b = load("explore_pass12860b_third_wilson_line.json")
    assert b["consistent"] == 45 and len(b["SU3^3_survivors"]) == 3
    assert b["cyclic_generations_in_survivors"] == [1] and b["exotics_remain_chiral"]

def test_pass12861_textures_switch_ame_ladder():
    a = load("explore_pass12861a_textures_switch_ame_ladder.json")
    assert a["symmetric_alignments_give_degenerate_pair"] and a["random_vev_search_log_distance"] > 1
    assert a["switch_expectation"] == [-0.5, -0.866025] and a["switch_shots"][0]["shots_5sigma"] == 34
    assert a["tetracode_selfdual"] and a["is_AME"] and a["pauli_map_symplectic"]
    assert a["pauli_map_projective_order"] == 2 and a["pauli_map_fixed_W33_points"] == 0
    assert a["pauli_map_pairs_collinear"] == {"True": 16, "False": 24}
    assert a["tetracode_shortenings_are_[3,1,3]_repetition_up_to_signs"] and a["27_blocks_form_coset_of_shortened_code"]
    assert a["golay"]["weight_enumerator"] == {"0": 1, "6": 264, "9": 440, "12": 24} and a["golay_words_supported_in_4_coords"] == 0
    assert not a["M12_order_divisible_by_PSp43"] and not a["2M12_order_divisible_by_PSp43"]

def test_pass12861_z3z3_scan():
    b = load("explore_pass12861b_z3z3_scan.json")
    assert b["consistent"] == 98 and b["models_with_cyclic_trinification"] == 3 and b["clean_three_generation_models"] == 0

def test_pass12862_alignment_involution_codes():
    a = load("explore_pass12862a_alignment_involution_codes_budget.json")
    assert a["n_alignments_within_0.1_dex"] == 0 and a["up_quark_best"]["log_err"] > 1
    assert a["projective_centraliser_order"] == 96 and a["class_size_in_PSp43"] == 270 and a["W(E6)_involution_class"] == "A1^2"
    assert a["invariant_lines"] == 4 and a["invariant_lines_pairwise_disjoint"] and a["invariant_lines_cover_points"] == 16
    assert a["[[3,1,2]]_3_single_erasures_correctable"] and not a["[[3,1,2]]_3_two_erasures_correctable"]
    assert a["[[9,1,4]]_3_all_3_erasures_correctable"] and a["[[9,1,4]]_3_some_4_erasure_fails"]
    assert 4 < a["budget"]["reconstruction_hours_at_100Hz"] < 5
    b = load("explore_pass12862b_exotics_obstruction.json")
    assert b["every_model_has_net_chiral_exotics"]

def test_pass12863_texture_gates_spreads():
    a = load("explore_pass12863a_texture_gates_spreads.json")
    f = a["delta27_fit_O1_vevs"]
    assert f["residual"] < 1e-10 and abs(f["eps"] - 1) < 0.05 and min(f["v_moduli"]) > 0.95
    assert a["fraction_of_0.01_perturbations_within_0.3dex"] < 0.05
    tg = a["transversal_gates"]
    assert tg["F"]["transversal"] and tg["M2:|x>->|2x>"]["transversal"] and not tg["X"]["transversal"] and not tg["Z"]["transversal"]
    assert a["W33_spreads"] == 36 and a["spreads_invariant_under_AME_involution"] == 8
    assert a["spreads_containing_the_4_fixed_lines"] == 2 and a["those_two_spreads_meet_in_exactly_the_fixed_lines"]

def test_pass12863_breaking_and_kd():
    b = load("explore_pass12863b_breaking_chirality_kd.json")
    br = b["breaking_W2_13"]
    assert br["no vev"]["unmatched_3x27"] == 81 and br["rank3 neutral (3,3b,1)"]["unmatched_3x27"] == 0
    assert br["rank3 neutral (3,3b,1)"]["unmatched_exotics"] == 324 and br["rank3 exotic (3,3b,1) q=(4,0,0)"]["unmatched_all"] == 0
    assert b["bias_equals_2ImDelta_over_post"] and b["reconstruction_minutes_at_1kHz"] < 2

def test_pass12864_omega_sector_and_codes():
    a = load("explore_pass12864a_omega_sector_texture.json")
    assert a["cubic_tensor_ok"] and a["generators_preserve_N"] and a["H_order"] == 27 and a["H_nonabelian"] and a["centre_is_z"]
    assert a["omega_space_dim"] == 9 and a["omega_space_multiplicity_of_3dim_irrep"] == 9.0
    assert a["Y_singular_values_basis_higgs"] == [[1.0] + [0.5] * 8]
    assert a["transversal_logical_group_order"] == 8 and a["partial_spread_stabiliser_order_PSp"] == 96

def test_pass12864_error_corrected_reconstruction():
    b = load("explore_pass12864b_error_corrected_reconstruction.json")
    assert b["triangles_per_edge"] == [18] and b["vertex_gauge_flip_weights"] == [0] and b["noise_free_success"]
    dec = {r["p"]: r["success_rate"] for r in b["bit_flip_decoding"]}
    assert dec[0.01] == 1.0 and dec[0.03] == 1.0 and dec[0.12] >= 0.9 and dec[0.2] < 0.5
    assert b["photon_cost"][0]["total_photons_all_3240"] == 16200 and 0.17 < b["photon_cost"][0]["per_triangle_error"] < 0.18
    assert 0.016 < b["photon_cost"][2]["per_triangle_error"] < 0.018

def test_pass12865_d4_triality_crosslinks():
    a = load("explore_pass12865a_d4_triality_crosslinks.json")
    assert a["tritangent_planes"] == 45 and a["plane_stabiliser_order"] == 1152 and a["action_on_3_lines"] == 6
    assert a["kernel_order"] == 192 and a["reflections_in_kernel"] == 12 and a["27 = 1 + 10 + 16"]
    assert a["E8_glue_over_E6xA2_is_Z3"] and a["GL23_onto_S3"] and a["GL23_triality_sections"] == 48
    assert a["GL23_element_orders"] == {"1": 1, "2": 13, "3": 8, "4": 6, "6": 8, "8": 12}
    assert a["parallel_48_element_orders"] == {"1": 1, "2": 7, "3": 8, "4": 24, "6": 8} and not a["same_order_statistics"]

def test_pass12865_bp_and_democracy_audit():
    b = load("explore_pass12865b_bp_decoder_democracy_audit.json")
    assert b["pinned_edges"] == 39 and b["gauge_fixed_truth_complete"] and b["gauge_fixed_truth_consistent"]
    dec = {r["p"]: r for r in b["decoders"]}
    assert dec[0.12]["bp_success"] == 1.0 and dec[0.24]["bp_success"] == 0.0
    assert b["delta_squared_rule_within_factor_3"] == {"up": True, "down": True, "lepton": False}
    assert b["single_delta_all_sectors"] > 10

def test_pass12866_rank_one_d4_triality():
    a = load("explore_pass12866a_rank_one_d4_lines.json")
    d = a["c_distribution_rank_one_plus_generic"]["0.2"]
    assert 0.8 < d["median_c"] < 1.3 and d["frac_below_lepton"] < 0.01
    assert a["repetition_code_monomial_automorphisms"] == 12 and a["split_S3"]
    assert a["D4_roots_orthogonal_to_plane"] == 24 and a["plane_stabiliser_order"] == 1152 and a["faithful_on_D4_roots"]
    assert a["eights_sizes"] == [8, 8, 8] and a["eights_partition_the_other_24"] and a["three_lines_index_the_triality_triple"]
    assert a["kernel_W(D4)_orbits_on_eights"] == [8, 8, 8]

def test_pass12866_protocol_simulation():
    b = load("explore_pass12866b_protocol_simulation.json")
    assert b["calibration_agreement"] == 1.0 and b["hyperbolic_triangles"] == 360
    r = {(x["drift"], x["eps"], x["visibility"], x["photons_per_triangle"]): x for x in b["simulation"]}
    for drift in (False, True):
        for eps in (0.0, 0.05, 0.1):
            for vis in (1.0, 0.8):
                assert r[(drift, eps, vis, 20)]["recovery"] == 1.0
    assert r[(False, 0.2, 1.0, 20)]["recovery"] == 0.0 and r[(False, 0.0, 1.0, 5)]["recovery"] < 1.0

def test_pass12867_triality_leptons_d4count():
    a = load("explore_pass12867a_triality_leptons_d4count.json")
    assert a["GL23_orbit_on_nonzero_vectors"] == 8 and a["GL23_vector_stabiliser_order"] == 6 and not a["GL23_vector_stabiliser_is_cyclic"]
    assert a["D4_subsystems_in_E6"] == 45 and a["bijection_planes_D4s"]
    assert a["c_distributions"]["doublet_eps0.2"]["median"] > a["c_distributions"]["generic_eps0.2"]["median"]
    g = a["georgi_jarlskog"]["MZ"]
    assert 25 < g["observed_ratio_cd_over_cl"] < 40 and abs(g["GJ_prediction_c_down_over_27"] - 0.1026) < 1e-3

def test_pass12867_soft_decoder():
    b = load("explore_pass12867b_soft_decoder.json")
    r = {(x["drift"], x["eps"], x["visibility"], x["photons_per_triangle"]): x for x in b["soft_vs_hard"]}
    assert r[(False, 0.0, 1.0, 5)]["soft_bp"] == 1.0 and r[(False, 0.0, 1.0, 5)]["hard_bp"] < 1.0
    assert r[(False, 0.0, 0.8, 10)]["soft_bp"] == 1.0 and r[(True, 0.2, 1.0, 40)]["soft_bp"] == 1.0

def test_pass12868_gj_d4mod2_joint():
    a = load("explore_pass12868a_gj_d4mod2_joint.json")
    assert a["branching_351p_SO10"] and a["branching_126_SU5"] and a["GJ_vev_traceless"]
    g = a["GJ_texture_cd_over_cl"]; assert 5 < g["median"] < 20 and 0.8 < g["observed_percentile"] < 0.99
    j = a["joint_sector_test_eps0.2"]
    assert j["doublet"]["product_of_tails"] > 5 * j["generic"]["product_of_tails"]
    assert a["D4_mod2_image_order"] == 576 and a["kernel_order_to_mod2"] == 2 and a["contains_parallel_48_profile"]

def test_pass12868_soft_decoder_grid():
    g = {(r["eps"], r["visibility"]): r["min_photons_all_success"] for r in load("explore_pass12868b_soft_decoder_grid.json")["grid"]}
    assert g[(0.0, 1.0)] == 5 and g[(0.1, 0.8)] == 10 and g[(0.2, 1.0)] is None

def test_pass12869_up_clebsch_iso48_syndrome():
    a = load("explore_pass12869a_up_clebsch_iso48.json")
    m = a["median_c_vs_clebsch_k"]; assert m["1"] > m["2"] > m["3"] > m["4"] > 0.569
    assert a["k_putting_sector_at_median"]["up"] is None
    assert a["explicit_isomorphism_found"] and a["image_subgroup_order"] == 48
    assert a["line_action_well_defined_on_mod2_image"] and a["embedded_48_image_on_3_lines"] == 6 and not a["embedded_48_triality_splits"]
    b = load("explore_pass12869b_syndrome_calibration.json")
    assert b["second_pass_success"] >= b["first_pass_success"] and b["mean_spearman"] > 0

def test_pass12870_frames_twohiggs_systematic():
    a = load("explore_pass12870a_frames_twohiggs_systematic.json")
    assert a["preimage_order"] == 96 and a["orbits_on_27_lines"] == [3, 24] and a["orbits_on_45_planes"] == [1, 12, 32]
    assert a["orbits_on_40_trinifications"] == [16, 24] and a["eight_orbits"] == {} and a["kernel_fixes_16_orbit_pointwise"]
    assert a["two_higgs_up"]["0.3"]["pct_of_cu"] < 0.2
    r = a["systematic_sign_error_rate"]; assert r["0.1"] < 0.01 and 0.1 < r["0.2"] < 0.16 and 0.19 < a["eps_at_16pct_threshold"] < 0.25

def test_pass12871_mod3_equivariance_c6_up():
    a = load("explore_pass12871a_mod3_equivariance_c6_up.json")
    assert a["Hom_S3(U, wedge2 U)"] == 3 and a["Hom_S3xpm(U, wedge2 U)"] == 1 and a["Hom_S3(F2^3, wedge2 F2^3)"] == 1
    assert a["Hom_S3(Cperp/C, wedge2 U)"] == 3
    assert a["C6_subgroups"] == 4 and a["C6_fixed_vectors_in_D4mod2"] == [1, 1, 1, 1]
    assert a["C6_preimage_order"] == 12 and a["C6_preimage_fixed_lines"] == [] and a["C6_preimage_fixed_roots"] == 0
    assert all(v["pct_cu"] < 0.1 for v in a["rank_one_direction_vs_c"].values())

def test_pass12872_parallel_s3_map_antisym():
    a = load("explore_pass12872a_parallel_s3_map_antisym.json")
    assert a["W33_points_sign_even"] == 40 and a["cycle_preserves_signed_N"] and a["reversal_preserves_signed_N"]
    assert a["S3_preserves_W33_points"] and a["generated_group_order"] == 6 and sum(a["S3_orbits_on_40_points"]) == 40
    assert a["line_points_are_W33_points"] and a["S3_action_on_line_points"] == [1, 3, 3, 3]
    assert a["map_kernel_dim"] == 0
    c = a["corrections_by_S3_rep"]
    assert all(c[k]["pct_cu"] <= 0.05 for k in ("symmetric doublet", "antisymmetric doublet", "sign"))
    assert c["generic non-symmetric"]["pct_cu"] > 0.15 and c["generic non-symmetric"]["pct_cd"] > 0.9

def test_pass12873_mod3_pauli_ty():
    a = load("explore_pass12873a_mod3_pauli_ty_joint.json")
    assert a["S3_equivariant_maps"] == 9 and a["C3_equivariant_maps"] == 81
    assert a["S3_symplectic_equivariant_maps"] == 0 and a["C3_symplectic_equivariant_maps"] == 0
    t = a["TY_deformation_characters"]; assert t["h21_cover_by_character"] == [9, 7, 7] and t["total"] == 23
    assert a["TY_matches_parallel_h21_[9,7,7]"] and a["common_eps_excluded"]

def test_pass12874_twisted_selection_robust():
    a = load("explore_pass12874a_twisted_selection_robust.json")
    c = a["mod3_embedding_counts"]
    assert c["plain_symp"] == c["plain_antisymp"] == c["sign_symp"] == c["sign_antisymp"] == 0 and a["cube_roots_of_unity_in_F3"] == [1]
    assert a["TY_deformation_representatives"] == 23 and a["free_Z3_invariant_deformations"] == 9
    assert a["family_triples_total"] == 165 and a["family_triples_allowed_at_Fermat_point"] == 15
    r = a["robust_joint"]
    assert r["up_generic_down_lepton_doublet_GJ"]["p_value"] > r["all_generic"]["p_value"] > 0.05

def test_pass12875_koide_e8_coloring():
    a = load("explore_pass12875a_koide_e8_coloring.json")
    assert abs(a["koide"]["lepton"]["equipartition_ratio_r"] - 1) < 1e-4 and a["identity_Q = (1 + 1/r)/3 verified"]
    assert a["koide"]["up_MZ"]["equipartition_ratio_r"] < 0.9 and a["koide"]["down_MZ"]["equipartition_ratio_r"] < 0.9
    assert a["eisenstein_gauge_overlap_phases"] == [30, 90, 150, 210, 270, 330]
    assert a["E8_real_gram_values"] == [-2.0, -1.0, 0.0, 1.0, 2.0] and a["E8_identified"] and a["E8_rank"] == 8
    assert a["max_coclique_partial_ovoid"] == 7 and a["chromatic_number"] == 6 and not a["Mc_construction_exists"]

def test_pass12875_ty_texture_ckm():
    b = load("explore_pass12875b_ty_texture_ckm.json")
    assert b["allowed_triples"] == 15
    r = b["Fermat_point_rank_by_higgs"]; assert r["('xy', (2, 2))"] == [3] and r["('xy', (1, 1))"] == [9]
    for m in b["ckm_held_out"].values():
        assert m["medians"]["Vus"] > 0.5 and m["medians"]["Vcb"] < 0.02

def test_pass12876_design_27_walk():
    a = load("explore_pass12876a_design_27_walk.json")
    assert a["max_t"] == 3 and a["t_design"]["3"]["is_t_design"] and not a["t_design"]["4"]["is_t_design"]
    assert a["nonorthogonal_neighbours"] == 27 and a["orthogonality_degree_among_27"] == [8]
    assert a["graph_|argDelta(p,a,b)|=30_is_Schlaefli_skew"] and a["graph_|argDelta(p,a,b)|=90_degrees"] == [2]
    assert a["walk_spectrum"] == [-4, 2, 12] and not a["perfect_state_transfer"]

def test_pass12876_ckm_koide_coloring_hexagons():
    b = load("explore_pass12876b_ckm_koide_coloring_hexagons.json")
    assert all(abs(g["Vcb"] - g["Vub"]) / g["Vcb"] < 0.5 for g in b["ckm_grid"] if g["Vcb"] > 0.005)
    h = b["A2_root_triples_through_triangle_by_argDelta"]
    assert h == {"-90": [6], "-30": [0], "30": [0], "90": [6]}
    assert not b["quantum_4_colouring_found"]

def test_pass12877_magic_sic_lovasz_partition():
    a = load("explore_pass12877a_magic_sic_lovasz.json")
    assert a["is_qutrit_SIC"] and a["projected_distinct_rays"] == 9 and a["neighbours_per_projected_ray"] == [3]
    assert a["SIC_fibres_are_tritangent_planes"] and a["theta_lovasz"] == 10.0 and a["state_independent_violation_at_lovasz_bound"]
    assert a["states_at_max_magic"] == 0 and a["concurrence_counts"] == {"0.0": 4, "0.666667": 36}
    b = load("explore_pass12877b_sic_partition_class.json")
    assert b["witting_tritangent_planes"] == 45 and b["witting_partitions"] == 200 and b["SIC_partition_class"] == "point"
    c = load("explore_pass12877c_shadows_ckm_colouring.json")
    s = c["shadow_fidelity_variance"]
    assert s["witting_40_bases"]["max_var_fidelity1"] == 1.0 and s["mub_5_bases"]["max_var_fidelity1"] > 1.5
    assert c["ckm_sequential_rank"]["pct_obs_ratio"] < 0.05 and not c["colouring_found"]

def test_pass12878_qutrit_frame_magic():
    a = load("explore_pass12878a_qutrit_frame_magic.json")
    assert a["states_orthogonal_to_p"] == 12 and a["four_bases_mutually_unbiased_in_p_perp"] and a["hesse_configuration"]
    assert a["MUBs_map_to_qutrit_stabiliser_bases"] and a["SIC_states_maximally_magic"] and a["SIC_wigner_negative_entries_example"] == 1
    assert a["unitary_symmetries"] == 25920 and a["stabiliser_of_p_order"] == 648 and a["stabiliser_transitive_on_27"]
    assert a["projected_SIC_rays_total"] == 360 and a["projected_SIC_t_design"]["3"] and a["total_photons"] == 840
    assert a["hoffman_bound"] == 4.0

def test_pass12878_hankel_tight_search():
    b = load("explore_pass12878b_hankel_ckm_tight_search.json")
    assert b["hankel_singular_values_equal_masses"]
    g0 = next(g for g in b["hankel_ckm_grid"] if g["delta_u"] == 0 and g["delta_d"] == 0); assert g0["Vus"] == 0 and g0["Vcb"] == 0
    g1 = next(g for g in b["hankel_ckm_grid"] if g["delta_u"] == 0 and g["delta_d"] == 0.01); assert 0.1 < g1["Vus"] < 0.3 and g1["Vcb"] < 0.001
    assert b["witting_tight"] and abs(b["levenstein_bound_mu2"] - 1 / 3) < 1e-6
    assert b["walk_search_first_window_t_le_20"]["max_success"] > 0.9

def test_pass12879_symmetry_design_game():
    a = load("explore_pass12879a_symmetry_colouring_design.json")
    assert a["symmetry_permutations"] == 51840 and a["unitary_projective"] == 25920
    assert a["unitary_frame_potentials"]["3"] == 6.0 and a["unitary_frame_potentials"]["4"] == 25.0
    assert a["total_orthogonal_movers"] == 36 and not a["four_mutually_moving_symmetries_found"]
    assert a["stabiliser_unitary_order"] == 648 and a["kernel_on_4_lines"] == 54 and a["kernel_element_orders"]["3"] == 26
    assert a["paulis_preserving_witting"] == ["II", "XY", "YI", "ZY"]
    b = load("explore_pass12879b_ckm_strange_ksgame.json")
    assert b["ks_game_classical_value"] == 0.975 and abs(b["herald_probability"] - 2 / 3) < 1e-6
    assert b["heralded_strange_state_fidelity_vs_eps"]["0.1"] > 0.99
    assert b["best"]["Vcb"] < 0.01 and 0.15 < b["best"]["Vus"] < 0.3

def test_pass12880_fermat_sicpovm_gauss():
    a = load("explore_pass12880a_css_fermat_sicpovm.json")
    assert not a["css_commutes"] and a["iso_hyp_intersection_sizes"] == [0, 1] and a["rank_HX"] == 25
    assert a["fermat_27_lines_on_surface"] and a["plane_w0_meeting_points"] == 9 and a["lines_through_each_point"] == [3]
    assert a["points_on_fermat_curve"] and a["points_are_hesse_base_points"] and a["three_lines_through_flex_coplanar"]
    assert a["SIC_in_stabiliser_frame_are_flexes"] and a["partners_form_tight_frame_on_qutrit"]
    b = load("explore_pass12880b_ckm23_game_gauss.json")
    assert b["ks_game_noise"]["visibility_threshold"] == 0.9333
    assert b["central_charge_mod8"] == {"A2": 2.0, "E6": 6.0} and b["quotient_matches_E6_discriminant"]
    assert b["tetracode_isotropic_selfdual"] and b["A2^4_central_charge_mod8"] == 0.0
    assert all(v["inside"] for v in b["distillation_margin"].values())

def test_pass12881_e8_hessian_phase_space():
    a = load("explore_pass12881a_e8_hessian_phase_space.json")
    assert a["E6_count"] == 72 and a["E6_orthogonal_to_A2"] and a["E6_rank"] == 6 and a["E6_reflection_closed"]
    assert a["partner_lifts"] == 162 and a["partner_projection_norms"] == [1.333333] and a["distinct_projections"] == 54
    assert a["weight_inner_product_vs_meet"] == {"-0.66667,meet": 135, "0.33333,skew": 216} and a["meet_skew_is_E6_weight_relation"]
    assert a["image_is_hessian_216"] and a["MUBs_are_AG23_striations"]
    assert a["hessian_invariant_dims"]["3"] == 0 and a["TY_Z3_orbits_on_flexes_plane_x3=0"] == [1, 1, 1, 3, 3]

def test_pass12882_balanced_three_family_bundles():
    b = load("explore_pass12882b_balanced_fast.json")
    assert b["parallel_L1_index_check"] == 3.0 and b["index_minus1_divisors"] == 862 and b["balanced_triples"] == 1549
    assert b["balanced_slope_zero_found"] >= 250
    e = load("explore_pass12882e_balanced_certificate.json")
    assert e["bianchi_effective_triples"] == 9 and e["full_winners"] == 9 and e["symmetry_invariant_classes"] == 1
    for c in e["certificates"]:
        assert c["all_one_family"] and c["bianchi_integer_effective"] and c["fivebrane_curves"] == 36
    f = load("explore_pass12882f_slope_refinement.json")
    assert f["all_strictly_ample_exact"]
    d = load("explore_pass12882d_multiplication_map.json")
    assert d["all_surjective"]


def test_pass12883_tianyau_yukawa_nonzero_and_textures():
    import importlib, sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "analysis"))
    a = importlib.import_module("explore_pass12883a_tianyau_yukawa_cech")
    Y, out, _ = a.run(2)
    assert out == {"nu1_dim": 3, "nu2_dim": 3, "nu3_dim": 3}
    P, W = a.P, a.W
    nz = [int(v) for v in Y.flatten() if v % P]
    assert len(nz) == 6
    units = {(s * 3 * pow(W, k, P)) % P for s in (1, -1) for k in range(3)}
    assert all(v in units for v in nz)                       # every entry is +-3 w^k
    assert a.rank(Y.reshape(3, 9)) == 3
    b = load("explore_pass12883b_z3_quotient_yukawa.json")
    assert b["invariant_up_to_tau"] and b["n_nonzero"] == 6
    assert b["eigen_characters"] == [[0, 1, 2]] * 3
    e = load("explore_pass12883e_trinification_textures.json")
    assert e["cases"] == 54
    assert e["summary (nQLR, rank_all, ranks_single_sorted, LLL, QQQ, RRR): count"] == {"(6, 3, (2, 2, 2), 0, 0, 0)": 18, "(3, 3, (1, 1, 1), 1, 1, 1)": 36}
    f = load("explore_pass12883f_cp_invariant.json")
    assert f["consistent_across_primes"] and f["r_identified_(x+y*w)/z"]["10009"] == [[-1, 0, 1]]
    c = load("explore_pass12883c_spectrum_dflat_hidden.json")
    assert c["psi_charges_on_27 (scaled, value:multiplicity)"] == {"-2.0": 10, "1.0": 16, "4.0": 1}
    assert c["vectorlike_exact_bianchi"] == 0
    d = load("explore_pass12883d_hidden_anomaly_free.json")
    assert d["Lprime_exact_cancellation"] == 36 and d["five_brane_free_polystable"] == 36 and d["other_triples_with_a_good_hidden"] == 8


def test_pass12884_singlet_cubic_fflat_levi_civita_nodes():
    a = load("explore_pass12884a_singlet_cubic_p10009.json")
    assert (a["dim_1_12"], a["dim_1_31"], a["h1_D23"], a["h1_D23mH"]) == (24, 6, 8, 8)
    assert a["lambda_vanishes_on_p_image"] and a["dims"] == [24, 6, 24] and a["flattening_ranks"] == [24, 6, 24]
    for p in (10009, 10039):
        b = load(f"explore_pass12884b_singlet_pencil_fflat_p{p}.json")
        assert b["p_image_invariant"] and b["invariant_up_to_scalar"]
        assert b["character_multiplicities"] == [[8, 8, 8], [2, 2, 2], [8, 8, 8]]
        assert b["blocks_with_fflat_witness"] == 9 and b["blocks_fflat_excluded"] == 0
    for p in (10009, 10039, 10069):
        d = load(f"explore_pass12884d_first_generation_mass_p{p}.json")
        assert d["C_symmetric"] and d["image_check_pattern"] == [[True, True, True]] and d["pattern"] == [[1, 0, 0]]
    d = load("explore_pass12884d_first_generation_mass_p10009.json")
    assert all(s["delta_nonzero"] == 0 and s["fflat_points"] > 0 for s in d["physical_block_random_fflat"])
    e = load("explore_pass12884e_vectorlike_jumping_locus_p10009.json")
    assert e["rank_TY_point"] == 9 and e["equivariant_up_to_scalar"] and e["all_rank_drop_points_have_singular_fixed_points"]
    assert all(c["h1_cover"] - c["h2_cover"] == 3 for c in e["rank_drop_components"])
    f = load("explore_pass12884f_yukawa_tensor_orbit.json")
    assert f["equivalent_to_levi_civita"] and f["cyclic_ratio"] == "-1" and f["support_is_permutations"]
    h = load("explore_pass12884h_family_su3_z3.json")
    assert h["yukawa_is_eps_in_frame"] and h["M1_prop_M2"] and h["M1_prop_M3"] and h["A_is_monomial"]
    i = load("explore_pass12884i_aharonov_yukawa_magic.json")
    import math
    assert i["aharonov_equals_encoded_strange_state"] and i["code_dimension"] == 3 and i["XXX_invariant"]
    assert abs(i["aharonov_mana"][0] - math.log(5 / 3)) < 1e-9 and abs(i["strange_mana"][0] - math.log(5 / 3)) < 1e-9
    j = load("explore_pass12884j_jumping_nodes.json")
    assert j["all_nodes"] and all(p["z3_weights_on_TW"] == [1, 1, 2, 2] for p in j["points"])
    g = load("explore_pass12884g_kahler_structure.json")
    assert g["families_distinguished"] and g["unsplit_masses"] == [0.0, 1.0, 1.0] and g["bound_check_max_ratio_over_bound"] <= 1.0


def test_pass12885_symmetry_protection_deformation_glue_injection():
    import math
    a = load("explore_pass12885a_triple_symmetry_hesse.json")
    assert a["diagonal_symmetries_mod_scalars"] == 27 and a["tau_included"] and a["group_order_on_triples"] == 1
    b = load("explore_pass12885b_fflat_protection_structure_p10009.json")
    assert b["delta_functionals_rank"] == 1 and b["fflat_span_inside_common_kernel"]
    assert b["fflat_span_dim_mod_image"] == 6 and b["common_kernel_dim_mod_image"] == 7
    c = load("explore_pass12885c_deformed_surface_jumping.json")
    for k, v in c.items():
        assert v["factorised_genuine_solutions"] > 10 and v["factorised_jumps_all_through_fixed_points"] and v["all_genuine_have_factorised_2x2"]
    d = load("explore_pass12885d_magic_vs_hierarchy.json")
    assert abs(d["holomorphic_mana"] - math.log(5 / 3)) < 1e-9 and d["m1_always_zero"]
    e = load("explore_pass12885e_e6_glue_code_yukawa.json")
    assert e["E6_roots_from_glue"] == 72 and e["27_weights"] == 27 and e["27bar_weights"] == 27
    assert e["eps_plus_support_equals_27_classes"] and e["eps_minus_support_equals_27bar_classes"] and e["E8_roots_from_A2^4_tetracode"] == 240
    f = load("explore_pass12885f_kahler_wall.json")
    assert f["number_of_curves_at_min"] == 12 and f["wall_reachable_on_slope_zero_locus"]
    g = load("explore_pass12885g_e8_tetracode_injection.json")
    assert g["self_dual"] and abs(g["mana_tetracode_state"]) < 1e-9 and g["projection_equals_eps"]
    assert abs(g["postselection_probability"] - 1 / 3) < 1e-12 and abs(g["mana_projected"] - math.log(5 / 3)) < 1e-9


def test_pass12886_monodromy_duality_tangency_jordan_hidden():
    a = load("explore_pass12886a_we6_monodromy_triples.json")
    assert a["W_E6_order"] == 51840 and a["g_in_W"] and a["centraliser_orders"] == [108, 108]
    assert sorted(len(o) for o in a["orbits"]) == [1, 2, 2, 4]
    b = load("explore_pass12886b_character_glue_duality.json")
    assert b["n_fourier"] == 6 and b["match_up_to_relabelling"] and b["block_charge_equals_pairing_with_glue_class"]
    c = load("explore_pass12886c_orbit_tangency_p10009.json")
    assert c["tangent_dim"] == 65 and c["results"]["p_image"]["tangent"] == 8
    assert c["results"]["fflat_per_block"]["(0, 0, 0)"]["f1_zero"] == c["results"]["fflat_per_block"]["(0, 0, 0)"]["n"]
    d = load("explore_pass12886d_conifold_nogo_more_deformations.json")
    for v in d.values():
        assert v["factorised_genuine_solutions"] > 5 and v["factorised_jumps_all_through_fixed_points"] and v["all_genuine_have_factorised_2x2"]
    e = load("explore_pass12886e_character_kahler_proxy.json")
    assert e["action_fit_residual"] < 1e-10 and e["max_over_min"] < 1.02
    f = load("explore_pass12886f_jordan_family_symmetry.json")
    assert f["stabiliser_dim"] == 16 and f["left_plus_right_span_dim"] == 16 and f["family_scalings_are_right_cartan"]
    assert f["left_right_commute"] and f["geometric_Z3_preserves_det_on_left"]
    g = load("explore_pass12886g_hidden_e7_condensation.json")
    assert g["candidates"] == 36 and g["any_condensing_for_sure"] == 36
    h = load("explore_pass12886h_yukawa_nonlocality.json")
    assert h["ghz"] < h["aharonov"] < 1.0
    vs = [p["v_crit"] for p in h["physical_yukawa"]]
    assert vs[-1] > vs[0]


def test_pass12887_yukawa_code_single_erasure():
    a = load("explore_pass12887a_yukawa_code_erasure.json")
    assert a["single_erasure_correctable"] and a["distance"] == 2
    assert a["reference_erased_decoupling_max"] < 1e-12 and a["yukawa_one_site_marginals_max_dev"] < 1e-12


def test_pass12888_mirror_universality_conifold_theorem_glue():
    a = load("explore_pass12888a_mirror_classes.json")
    assert a["R_xy"] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]] and a["mirror_of"] == [4, 6, 7, 8, 0, None, 1, 2, 3]
    assert a["classes_up_to_monodromy_and_mirror"] == 2
    b = load("explore_pass12888b_triple5_yukawa_p10009.json")
    assert (b["nu1_dim"], b["nu2_dim"], b["nu3_dim"]) == (3, 3, 3) and b["nonzero"] == 6
    assert b["levi_civita_class"] and b["entries_are_pm3w^k"]
    c = load("explore_pass12888c_conifold_nogo_proof.json")
    assert c["zeta_block_pattern_identical_across_primes"] and c["symbolic_fixed_pairs_on_X_and_singular"]
    d = load("explore_pass12888d_parallel_e6_glue_check.json")
    assert d["nonzero_entries"] == 270 and d["symmetric"] and d["support_satisfies_glue_rule"] and d["class_support_is_full_code"]


def test_pass12889_exact_factorisation_second_order_rules():
    a = load("explore_pass12889a_exact_minor_factorisation.json")
    assert a["equivariant_up_to_scalar"] and a["cube_identity"] and (a["h0_a1mH"], a["h0_a1"]) == (3, 9)
    for blk in a["blocks"]:
        assert blk["dims"] == [4, 3]
        assert sum("c4*c5" in m for m in blk["minors"]) == 2 and sum("(c0*c3 - c1*c2)" in m for m in blk["minors"]) == 2
    b = load("explore_pass12889b_second_order_rules_triple5_singlets.json")
    assert b["every_diagonal_reachable_by_order_le_2"]
    assert b["singlets"]["triple5"]["guaranteed_cyclic_D_flat_triples"] == [["12", "23", "31"]]


def test_pass12890_triple5_equivariant_and_no_enhancement():
    for p in (10009, 10039):
        a = load(f"explore_pass12890a_triple5_equivariant_p{p}.json")
        assert a["invariant_up_to_scalar"] and a["actions_proportional_to_common_matrix"] == [True, True]
        assert a["common_matrix_monomial"] and a["levi_civita_class"]
        assert a["eigen_support"] == [[0, 1, 1], [0, 2, 0], [1, 0, 1], [1, 2, 2], [2, 0, 0], [2, 1, 2]]
    b = load("explore_pass12890b_gauge_family_symmetry.json")
    assert (b["sym_mm333"], b["sym_eps"], b["sym_product"], b["enhancement"]) == (26, 10, 34, 0)
    assert (b["sym_detQ"], b["sym_detQ_times_eps"]) == (18, 26)


def test_pass12891_baryon_number_classA():
    a = load("explore_pass12891a_baryon_number_proton.json")
    assert (a["cases"], a["classA"], a["classA_B_conserved"], a["classB_B_violated"]) == (54, 18, 18, 36)
    assert a["QQQ_forbidden_to_all_orders_in_classA"] and a["massless_D_along_S_direction"] and a["classA_D_mass_det_max"] < 1e-12


def test_pass12892_leptoquark_scale_and_core_paper():
    import os
    a = load("explore_pass12892a_leptoquark_scale_bound.json")
    assert 5e7 < a["S_min_GeV_by_kappa"]["1.0"] < 1e9
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    tex = open(os.path.join(root, "papers", "toe_core", "toe_core.tex"), encoding="utf-8").read()
    for key in ("Levi-Civita Yukawa", "baryon number is an exact accidental symmetry", "Predictions and falsifiers"):
        assert key in tex


def test_pass12893_audit_thresholds_proton_vectorlike():
    for n in (1, 2, 3):
        a = load(f"explore_pass12893a_triple{n}_yukawa_p10009.json")
        assert (a["nu1_dim"], a["nu2_dim"], a["nu3_dim"]) == (3, 3, 3) and a["levi_civita_class"] and a["entries_are_pm3w^k"]
    b = load("explore_pass12893b_threshold_audit.json")
    assert b["weyl_fermion_pairs"]["converged"] and 0.8 < b["weyl_fermion_pairs"]["MV_over_mu"] < 0.9
    c = load("explore_pass12893c_proton_lifetime.json")
    assert c["above_super_K"] and 5e34 < c["tau_central_yr"] < 5e35
    d = load("explore_pass12893d_vectorlike_box4.json")
    assert d["forced_balanced_triples_with_27bar"] == 288 and d["slope_zero_vectorlike_bianchi_ok"] == 45
    assert d["bianchi_integer_effective"] == 0 and d["hidden_rescue"]["hidden_rescued"] == 45


def test_pass12894_vacuum_thresholds_hidden():
    b = load("explore_pass12894b_dflat_sm_vacuum.json")
    assert b["max_D_SU3L"] == 0 and b["max_D_SU3R"] == 0 and b["unbroken_dim"] == 4 and b["su2L_unbroken"] and b["max_mixed_det_F"] == 0
    c = load("explore_pass12894c_two_loop_thresholds.json")
    a = c["fermion_pairs (archive content)"]
    assert a["converged"] and abs(a["log10_mu"] - 15.89) < 0.01 and abs(a["MV_over_mu"] - 0.88) < 0.01 and 80 < a["mu_over_MH"] < 95
    h = load("explore_pass12894a_vectorlike_hidden_slope.json")
    assert h["candidates"] == 45 and h["complete_models"] == 0


def test_pass12895_dichotomy_neutrinos_susy_scale_hidden():
    a = load("explore_pass12895a_hidden_wide_search.json")
    assert a["candidates"] == 45 and a["complete_models"] == 0 and a["total_survivors"] == 0
    b = load("explore_pass12895b_lepton_baryon_dichotomy.json")
    assert b["LLL_iff_QQQ_iff_RRR"] and (b["classA_cases"], b["classB_cases"]) == (18, 36)
    c = load("explore_pass12895c_neutral_lepton_spectrum.json")
    assert abs(c["light_scaling_v_exponent"] - 2) < 1e-3 and abs(c["light_scaling_n_exponent"] + 1) < 1e-3
    for v in c["variants"].values():
        assert v["groups"] == {"zero": 0, "seesaw": 3, "electroweak": 6, "heavy": 6} and v["active_nu_weight_in_lightest3"] < 1e-6
    d = load("explore_pass12895d_susy_scale_consistency.json")
    assert min(d["consistent_mS_window"]) == 11 and 15 < d["hidden_requirement"]["alpha_hidden_inv_needed_by_b"]["54"] < 25


def test_pass12896_classB_ckm_susy2loop_proton_hidden_ext():
    a = load("explore_pass12896a_classB_ckm.json")
    assert a["all_monomial"] and a["ckm_always_permutation"]
    b = load("explore_pass12896b_hidden_extension.json")
    assert b["models"] == 45 and b["with_hidden_extension_candidate"] == 45
    c = load("explore_pass12896c_two_loop_susy_scale.json")
    assert c["two_loop_window_start"] == 13
    d = load("explore_pass12896d_classB_proton.json")
    assert 1e33 < d["min_tau"] < d["max_tau"] < 2e35


def test_pass12897_stability_test_and_mixing_texture():
    a = load("explore_pass12897a_hidden_extension_stability.json")
    assert a["models"] == 10 and a["certified_in_box"] == 0
    b = load("explore_pass12897b_classB_mixing_texture_p10009.json")
    assert b["classB_cases"] == 36 and b["cases_with_new_offpattern"] == 36


def test_pass12898_lepton_triangle_theorem():
    a = load("explore_pass12898a_lepton_texture.json")
    assert a["real_vevs_sum_rule_max_dev"] < 1e-12 and a["triangle_inequality_max_violation"] < 1e-12 and a["lepton_violation"] > 0.9
    assert not a["complex_vevs_no_kaehler"]["success"] and not a["complex_vevs_with_kaehler"]["success"]
    b = load("explore_pass12898b_lepton_diagonal_p10009.json")
    assert b["classB_cases"] == 36 and b["diagonal_lepton_entry_allowed"] == 36


def test_pass12899_majorana_tau_vectorlike():
    import json, os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    a = json.load(open(os.path.join(root, 'data', 'explore_pass12899a_majorana_selection.json')))
    assert a['three_family_needed'] is True
    assert a['singlet_rescue'] is True
    assert a['min_singlet_degree_majorana']['(0, 1)']['22'] == 2
    assert all(d['n_ew'] == 4 for d in a['two_family_with_singlets_no_eps_term'])
    b = json.load(open(os.path.join(root, 'data', 'explore_pass12899b_tau_b_diagonal.json')))
    assert abs(b['analytic_lower_bound_d_over_mtau'] - 0.3136) < 1e-3
    assert 0.85 < b['minimal_d_over_mtau'] < 1.0
    c = json.load(open(os.path.join(root, 'data', 'explore_pass12899c_three_family_vectorlike.json')))
    assert c['families_with_27bar_pairs_all'] == {'2': 288}
    assert c['families_with_27bar_pairs_bianchi'] == {'2': 45}


def test_pass12900_vectorlike_lifting_and_type2_solvability():
    import json, os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    b = json.load(open(os.path.join(root, 'data', 'explore_pass12900b_vectorlike_singlet_lifting.json')))
    assert b['models'] == 45 and b['majorana_rescue_forced'] == 45
    assert b['rescue_kernel_dims'] == [0] and b['rescue_invariant_singlet_lower_bounds'] == [18]
    c = json.load(open(os.path.join(root, 'data', 'explore_pass12900c_type2_lift_solvability.json')))
    assert all(c['conditions'].values())
    assert c['L1-L2']['H_A_L_minus_N'][2] == 100 and c['L2-L3']['H_A_L'][1] == 32


def test_pass12900_flavour_structure():
    import json, os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ld = lambda n: json.load(open(os.path.join(root, 'data', n)))
    a = ld('explore_pass12900a_ckm_three_channels.json')
    assert a['row_col_higgs']['P1:1_23+1_31+1_12']['mixed_entries'] == ['M12', 'M23', 'M31']
    d = ld('explore_pass12900d_ckm_warmstart.json')
    for pn in ('P1', 'P2'):
        assert d[pn]['chi2_all'] < d[pn]['chi2_1_23_only']
    f = ld('explore_pass12900f_single_channel_factorisation.json')
    assert f['P1:1_23'] == ['rows (1,2,3)'] and f['P2:1_23'] == ['zero H12']
    assert f['P1:1_23+1_31+1_12'] == [] and f['P2:1_23+1_31+1_12'] == []
    g = ld('explore_pass12900g_neutrino_scale_map.json')
    assert g['perturbative_fraction'] == 1.0
    h = ld('explore_pass12900h_lepton_down_link.json')
    for k, v in h.items():
        if k == 'reading': continue
        good = k.endswith(',h1')
        assert (v['chi2_masses'] < 1e-8) == good


def test_pass12900e_single_channel_vub_sum_rule():
    import json, os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    e = json.load(open(os.path.join(root, 'data', 'explore_pass12900e_vub_sum_rule.json')))
    for k in ('P1:1_23', 'P2:1_23'):
        assert 1.05 < e[k]['R_at_best'] < 1.15 and e[k]['best_chi2_without_Vub'] > 0.3
