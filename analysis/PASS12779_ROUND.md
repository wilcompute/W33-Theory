# Pass 12779 round (Claude track)

Baseline 49cb1d141 (Pass 12778). This pass builds on the other track's per-representative mixed coefficients (`toe_20261201d_all_channel_mixed.json`) and their phase-interference work (2026-12-01e), which they found first.

## 1. Simultaneous caging (`explore_pass12779_simcage.py`)
With Z3 link phases the hopping coefficient is C(k) + D(k) g^2, where D is the fifth-order mixed matter-hopping term. Pass 12778's patterns minimised C alone, and for the balanced code that leaves D uncaged: 39.7 -> 4.7, so D g^2 exceeds C = 0.029 already at g/Delta ~ 0.08. We therefore searched exhaustively over all 3^15 Z3 patterns for the minimum of max_{g <= 0.2} |C + D g^2|.

g_m/|J| is the exact two-block J times the mixed factor |C + D g^2|/|C|. The factor is perturbative and least reliable at g/Delta = 0.3.

| code, pattern | 0.05 | 0.1 | 0.15 | 0.2 | 0.25 | 0.3 |
|---|---|---|---|---|---|---|
| balanced, C-only | 382 | 55 | 15 | 7.6 | 4.8 | 2.3 |
| balanced, **simultaneous** | 82 | 169 | 884 | 534 | 136 | 41 |
| local 8+6, C-only | 27 | 27 | 34 | 50 | 38 | 9.1 |
| local 8+6, **simultaneous** | 36 | 46 | 85 | 288 | 235 | 45 |

**Caging capacity.** Only relative phases matter, so the usable real parameters number r = rank_R{sigma_v - sigma_0}. Each cancelled order is one complex equation (2 real constraints), so generically k simultaneous orders need r >= 2k, and the capacity is floor(r/2).

| code | hopping reps | r | capacity |
|---|---|---|---|
| original | 25 | 10 | 5 |
| balanced 15-qutrit | 16 | 9 | 4 |
| local 8+6 | 4 | 3 | 1 |

This explains why the other track's continuous phases cancel both C and D for the balanced code but not for the local one (residual 0.037). It also inverts the Pass 12778 frontier logic: with caging, **large hopping classes are a resource**, and the original SM code has the largest capacity.

## 2. Static 3-sublattice realisation (`explore_pass12779_sublattice.py`)
Sector kappa_v = c(v) k with c = x + y (mod 3) gives link patterns +k on (1,0) and (0,1) bonds and -k on (1,1) bonds. Every bond is caged, but J -> J e^{-i phi} on one bond direction, so the flux per triangle is 3 phi rather than phi.

On the 3x3 torus the nine sectors stay degenerate to <= 0.015 J at g/J >= 20 for every phi. phi = -2pi/3 (flux 3 phi = 0) reproduces phi = 0 exactly. The colouring closes on L x L tori only for L = 0 mod 3: 3x3 and 6x6 work, 3x4 does not.

## 3. Where caging comes from, and the SM holonomy (`explore_pass12779_holonomy.py`, `_subholonomy.py`)
The 16 hopping representatives of the balanced code fall into two families:
- **gauge-neutral, 7 representatives:** L L e^c, L Q d^c (x3), L Q-bar u-bar^c (x3); B = 0, L = +1; amplitude sum 1.029;
- **coloured, 9 representatives:** e^c Q Q, e^c u-bar^c d-bar^c, Q u-bar^c L-bar, each in 3 colour orientations; Y = 4/3, B = 2/3, L = -1; amplitude sum 3.06.

The neutral family is exactly the baryon-triality-allowed lepton-number-violating operator set (section 4). **The emergent gauge theory's matter hopping is carried by the RPV-type operators,** coherently mixed with coloured partners that differ from them by stabilizers.

A link-phase pattern that is an SM-charge holonomy, k in span(6Y, 2T3, colour Cartans, 3B, L, 1) mod 3, acts on these families as follows:

| holonomy | best leading abs(C_J) | suppression | leading R |
|---|---|---|---|
| centre only (3B mod 3 = colour triality) | 2.70 | 1.5x | 1.5 |
| electroweak only, lepton only | 2.70 | 1.5x | 1.5 |
| **colour Cartans** | **1.029** | **4.0x** | **3.9** |
| all (2 colour_0 + 3B + 2L + 1) | 0.575 | 7.1x | 7.0 |
| unrestricted Z3 optimum (other track) | 7/240 | 140x | 137 |

- **Colour flux cancels the coloured family exactly.** A colour Cartan flux gives the three colour orientations of each coloured representative the phases 1, omega, omega^2, which sum to zero. What remains is exactly the neutral sum 1.029.
- **The best SM holonomy deconfines the bare balanced code.** Exact two-block g_m/|J| is 7.9-16.7 for g/Delta = 0.05-0.3.
- **No gauge flux can cage further.** The neutral residue carries identical SM charges on all seven representatives. Full caging needs flavour-component-specific phases.

Within the SM gauge group, then, colour magnetic flux threading the vertex deconfines the emergent Z3 gauge theory, the reverse of colour flux's role in QCD.

## 4. Baryon-triality phenomenology (`explore_pass12779_rpv.py`, `_charged.py`, `_rd.py`)
- **RPV-type operators need N.** Every weight-3 holomorphic allowed operator carries nu^c: L Q d^c N^2 and L L e^c N^2 (conjugates with N). No bare LQd or LLe is allowed, and QQQL and u^c d^c d^c are absent. Triality-type RPV couplings exist only dressed by N, so they switch on with <nu-tilde^c>, as in the munuSSM.
- **Charged-scalar theorem** (exhaustive: 102 gauge-neutral Delta B = 0 four-field operators, 0 violations). An operator is code-allowed **iff** it factorises into two colour-singlet Yukawa pairs (doublet x singlet) of electric charge +-1. Vector-current operators, (L-bar L)(Q-bar Q), (Q-bar Q)^2 and (d-bar u)(u-bar d), are all forbidden, and so are the neutral-pair components of the Yukawa-pair types. Example: of the e_ij contraction of (Q^i u^c)(Q^j d^c) only (d_L u^c)(u_L d^c) survives, not (u_L u^c)(d_L d^c).
- **Interpretation.** In left-right language the code keeps exactly the off-diagonal (charged) bidoublet exchange (T3_L = +T3_R pairs), consistent with the checks being twisted along SU(2)_L x SU(2)_R. Because SU(2)_L relates the charged and neutral components of O_ledq and O_lequ, the selection is a below-electroweak-scale (LEFT) pattern.
- **Hook: scalar charged currents without neutral partners.** The pattern allows b -> c tau nu scalar operators and forbids their (e-bar e)(q-bar q) and B_s -> mu mu-type neutral partners. Current data (2026 combination: R(D) = 0.337 +- 0.022, R(D*) = 0.262 +- 0.010, rho = -0.51) prefer a single C_SL ~ 0.095 (chi^2 0.22) over vector C_VL (0.94) and the SM (5.85). That is suggestive, not decisive (Delta chi^2 ~ 0.7). The fit uses the standard numerical dependences; D* polarization measurements can discriminate.

## 5. Protocol cost: the transverse field is not the route (`explore_pass12778_hscan.py`)

| h | t_ab | partners of f_a | bare 243-state max P_b | gates | E_max / abs(t_ab) |
|---|---|---|---|---|---|
| 0.3 | -1.14e-3 | 21 | 0.565 | 2.2e5 | 2.0e4 |
| 0.4 | -4.15e-3 | 21 | 0.030 | 8.1e4 | 6.2e3 |
| 0.5 | -2.63e-3 | 241 | 0.150 | 1.6e5 | 1.1e4 |

t_ab grows about h^4.5 up to h ~ 0.4 and then falls. By h = 0.5 the flat manifold is no longer a perturbative multiplet (f_a couples to 241 of 243 states). The best gain is about 2.7x at h ~ 0.4, and it needs re-optimised isolation fields because the resonant partners move. Together with the E_max/t_ab bound, no tuning of the microscopic model reaches the needed ~10^3. Only simulating H_eff directly would, and that gives up the microscopic test.

## 6. Potts order: walking (`explore_pass12778_dmrg.py`)
Q = 3 lies 0.4-0.8 above the 3D Potts threshold Q_c = 2.2-2.62 (MCRG; cluster Monte Carlo). That is the walking regime of Gorbenko-Rychkov-Zan: RG flow passes near a pair of complex fixed points, giving a finite but long xi (~10) and drifting effective exponents. A 2025 fuzzy-sphere study of exactly this transition finds approximate conformality, a drifting S3-singlet dimension near 3, and concludes the transition is discontinuous and pseudocritical (Phys. Rev. B 112, 024436). Our falling steepness is this pseudocriticality.

W = 3 iDMRG (chi = 100), xi in columns vs g/J: 2.0: 0.55, 2.1: 0.59, 2.2: 0.63, 2.3: 0.67, 2.4: 0.73, 2.5: 0.78, 2.6: 0.85, 2.7: 0.92, 2.8: 1.01, 2.9: 1.12, 3.0: 1.24, 3.1: 1.39, 3.2: 1.58, 3.3: 1.82, 3.4: 2.16, 3.6: 3.40, 3.8: 9.25. The correlation length grows steeply near g/J ~ 3.8 on the W = 3 cylinder (the transition shifts upward on thin cylinders). **Addendum (fine grids, chi = 100 and 200; `data/explore_pass12779_dmrg_merged.json`).**

| width | transition g/J | xi at chi = 100 | xi at chi = 200 | entropy across a 0.01 step |
|---|---|---|---|---|
| 3 | ~3.87 | 37 | 70 | 1.31 -> 0.90 |
| 4 | ~3.96 | 22 (3.96) | 25.8 (3.97) | 1.26 -> 0.94 |

xi roughly doubles from chi = 100 to 200 at both widths: finite-entanglement scaling at a quasi-1D critical point. A fixed-width infinite cylinder is a 1+1D system, so for W << xi_2D (~10-20) its transition is 1D-critical whatever the 2D order. An interim reading of flat xi_max(W) at chi = 100 was a bond-dimension artifact and is withdrawn. Cylinders of width 3-4 cannot decide the 2D order; the literature (3D Potts walking, fuzzy sphere, the Z3 Kitaev-Potts first-order breakdown, arXiv:1503.05957) is the basis for "weakly first order".

## 7. Exact nonperturbative phase optimisation (`explore_pass12779_exactopt.py`)
Powell minimisation of the exact two-block |J(theta; g)| over continuous link phases, started from the Pass 12778 Z3 optima. g_m/|J| at g/Delta = 0.05, 0.1, 0.15, 0.2, 0.25, 0.3:

| code | target g | ratios |
|---|---|---|
| original (capacity 5) | 0.2 | 0.00101, 0.0366, 0.578, exact zero, 11.5, 8.19 |
| original (capacity 5) | 0.3 | 0.00153, 0.0482, 0.518, 3.98, 28.9, exact zero |
| balanced15 (capacity 4) | 0.2 | 59.1, 98.1, 220, exact zero, 418, 192 |
| balanced15 (capacity 4) | 0.3 | 15.1, 21, 31.5, 66.7, 188, exact zero |
| local_8p6 (capacity 1) | 0.2 | 49.1, 99.3, 310, exact zero, 438, 93.6 |
| local_8p6 (capacity 1) | 0.3 | 30.1, 43.1, 72.4, 142, 208, exact zero |

- **Exact nonperturbative cages exist.** Every code can place an exact zero of the logical hopping (three momentum levels degenerate) at any chosen g.
- **For the balanced and 8+6 codes the zero is broad.** Once the leading coefficient cancels, J near its zero grows only like (g - g*) x next order. The 8+6 code reaches 49-438 against the Z3 pattern's 24-35, despite caging capacity 1.
- **The original code is limited by its matter gap, not by J.** Its g_m ~ g^7 collapses at small g. Point-targeting therefore looks fine-tuned, and a sum-of-logs window objective is gamed by a single zero.
- **Minimax over the window** (`explore_pass12779_window_minimax.py`, minimising max_{g in 0.15-0.3} log|J|) gives the honest robust result for the original code: 1.61 / 14.6 / 138 / 443 at g/Delta = 0.15 / 0.2 / 0.25 / 0.3, against the Z3 pattern's 2.47 / 6.6 / 15.7 / 16.8. The original SM code is robustly deconfined for g/Delta >~ 0.17.

## 8. Addendum: universal colour filtering (`explore_pass12779_families.py`)

| code | hopping reps | gauge-neutral family | coloured family | colour flux alone | best SM holonomy |
|---|---|---|---|---|---|
| original | 25 | 7, amp 2.08: L L e^c, L Q d^c, L Q-bar u-bar^c | 18, amp 12.0 | 6.8x | 12.2x (exact max 1.8: not deconfined) |
| balanced 15 | 16 | 7, amp 1.03: same set | 9, amp 3.06 | 4.0x | 7.1x (exact 7.9-16.7: deconfined) |
| local 8+6 | 4 | 4, amp 0.66: L L e^c, L Q d^c | **0** | 1x | 1x |

- **The neutral family is a labelling invariant.** In every SM-labelled code it is the same triality-allowed L-violating set, and it is the irreducible floor reachable by any gauge holonomy.
- **Colour flux removes the coloured family exactly** in every code (1 + omega + omega^2 = 0).
- **The 8+6 ancilla chain is colour filtering too.** It works because it removed every coloured representative, so ancilla engineering and colour flux are two realisations of the same mechanism.
- **Leptoquark remark.** The coloured partners carry the gauge quantum numbers (3-bar, 1, 4/3) of the S-tilde_1 scalar leptoquark, the state whose simultaneous leptoquark and diquark couplings destabilise the proton (Dorsner-Fajfer-Kosnik, arXiv:1204.0674). Colour filtering removes exactly this admixture. This is an identification of quantum numbers, not a dynamical leptoquark.
- **The hierarchy:** 8+6 deconfined at equal penalties; balanced deconfined by SM colour flux; original needs component-specific phases.

## 9. Addendum: family flux does not cage; the caging SU(3) is colour (`explore_pass12779_family.py`)
In the 45-qutrit three-generation code (minimum hopping weight 3, 120 representatives), the single-generation class (1,0,0) has 15 representatives, all inside one generation, so a family-SU(3) Cartan holonomy is a global phase (|C_J| = 6.75 for every t). The cross-generation class (1,1,1) has 15 representatives with one site per generation. These also carry identical per-generation sigma patterns, so family flux again does nothing (3.75), while unrestricted Z3 phases cage it 870x (to 0.0043).

## 10. Addendum: a formal E8 dictionary for the phase diagram (conjectural)
The other track proved E6 + A2 + U = E8 + U(3) and showed that the pointed E6_1 x A2_1 category is D(Z3) with c = 8 (2026-12-01g/h). D(Z3) = SU(3)_1 x conj(SU(3)_1) is the anyon theory of our deconfined phase. With (e, m) = (b + a, b - a), its two Lagrangian condensations map onto our phases:
- **Higgs phase** (charges e condense) = the subgroup a = b = the diagonal gluing of E6_1 x SU(3)_1 into E8_1;
- **confined phase** (fluxes m condense) = the subgroup a = -b = the anti-diagonal gluing into E8_1;
- **deconfined phase** = unglued E6_1 x SU(3)_1.

Fradkin-Shenker Higgs-confinement continuity becomes the A2 charge conjugation b -> -b, which exchanges the two gluings, and caging means "forbidding the E8 recombination". Their Brylinski-Kostant step (E8 minimal orbit reduced by E6 = sl3 nilcone through a threefold cover whose deck group is the Z3 centre) suggests reading the emergent gauge group as that deck group. These identifications are formal (anyon data and lattice gluings), not derived dynamics. Section 9 shows that the SU(3) acting on the hopping is colour, not family.


## References
- Gorbenko, Rychkov, Zan, JHEP 10 (2018) 108, arXiv:1808.04380 (walking and complex CFTs).
- Microscopic study of the 3D Potts transition via fuzzy sphere, arXiv:2501.14320 / PRB 112, 024436 (2025).
- Domanti, Bermudez, Amico, dynamical AB cages in a Z2 loop gauge theory, arXiv:2412.12425.
- Dreiner, Luhn, Murayama, Thormeier, baryon triality and neutrino masses, hep-ph/0610026.
- HFLAV averages of R(D), R(D*) (2025); 2026 combination per arXiv:2610.17653.
