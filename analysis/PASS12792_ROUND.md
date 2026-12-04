# Pass 12792 round (Claude track)

Baseline 7075dd1e6 (Pass 12791). Literature: Pace, Morampudi, Moessner and Laumann, PRL 127, 117205 (2021); Chandrasekharan and Wiese, hep-lat/9809084 (conjecture: spin j ~ 1-2 links may already have a Coulomb phase). Parallel commit read: 116f3ac0d (native closed-loop coefficient, adaptive spin-2 photon basis).

## 1. A faster, general spin-S GFMC (`explore_pass12792_spinS.py`)
- **Model:** H = (U/2) sum e^2 - J sum_p (U_p + U_p^dag) + V sum_p (U_p U_p^dag + U_p^dag U_p), with normalised links U_l = S^+/sqrt(S(S+1)), continuous-time GFMC, 20-generation forward walking and 8-block error bars. J = 4 reproduces the spin-1 normalisation of Passes 12789-12791 (U/J = 0.125 here is U/J_code = 0.5 there).
- **Speed:** a list-free numba kernel runs about 10x faster than the Pass 12791 code. The 3-hour L = 8 run of Pass 12790 was stopped and redone in 24 minutes.
- **Checks:**
  - S = 1 reproduces the Pass 12789 energies: -2.911 against -2.913 at L = 4.
  - **Exact RK point.** For S = 1 the normalised amplitudes are all 1, so at V = J each plaquette term is J times the graph Laplacian of its flip graph: positive semidefinite, with the equal-amplitude superposition as zero mode. The GFMC returns E0 = 0 exactly there, with a flat S_T.
  - **Forward walking has converged:** 10 and 20 generations agree within errors in every run.

## 2. Spin-1 links: coupling, polarisations, L = 8
Renormalised coupling g^2 = |k|/(2 S_T(q)), k = 2 sin(q/2), per transverse polarisation; alpha = g^2/4pi.

| run (S = 1) | q = pi/4 | pi/3 | pi/2 | 2pi/3 | pi |
|---|---|---|---|---|---|
| U/J = 0.125, L = 8 | 1.13 +- 0.10 | | 1.47 +- 0.06 | | 1.73 +- 0.12 |
| U/J = 0.125, L = 6 | | 1.41 +- 0.06 | | 1.75 +- 0.06 | 1.78 +- 0.04 |
| U = 0 (ring exchange only), L = 6 | | 0.88 +- 0.06 | | 1.30 +- 0.04 | 1.25 +- 0.04 |

- **Two transverse modes.** S_yy/S_zz over all 25 high-statistics points averages 1.01 with ~10% scatter, the statistical level.
- **L = 8 agrees with L = 6 where the momenta overlap,** and extends the shape to q = pi/4. There S_T sits above the free-photon line: g^2 decreases toward small q, from 1.75 at q = 2pi/3 to 1.13 at q = pi/4. The coupling therefore runs toward weaker values in the infrared over the accessible range. The infrared limit is not yet extracted; from the trend it is ~1 or below.
- **alpha for spin-1 links:**
  - ring exchange only: 1/14 at q = pi/3;
  - U/J = 0.125: 1/9 at q = pi/3, and 1/11 at q = pi/4 (L = 8).
- **Agreement with quantum spin ice.** Pace, Morampudi, Moessner and Laumann (PRL 127, 117205 (2021)) find alpha ~ 0.08 at the ring-only point of spin-1/2 ice, with deconfinement up to alpha_c ~ 0.2. Our spin-1 values (0.07-0.11) agree.
- **Correction to Pass 12791.** The "floor independent of U" was overstated: g^2 rises from 0.88 (U = 0) to 1.41 (U/J = 0.125) at fixed q. The Pass 12791 points with 40 walkers were noisier than their quoted ~15%.

## 3. The approach to the RK point is not resolvable at L = 6
At U = 0 with V/J = -0.5, 0, 0.5, 0.8, g^2(pi/3) = 0.98, 0.88, 1.01, 0.89 (+-0.03-0.07): no trend. alpha -> 0 at the RK point (as sqrt(1 - V/J) in quantum spin ice) requires the free-photon window k < k* ~ c, and k* falls below the lattice's smallest momentum as V -> J. This needs L >= 12 near V/J ~ 0.8.

## 4. Larger spin, and a guide systematic (`data/explore_pass12792_guidescan.json`)
**Guide dependence.** The local guide psi_T = exp(-Kg sum e^2/2) biases finite-population GFMC when it is mismatched: the walker population collapses, and the mixed energy, which should be guide-independent, rises. For S = 1, Kg = 0.15 / 0.3 / 0.5 / 0.8 / 1.5 give E0/plaq = -2.80 / -2.87 / -2.89 / -2.83 / -1.66, and Kg = 1.5 returns a spurious RK-flat shape. We therefore select, for each S, the guide with the lowest energy (least population-control bias), at U = 0.5, J = 4, L = 6:

| S | best Kg | E0/plaq | g^2(pi/3) | g^2 at the next-best guide | alpha(pi/3) |
|---|---|---|---|---|---|
| 1 | 0.5 | -2.893 | 1.41 +- 0.06 | 1.40 (Kg 0.3) | 1/9 |
| 2 | 0.3 | -4.146 | 0.77 +- 0.03 | 0.74 (Kg 0.5) | 1/16 |
| 3 | 0.2 | -4.831 | 0.43 +- 0.05 | 0.56 (Kg 0.4) | ~1/25 |
| 4 | 0.25 | -5.282 | 0.56 +- 0.04 | 0.39 (Kg 0.15) | ~1/25 |

- **S = 1 and S = 2 are robust:** the two best guides agree within errors.
- **S >= 3 is guide-limited:** energies spread by up to 0.8 per plaquette across reasonable guides, so g^2 is uncertain by about +-0.1.
- **Scaling.** The data fit g^2 ~ 1.4/S (S = 2: 0.70 predicted, 0.76 measured; S = 3-4: 0.47-0.35, 0.4-0.56 measured), not the 1/S^2 conjectured in Pass 12791 (which predicts 0.35 at S = 2: rejected).
  - The trend must level off at the renormalised large-S (rotor) value of order the bare sqrt(U/2J) = 0.25.
  - Rough scaling, not a result: alpha = 1/137 (g^2 = 0.092) needs both S >~ 15 and a weak bare coupling, U/J ~ 0.02.
  - The minimal ternary links (S = 1) give alpha ~ 1/9 to 1/14, as in quantum spin ice.
- **The linear-photon shape is guide-robust for S = 1** (Kg = 0.15, 0.3, 0.5, 0.8: 0.65-0.67 at pi/3). The S = 1 couplings of Passes 12790-12791 used the energy-optimal guide (Kg = U = 0.5), and their shapes stand.
- **Next:** a long-range photon Jastrow guide, exp(-(1/2) sum_k K(k)|E_k|^2) with K ~ 1/|k| (the exact weak-coupling ground state). It costs O(N) per move by keeping the field K*e, and should remove the large-S bias.

## 5. Colour holonomies: an exact closed form and near-complete colour caging (`explore_pass12792_torus.py`)
On the maximal torus the balanced code's class sum is exactly

**C_J(U) = | 247/240 + (245/240) tr(U^2) |**

(verified to 9e-16 on 500 random torus points). The neutral core (247/240) is one orbit; the coloured representatives form a single orbit of doubled fundamental weights, each with amplitude 245/240.

- **Filtering means tr(U^2) = 0, not tr U = 0.** For an SU(3) torus element, tr(U^2) = 0 holds iff U^2 is a centre multiple of Z^{+-1}. This includes non-centre-symmetric holonomies such as diag(1, -omega, -omega^2) (tr U = 2) and diag(-1, -omega, omega^2), which filter exactly like Z. Centre symmetry is sufficient, not necessary; the controlling quantity is the N-ality-2 (double-winding) loop.
- **Near-complete colour caging.** tr(U^2) is real and minimal at -1 (for example diag(1, i, -i)), giving C_J = 1/120. That is 490x below the unphased 4.0917, 123x below the neutral core, and 69x below the best Z3 site-phase pattern of Pass 12779 (0.575).
  - Exact caging is blocked by one unit of the code's arithmetic: the core exceeds the coloured orbit by exactly 2/240.
  - It needs an order-4 (non-Z3) colour background, so it is unavailable to the code's own Z3 links but available to an SU(3) or U(1) colour field.
- **Fluctuations:**
  - small static Gaussian noise of width sigma around Z raises C_J quadratically (sigma = 0.1: 1.11 static, 1.06 fast);
  - a fully disordered torus averaged over fast fluctuations returns the neutral core (0.999 against 1.029), since <tr P^2> = 0 by centre symmetry. This is the confinement-filters statement in averaged form;
  - static disorder does not filter (1.85).

**Corrections:**
- Pass 12783/12788 "centre-symmetric holonomy = filtering holonomy": centre symmetry is sufficient. The exact condition is tr(U^2) = 0.
- The Pass 12791 Delta(27) statement stands; its clock elements all have tr(U^2) = 0.

> **Corrected in Pass 12793 (photon-Jastrow guide, lower energies at every S).**
> - **Withdrawn:** "floor overstated", since its U = 0 point was guide-biased (E0 -2.811 against -3.018).
> - **Withdrawn:** "g^2 weakens toward small q", also a guide artefact; g^2 is flat in q.
> - **Revised values:** S = 1: g^2 = 1.78 (not 1.41); S = 2: 1.02 (not 0.77); the scaling is g^2(S) = 0.16 + 1.67/S.

> **Corrected in Pass 12796 (gauge-invariant SU(3) loop rule).** For closed loops in a general colour holonomy the amplitude is |sum_v amp_v prod U_kk| (diagonal product in the code frame).
> - Delta(27) shift elements give exactly 0.25.
> - Annealed full-SU(3) confinement gives 0.51, not the neutral core.
> - The thermometer dip and the disclination degree rules hold only for holonomies diagonal in the colour frame (Polyakov-locked frame, defect lines along the quantisation axis).
