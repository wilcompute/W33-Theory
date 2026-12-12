# W(3,3) notes index

- `couplings_from_geometry/` -- main paper (geometry, E6/trinification dictionary, flavour tests, string-model scans, all pass results).
- `witting_interference/` -- experimental proposal for quantum-optics readers: single-photon reconstruction of the
  symplectic form of W(3,3) from Bargmann phases (soft-decision decoding, 1.6-3.2e4 photons, systematic floor eps ~ 0.22),
  34-shot quantum-switch Heisenberg test, rank witness, one-schedule protocol.
- `triality_mod2_mod3/` -- two-page note for the quantum-code track: the D4 GKP-to-toric obstruction group is the
  tritangent-plane triality of W(F4) reduced mod 2 (non-split); mod 3 (W(3,3) point, tetracode, GL(2,3)) triality splits;
  glue-module equivariance test and its -1 caveat.

Shared objects: the 40 Witting states = points of W(3,3); the tetracode = symplectic evaluation code at a point =
E8/A2^4 glue; the repetition code = E6/A2^3 glue; tritangent planes = D4 subsystems of E6 (45).

## Certified identities (script -> data -> test in tests/test_toe_pass12811.py)

| identity | script |
|---|---|
| 40 W(3,3) points = sign-even partitions of the E6 cubic (40 vs 160) | analysis/explore_pass12857b_sign_rule.py |
| 160 odd partitions = flags of W(3,3) (stabiliser 324) | analysis/explore_pass12858a_chirality_cocycle_flags.py |
| E6 reflections act antiunitarily on the Witting states; W(E6) sign character = Bargmann chirality | analysis/explore_pass12857g_reflections_are_antiunitary.py |
| arg Delta = 30 chi (or -90 chi on hyperbolic lines), chi = symplectic triple product mod 3 | analysis/explore_pass12858a_chirality_cocycle_flags.py |
| b1 = 0 of the triangle complex; 501 phases reconstruct the symplectic form (39-dim gauge) | analysis/explore_pass12859a_..., explore_pass12860a_... |
| tetracode = symplectic evaluation code of p^perp/p = E8/A2^4 glue; point stabiliser acts by GL(2,3) | analysis/explore_pass12860a_tetracode_heisenberg_homology.py |
| Heisenberg commutator eigenphases (1, w^-1 x3) on the Witting states | analysis/explore_pass12860a_tetracode_heisenberg_homology.py |
| tetracode state is AME(4,3); induced involution is A1^2, fixed partial spread = meet of two root spreads | analysis/explore_pass12861a_..., explore_pass12862a_..., explore_pass12863a_... |
| 45 tritangent planes = 45 D4 subsystems; stabiliser = Aut(D4) = W(F4); 27 = 3 + 8v + 8s + 8c | analysis/explore_pass12865a_..., explore_pass12866a_..., explore_pass12867a_... |
| parallel D4 GKP obstruction group = subgroup of W(F4) mod 2 (explicit isomorphism, non-split triality) | analysis/explore_pass12869a_up_clebsch_iso48.py |
| no equivariant Pauli embedding mod 3 either (plain, sign-twisted, anti-symplectic) | analysis/explore_pass12873a_..., explore_pass12874a_... |
| Tian-Yau cover h21 = 23 with Z3 characters (9,7,7); 15/165 family triples allowed at the Fermat point | analysis/explore_pass12873a_..., explore_pass12874a_... |
| single-photon reconstruction: soft BP, 1.6-3.2e4 photons, systematic floor eps ~ 0.22 | analysis/explore_pass12866b_..., 12867b_..., 12868b_..., 12870a_... |
| Koide Q = (1 + 1/r)/3, r = trivial/doublet Z3 norm ratio of sqrt(m); leptons r = 1.000018 | analysis/explore_pass12875a_koide_e8_coloring.py |
| Bargmann law <=> Eisenstein gauge; 240 phase lifts = E8 roots (reflection-closed) | analysis/explore_pass12875a_koide_e8_coloring.py |
| Witting orthogonality graph: partial ovoid 7, chromatic number 6, clique 4 | analysis/explore_pass12875a_koide_e8_coloring.py |
| CKM held-out test falsifies rank-one democracy + corrections (V_us ~ 0.7, V_cb ~ 0.01) | analysis/explore_pass12875b_ty_texture_ckm.py |
| 40 Witting states = complex projective 3-design (not 4) | analysis/explore_pass12876a_design_27_walk.py |
| 27 non-orthogonal partners of a state = 27 lines: skew <=> |arg Delta(p,a,b)| = 30 deg (Schlaefli skew graph) | analysis/explore_pass12876a_design_27_walk.py |
| hyperbolic triangles <=> E8 hexagons contain an A2 subsystem (6 root triples) | analysis/explore_pass12876b_ckm_koide_coloring_hexagons.py |
| CKM: rank-one + corrections gives |V_cb| ~ |V_ub| for all (rho, theta) -- structural failure | analysis/explore_pass12876b_ckm_koide_coloring_hexagons.py |
| 27 partners of p project onto p^perp as the qutrit Hesse SIC (9 rays x 3); fibres are tritangent planes; the SIC partition is a W(3,3) point (sign-even) | analysis/explore_pass12877a_magic_sic_lovasz.py, explore_pass12877b_sic_partition_class.py |
| state-independent contextuality at the Lovasz bound: alpha = 7, theta = 10 = sum_v |<v|psi>|^2 for every psi | analysis/explore_pass12877a_magic_sic_lovasz.py |
| shadow tomography: Witting bases give fidelity-estimator variance exactly 1 for all pure targets (MUBs up to 1.78) | analysis/explore_pass12877c_shadows_ckm_colouring.py |
| p^perp = 4 qutrit MUBs (lines through p) + Hesse SIC (Hesse configuration); SIC states = strange states (mana log 5/3) | analysis/explore_pass12878a_qutrit_frame_magic.py |
| Witting = tight 3-design and Levenstein-optimal packing (mu^2 = 1/3); 360 projected SIC rays = 3-design | analysis/explore_pass12878a_..., explore_pass12878b_... |
| democratic Hankel point: exact up/down alignment (CKM = 1); delta_d ~ 0.01 gives V_us ~ 0.2, V_cb ~ 0 | analysis/explore_pass12878b_hankel_ckm_tight_search.py |
| quantum walk search on W(3,3): 0.957 at t = 10.4 ~ pi sqrt(N)/2 | analysis/explore_pass12878b_hankel_ckm_tight_search.py |
| stabiliser of a Witting state: 648, kernel on its 4 lines = 3^{1+2} x 2 (point-stabiliser structure) | analysis/explore_pass12879a_symmetry_colouring_design.py |
| Witting symmetry group = unitary 3-design, not 4 (frame potentials 1, 2, 6, 25); Pauli symmetries {II, XY, YI, ZY} | analysis/explore_pass12879a_symmetry_colouring_design.py |
| Witting KS pseudo-telepathy game: classical value 0.975 (ILP), quantum 1 | analysis/explore_pass12879b_ckm_strange_ksgame.py |
| heralded strange states: probability 2/3, fidelity 0.9966 at eps = 0.1 | analysis/explore_pass12879b_ckm_strange_ksgame.py |
| Witting complement = hyperplane section of the Fermat cubic surface: 27 lines -> 9 flexes x 3 (tritangent planes); SIC vectors = Hesse-pencil base points | analysis/explore_pass12880a_css_fermat_sicpovm.py |
| 27 partners project to a tight frame 6*1_3 on p^perp: the Hesse SIC-POVM | analysis/explore_pass12880a_css_fermat_sicpovm.py |
| no CSS code from iso/hyperbolic lines (intersections 0 or 1); incidence 2-rank 25 | analysis/explore_pass12880a_css_fermat_sicpovm.py |
| Gauss sums: A2 c=2, E6 c=6, A2^3+repetition = E6 discriminant, A2^4+tetracode c = 0 mod 8 | analysis/explore_pass12880b_ckm23_game_gauss.py |
| E8 at a Witting state: 240 = 6 (A2 of p) + 72 (E6 from the 12 orthogonal states) + 162 (27 partners); meet/skew = E6 weight inner products (-2/3 / 1/3) | analysis/explore_pass12881a_e8_hessian_phase_space.py |
| stabiliser image on p^perp = Hessian group 216 (qutrit Clifford); MUBs = AG(2,3) striations; no invariant cubic | analysis/explore_pass12881a_e8_hessian_phase_space.py |
| balanced Tian-Yau triples: 9 certified (one class), each L_i one family, no 27bar, 36-line-curve Bianchi, U(1)^2 selection rule lifted | analysis/explore_pass12882[a-f]_*.py |
| Tian-Yau cubic 27_1 27_2 27_3 computed (Cech/Massey on Sx, mod 10009 and 10039): cover tensor 6 entries, all +-3 w^k, flattening ranks 3 | analysis/explore_pass12883a_tianyau_yukawa_cech.py |
| Z3 quotient: each family space regular; 6 of 9 equivariant structures give a nonzero quotient coupling | analysis/explore_pass12883b_z3_quotient_yukawa.py |
| trinification textures: zero-diagonal mass matrices; class A (18/54) has invariant r = -1 exactly -> det M = 0, one massless up and down generation; class B (36/54) single-Higgs rank 1 | analysis/explore_pass12883e_..., explore_pass12883f_cp_invariant.py |
| 36 hidden L'+L'^-1 cancel the five-brane class exactly at a common slope-zero ample J (margin 0.004) | analysis/explore_pass12883d_hidden_anomaly_free.py |
| D-flat lemma: psi charges on 27 = 16(+1), 10(-2), 1(+4); SM-singlet VEVs from 27s alone are never D-flat; no forced 27bar among 297 balanced triples | analysis/explore_pass12883c_spectrum_dflat_hidden.py |
| singlet cubic 1_12 1_23 1_31 computed: exact dims (24,6,24) cover / (8,2,8) quotient; vanishes on p-image; all 9 quotient blocks have explicit cubic F-flat all-nonzero points (2 primes) | analysis/explore_pass12884a_..., explore_pass12884b_singlet_pencil_fflat.py |
| first-generation protection: invariant first-order det shift delta = u^T M1 w is nonzero for generic singlet VEV but vanishes on the whole sampled F-flat variety -> m1 starts at second order | analysis/explore_pass12884c_quartic_mass.py, explore_pass12884d_first_generation_mass.py |
| vector-like 27+27bar from bilinear moduli only on factorised loci where X acquires Z3-fixed ODPs (Z3 weights 1,1,2,2): conifold-type no-go | analysis/explore_pass12884e_..., explore_pass12884j_jumping_nodes.py |
| family Yukawa tensor = Levi-Civita eps_abc (exact over Q(w)); geometric Z3 = signed cyclic shift inside emergent family SL(3) | analysis/explore_pass12884f_yukawa_tensor_orbit.py, explore_pass12884h_family_su3_z3.py |
| eps as 3-qutrit state = Aharonov state = encoded strange state of the <XXX,ZZZ> code, mana log(5/3) (= Hesse SIC strange state) | analysis/explore_pass12884i_aharonov_yukawa_magic.py |
| class-A Kaehler requirement: (K^Q ratio)(K^R ratio) >= (m3/m2)^2 (~7.8e4 up, ~2.7e3 down); families numerically distinct | analysis/explore_pass12884g_kahler_structure.py |
| correction: the 9 balanced triples share invariants but are NOT related by Fermat-point holomorphic symmetries (27 diagonal + x<->y normaliser) | analysis/explore_pass12885a_triple_symmetry_hesse.py |
| first-order lifting = ONE Higgs-independent functional delta0; F-flat singlet span (6) inside ker delta0 (7), mod p-image | analysis/explore_pass12885b_fflat_protection_structure.py |
| 27bar no-go survives invariant cubic deformations of Sx (94 jumps, all through moved fixed points, singular) | analysis/explore_pass12885c_deformed_surface_jumping.py |
| E6 = A2^3 + repetition glue: 27 = even-permutation classes, 27bar = odd; eps Yukawa = 27-indicator minus 27bar-indicator | analysis/explore_pass12885e_e6_glue_code_yukawa.py |
| E8 = A2^4 + tetracode; tetracode state (mana 0) with bundle qutrit projected on the strange state = family Yukawa (p = 1/3, mana log 5/3) | analysis/explore_pass12885g_e8_tetracode_injection.py |
| slope-zero hidden-compatible J equidistant from 12 curve walls; slope-zero locus reaches the wall (hierarchy is a modulus, given BBCLP Lambda) | analysis/explore_pass12885f_kahler_wall.py |
| mana of physical Yukawa over Kaehler deformations 0.005-1.0, weak correlation with hierarchy (no fixed magic cost) | analysis/explore_pass12885d_magic_vs_hierarchy.py |
| W(E6) centraliser monodromy: the 9 triples form at most 4 classes ({0,1,2,3},{4,7},{5},{6,8}) | analysis/explore_pass12886a_we6_monodromy_triples.py |
| Z3 characters Pontryagin-dual to A2 glue classes; Fourier(eps) = eps reproduces computed support; block charge = <h, class> | analysis/explore_pass12886b_character_glue_duality.py |
| family cubic det[nu1|nu2|nu3]: stabiliser sl3+sl3 (dim 16) = Jordan M3(C) structure group; right Cartan = bundle U(1)^2; Z3 on left | analysis/explore_pass12886f_jordan_family_symmetry.py, explore_pass12886c_orbit_tangency.py |
| protection is character-level: equal-character singlet block F-flat => f1 = 0; other blocks f1 not orbit-tangent but delta = 0 | analysis/explore_pass12886c_orbit_tangency.py |
| conifold 27bar no-go survives x1x2x3, x2^3 and complex combinations (63 more jumps) | analysis/explore_pass12886d_conifold_nogo_more_deformations.py |
| FS-proxy character norms of the L1 family equal to 0.4%: no hierarchy from Fermat-point structure | analysis/explore_pass12886e_character_kahler_proxy.py |
| hidden E7: n56 <= 2, b in {54,48,42}, always condenses; naive m_3/2 ~ 1e7-1e8 GeV | analysis/explore_pass12886g_hidden_e7_condensation.py |
| Bell nonlocality (LP, optimised Fourier settings): GHZ 0.628, Yukawa/Aharonov 0.696; hierarchy raises v* to 0.85 | analysis/explore_pass12886h_yukawa_nonlocality.py |
| family-Yukawa code = [[3,1,2]]_3 (logical classes = E6 glue cosets): any single family erasure exactly correctable | analysis/explore_pass12887a_yukawa_code_erasure.py |
| mirror x<->y (markings agree): 9 triples = 2 classes up to monodromy+mirror; triple 5 computed: Levi-Civita too (universal eps) | analysis/explore_pass12888a_mirror_classes.py, explore_pass12888b_triple5_yukawa.py |
| conifold no-go is a theorem at the Fermat point (minor factorisation at 3 primes + symbolic singularity over Q(w)) | analysis/explore_pass12888c_conifold_nogo_proof.py |
| single-arrow nilpotency: deformed cubic = f0 + eps f1 exactly; equal-character F-flat => light generation exactly massless on that branch | papers/couplings_from_geometry (pass 12888 paragraph) |
| parallel E6 cubic support = full <XXX,ZZZ> glue code (symmetric); family cubic = antisymmetric encoded strange state | analysis/explore_pass12888d_parallel_e6_glue_check.py |
| conifold no-go at Fermat point proved in characteristic 0 (exact minors over Q(w)) | analysis/explore_pass12889a_exact_minor_factorisation.py |
| correction: FS-proxy character 'degeneracy' (12886e) is basis-dependent, not physical | papers/couplings_from_geometry (pass 12889) |
| second-order U(1)^2 rules: every diagonal mass entry reachable at order <= 2 on the D-flat ray; triple 5 singlet sector mirrors triple 0 | analysis/explore_pass12889b_second_order_rules_triple5_singlets.py |
| triple 5 equivariant: actions = common shift in eps-frame, identical character support (2 primes) -> both classes same textures/r=-1 | analysis/explore_pass12890a_triple5_equivariant.py |
| gauge x family: tr(QLR)(x)eps sym dim 34 = 26+10-2, (eps(x)eps)(x)eps 26 = 18+10-2: no enhancement | analysis/explore_pass12890b_gauge_family_symmetry.py |
| class A: exact accidental baryon number of the superpotential to all orders in singlets; det M_D = 0 -> massless exotic triplet along <S> (harmless: B exact); class B violates B | analysis/explore_pass12891a_baryon_number_proton.py |
| NEW core TOE paper papers/toe_core/toe_core.tex (9 pp): only the chain W(3,3) -> couplings -> E6/E8 -> Tian-Yau families/flavour -> gravity/dark energy, with status table; archive stays in couplings_from_geometry | papers/toe_core |
| audit: triples 1,2,3 computed directly -> all 9 Levi-Civita (5 direct + 4 mirror); monodromy classes corrected to 'at least 4' | analysis/explore_pass12893a_triple_yukawa_direct.py |
| threshold solution reproduced (1-loop): M_V ~ 0.83 mu_*, M_H ~ mu_*/70-620 (content-dependent); couplings matched, not predicted | analysis/explore_pass12893b_threshold_audit.py |
| p -> e+ pi0: tau ~ 1.2e35 yr (5e34-5e35), above Super-K, at Hyper-K reach | analysis/explore_pass12893c_proton_lifetime.py |
| 27bar source: 288 forced vector-like balanced triples at |c1|<=4, all slope-zero, 45 pass Bianchi bound, all 45 effective with hidden L' | analysis/explore_pass12893d_vectorlike_box4.py |
| D-flat + cubic F-flat SM vacuum with 27bar in two families: L_a = n E33, L_b = s E32 + conjugates; unbroken su(2)+u(1) | analysis/explore_pass12894b_dflat_sm_vacuum.py |
| two-loop threshold audit reproduces archive exactly with fermionic doublets (10^15.887, 0.877 mu_*, mu_*/86); M_H content-dependent 1e12-4e14 | analysis/explore_pass12894c_two_loop_thresholds.py |
| negative (bounded): none of the 45 vector-like models has a hidden L' (60 tried each) jointly slope-zero | analysis/explore_pass12894a_vectorlike_hidden_slope.py |
| LEPTON-BARYON DICHOTOMY: LLL <=> QQQ <=> RRR in all 54 cases (all orders): lepton masses select class B (B violated, triplets near mu_*) | analysis/explore_pass12895b_lepton_baryon_dichotomy.py |
| minimal det L neutral sector: 6 heavy + 6 EW + 3 seesaw-light, but light states are singlets; active nu get EW-scale Dirac masses | analysis/explore_pass12895c_neutral_lepton_spectrum.py |
| SUSY-scale loop: link matching needs m_S >~ 1e11 GeV; hidden E7 then needs alpha_hid^-1(mu_*) ~ 17-22 | analysis/explore_pass12895d_susy_scale_consistency.py |
| wide hidden search: 0 of 117648 hidden U(1) pass necessary filters for any of the 45 vector-like models | analysis/explore_pass12895a_hidden_wide_search.py |
| class B: monomial quark textures -> tree-level CKM is a permutation (180 trials); mixing from singlet corrections | analysis/explore_pass12896a_classB_ckm.py |
| hidden rank-2 extensions satisfy necessary conditions for all 45 vector-like models (h1(2L') >= 18); stability open | analysis/explore_pass12896b_hidden_extension.py |
| two-loop SUSY window: link matching needs m_S >~ 1e13 GeV | analysis/explore_pass12896c_two_loop_susy_scale.py |
| class-B proton decay: Super-K needs M_D >~ mu_* with m_S >~ 1e14 or M_D >~ 2 mu_*; tau ~ 4-9e34 yr | analysis/explore_pass12896d_classB_proton.py |
| hidden-extension stability: sufficient test fails (forced sections of -L'-N in the slope window); lifting/cup product open | analysis/explore_pass12897a_hidden_extension_stability.py |
| class-B mixing: 1_23 first-order corrections fill off-pattern entries in all 36 cases -> one CKM angle at O(eps) | analysis/explore_pass12897b_classB_mixing_texture.py |
| lepton triangle theorem: zero-diagonal complex symmetric => sigma3 <= sigma1 + sigma2; tree-level class-B LLL texture excluded (leptons violate by 94%) | analysis/explore_pass12898a_lepton_texture.py |
| first-order 1_23 channel allows the diagonal lepton entry in all 36 class-B cases (tau mass at O(eps)) | analysis/explore_pass12898b_lepton_diagonal.py |

## Pass 12899 — Majorana selection, tau from first order, two-family vector-like models
- `analysis/explore_pass12899a_majorana_selection.py`: 27^2 27bar^2 Majorana needs {i,j}={k,l}. With all three families no EW-scale neutral states remain; with two families, four do. Singlet VEVs give the third nu^c an eps^2 Majorana mass, which removes them: M_R ~ M diag(1,1,eps^2). U(1)^2 level only.
- `analysis/explore_pass12899b_tau_b_diagonal.py`: |d|/m_tau >= 0.31 (Weyl + triangle bound); numerical fit 0.94. The tau mass is first-order, so m_tau/m_b ~ eps|C|/y_b (tension with small eps).
- `analysis/explore_pass12899c_three_family_vectorlike.py`: all 288 (and all 45 Bianchi-viable) vector-like models have 27bar pairs in exactly two families.
- `analysis/TOE_PASS12899_TYPE2_KOSZUL_LIFT_PLAN.md`: design note for the 1_12/1_31 channels.
- Core paper: Majorana and tau paragraphs, flavour-status table.

## Pass 12900 — three-channel CKM, single-channel constraints, b-family link, rescue-singlet F-terms, type-2 solvability
- `analysis/explore_pass12900a_ckm_three_channels.py`: U(1)^2 entries and Higgs labels of the 1_23, 1_31 and 1_12 channels. The 1_31 and 1_12 channels add different-Higgs terms to every zeroth-order entry, which breaks the parallel common-shear obstruction. Fits at selection level.
- `analysis/explore_pass12900d_ckm_warmstart.py`: warm-started fits. chi2 is 1.16 with 1_23 alone; with all channels it is 0.27 (P1) and 0.10 (P2).
- `analysis/explore_pass12900e_vub_sum_rule.py`: single-channel fits give |V_ub|/(|V_us||V_cb|) = 1.09-1.12 (data 0.40), so the single-channel texture is excluded.
- `analysis/explore_pass12900f_single_channel_factorisation.py`: exact (sympy) left-handed constraints of the single-channel texture. P1: H13 H22 = H12 H23. P2: H12 = 0. Both are broken by the other channels.
- `analysis/explore_pass12900g_neutrino_scale_map.py`: m3 = 0.05 eV needs M_R3 between 2.5e9 and 7e14 GeV and m_D3 between 0.35 and 187 GeV across the scan. Perturbative everywhere; leptogenesis is kinematically open. With the eps^4 eigenvalue (parallel 355c33987), M_R3 = 2.5e7-6e13 GeV, and 15/18 cases are above the Davidson-Ibarra bound.
- `analysis/explore_pass12900h_lepton_down_link.py`: the lepton tree matrix is fixed by the down Higgs vector. Exact lepton fits occur only when m_b is carried by h^d_1 (the tau-feeding family), with eps|C|/y between 1.6 and 2.9.
- `analysis/explore_pass12900b_vectorlike_singlet_lifting.py`: all 45 models have a forced rescue singlet (at least 18 invariant modes, by Lefschetz). Its renormalisable coupling 27_c 27b_x 1_xc gives a square 3x3 F-term map (k_x = 3), so compatibility requires det lambda(s) = 0.
- `analysis/explore_pass12900c_type2_lift_solvability.py`: H^3(A, L-N) = 0 and H^2(A, L) = 0 for L2 and L3, so the type-2 lift is unobstructed.
