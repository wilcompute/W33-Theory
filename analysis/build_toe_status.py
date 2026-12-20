"""Collect the headline numbers of the quartic-zero programme from the pass certificates into analysis/toe_status.json, which the
summary page (Quartic Zero Decision Map) loads.  Rerun after each pass; republish the page with the new status.json.
usage: py -3 analysis/build_toe_status.py"""
import datetime, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda name: json.load(open(os.path.join(ROOT, "data", name), encoding="utf-8"))
web = J("explore_pass12719_web.json"); misc = J("explore_pass12720_misc.json"); f24 = J("explore_pass12724_round.json")
f25 = J("explore_pass12725_round.json"); ax = J("explore_pass12725_axion_shift.json"); f23 = J("explore_pass12723_round.json")
f26 = J("explore_pass12726_round.json"); f27 = J("explore_pass12727_round.json")
f34 = J("explore_pass12734_round.json"); l01 = J("toe_pass12901_lepto.json"); f37 = J("explore_pass12737_round.json"); f38 = J("explore_pass12738_round.json")
l02 = J("toe_pass12902_lepto.json"); s02 = J("toe_pass12902_so10.json")
LG = J("toe_ledger.json"); r11 = J("toe_pass12911_round.json"); r10 = J("toe_pass12910_round.json"); r09 = J("toe_pass12909_round.json"); l08 = J("toe_pass12908_ledger.json"); d07 = J("toe_pass12907_dm.json"); f07 = J("toe_pass12907_fcc.json"); o06 = J("toe_pass12906_orbifold.json"); k06 = J("toe_pass12906_kappa.json"); h05 = J("toe_pass12905_hybrid.json"); h04 = J("toe_pass12904_hybrid.json"); s03 = J("toe_pass12903_so10.json"); e03 = J("toe_pass12903_evidence.json"); x03 = J("toe_pass12903_e6_3plus2.json")
ps = [r["P_stable"] for r in misc["stability"]["rows"]]
good = f25["partial_coupling"]["good"]; best = min(good, key=lambda p: p["chi2"]) if good else None
b2 = {r["lumi_ab"]: r for r in f23["belle2"]["curve"]}
mis = next(r for r in f26["misalignment"]["rows"] if abs(r["f_a"] - 2.48e10) < 1e9)
status = {
    "updated": datetime.date.today().isoformat(), "through_pass": 13016,
    "Mt": "172.80 ± 0.26 GeV", "mu0": f"{web['top_mass']['rows'][1]['mu0']:.1e} GeV".replace("e+10", " × 10¹⁰"),
    "P_stable": f"{min(ps):.0e} to {max(ps):.0e}",
    "floor_today": f"{f24['y_floor_mc']['median']:.2f} (95%: {f24['y_floor_mc']['p2_5']:.2f}–{f24['y_floor_mc']['p97_5']:.2f})",
    "floor_fcc": f"{f25['fcc_floor']['p2_5']:.2f}–{f25['fcc_floor']['p97_5']:.2f}",
    "falsifier": f"y′ < {f24['y_floor_mc']['p2_5']:.2f}",
    "A_ma": f"{ax['rows'][1]['m_a_ueV']:.0f} μeV", "A_dm": f"{ax['rows'][1]['DM_fraction']:.0%}",
    "A_theta": f"{mis['theta_i'] / 3.14159265:.3f}π", "A_HI": f"{f27['isocurvature']['rows'][0]['H_I_max']:.0e} GeV",
    "Bp_chi2": f"{best['chi2']:.1f}" if best else "—", "Bp_sigma8": f"{best['sigma8_ratio']:.3f}" if best else "—",
    "tau_pred": f"{f34['two_rules']['m_tau_from_delta']:.3f}–{f34['two_rules']['m_tau_from_Q']:.3f} MeV",
    "tau_pull": f"{f34['precision']['rows']['PDG 2024']['pull']:+.1f}σ",
    "nu_sum_rule": f"{f37['neutrinos_single_rule']['sum_band_eV'][0]*1e3:.1f}–{f37['neutrinos_single_rule']['sum_band_eV'][1]*1e3:.1f} meV",
    "nu_dchi2": f"{f38['desi']['rules']['flux = Q']['dchi2_LCDM_vs_NOmin']:.1f}",
    "A_mbb_NO": "{:.1f}–{:.1f} meV".format(*[l01["orderings"]["NO (m1 = 0)|Lambda = f_a"]["mbb_ok_meV"][i] for i in (0, 2)]),
    "A_mbb_IO": "{:.0f}–{:.0f} meV".format(*[l01["orderings"]["IO (m3 = 0)|Lambda = f_a"]["mbb_ok_meV"][i] for i in (0, 2)]),
    "A_odds_NO_IO": "{:.1f}–{:.0f}".format(min(r["odds_NO_to_IO"] for r in l02["rows"]), max(r["odds_NO_to_IO"] for r in l02["rows"])),
    "hybrid_pg_ok": f"{s02['scan']['frac_abs_delta_lt_0p5']:.0%}", "hybrid_pg_tau_min": f"{s02['scan']['tau_min_with_abs_delta_lt_0p5']:.1e} yr",
    "hybrid_pg_ok_2loop": f"{s03['two_loop']['by_vector_coefficient']['cV-2']['frac_lt_0p5']:.0%}",
    "hybrid_pg_ok_priors": "{:.0%}–{:.0%}".format(min(v["frac_two_loop"] for v in s03["prior_sensitivity"].values()), max(v["frac_two_loop"] for v in s03["prior_sensitivity"].values())),
    "hybrid_tau_e_min": f"{h04['erratum']['so10_min_unifying']['e+pi0']:.1e} yr",
    "hybrid_pg_ok_pert": "{:.0%}–{:.0%}".format(h04["yukawa_two_loop"]["by_coupling_cut"]["1.0"]["frac_light"], h04["yukawa_two_loop"]["by_coupling_cut"]["1.0"]["frac_heavy"]),
    "evidence_W15": "B′ {:.3f}–{:.3f}; A {:.3f}–{:.3f}; hybrid {:.4f}–{:.4f}".format(*LG["B'"]["evidence"], *r10["baryogenesis"]["ledger_after"]["1e-05"]["A"], *r09["hybrid_final"]["kappa_generic"]),
    "A_evidence": "{:.3f}–{:.3f}".format(*LG["A"]["evidence"]),
    "odds_A_Bp": "{:.2f}".format(LG["odds_A_Bprime"]),
    "odds_sweep": "{:.1f} (68%: {:.1f}–{:.1f})".format(LG["prior_sweep"]["median"], LG["prior_sweep"]["p16"], LG["prior_sweep"]["p84"]),
    "Bprime_evidence": "{:.3f}–{:.3f}".format(*LG["B'"]["evidence"]),
    "fcc_syst_needed": "5%",
    "hybrid_evidence_axion": "{:.3f}".format(d07["axion"]["evidence"]["axion, post-inflation"][0]),
    "fcc_bf_017": "{:.0f}–{:.0f}".format(*sorted(x["BF_hybrid_over_Bprime"] for x in f07["rows"] if x["truth"] == "hybrid" and x["sigma"] == 0.017)),
    "hybrid_k0_orb_ok": "{:.0%}–{:.0%}".format(min(o06["scan_kappa0"][k]["frac"][0] for k in ("10", "14")), max(o06["scan_kappa0"][k]["frac"][0] for k in ("10", "14"))),
    "hybrid_kappa_star": f"{k06['ir_focus']['kappa_star']:.2f}",
    "hybrid_pg_ok_planck": "{:.0%}–{:.0%}".format(min(h05["perturbativity"]["frac_ok_pert"]), max(h05["perturbativity_10"]["frac_ok"])),
    "hybrid_kappa_max": f"{h05['limits']['kap']['M_Pl']:.2f}",
    "hybrid_tau_e_band": "{:.1e}–{:.1e} yr".format(*h05["proton"]["tau_min_unifying_band"]),
    "e6_3p2_vector_shift": "{:+.1f} to {:.1f} (δ = 0 at ρ = {:.1f})".format(x03["shift_range"][0], abs(x03["shift_range"][1]), x03["rho_cross"]["1"]),
    "belle_10": f"{b2[10.0]['m4']['frac']:.0%}–{b2[10.0]['m1']['frac']:.0%}", "belle_50": f"{b2[50.0]['m4']['frac']:.0%}–{b2[50.0]['m1']['frac']:.0%}",
}
out = os.path.join(ROOT, "analysis", "toe_status.json")
json.dump(status, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(json.dumps(status, indent=1))
