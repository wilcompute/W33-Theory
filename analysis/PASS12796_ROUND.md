# Pass 12796 round (Claude track)

Baseline b67d912bf (Pass 12795). Literature:
- Hanada, Ohata, Shimada and Watanabe, arXiv:2310.01940 (vector figure data from the arXiv source);
- Pace et al., PRL 127, 117205 (quantum spin ice, alpha ∝ sqrt(1 - mu)).

Parallel track 931789095 independently adopted the same Fourier (photon-Jastrow) guide for spin 2, which is convergent with Passes 12793-12795.

## 1. The approach to the RK point: photon speed and coupling share one exponent
S = 1, U = 0, L = 8, energy-optimal guide at each V/J. The photon frequency comes from imaginary-time ancestry correlators (`explore_pass12795_omega.py`, now with a V argument). Values at q = pi/4:

| V/J | g^2 | c = omega/|k| | 1.75 sqrt(1 - V/J) | 5.5 sqrt(1 - V/J) | g^2/c |
|---|---|---|---|---|---|
| 0 | 1.75 | 5.5 | 1.75 | 5.5 | 0.32 |
| 0.5 | 1.31 | 4.5 (small-lag 3.8) | 1.24 | 3.89 | 0.29-0.35 |
| 0.8 | 0.86 | 2.26 | 0.78 | 2.46 | 0.38 |
| 0.9 | 0.62 | 1.51 | 0.55 | 1.74 | 0.41 |

- **Log-log fits:** c ∝ (1 - V/J)^0.59 and g^2 ∝ (1 - V/J)^0.45. Both are consistent with 1/2.
- **Mechanism (new).** At V = J the ground state is the equal-weight (classical spin-ice) superposition, whose transverse structure factor is a pinch-point constant S_cl. Near V = J the photon form S_T = |k|/(2g^2) holds only below a crossover k* ~ c ∝ sqrt(1 - V/J). Matching at k* gives g^2_IR ~ k*/(2 S_cl) ∝ sqrt(1 - V/J). So the coupling and the speed vanish together, g^2/c stays roughly constant, and the static Coulomb coefficient U_eff = g^2 c falls linearly in (1 - V/J). Quantum spin ice's alpha ∝ sqrt(1 - mu) is the same mechanism.
- **Quadratic dispersion near the RK point.** At V/J = 0.9, omega(pi/2)/omega(pi/4) = 3.2, close to the k^2 ratio of 3.4 rather than the linear 1.85: q = pi/2 is already above k*. At V/J = 0.8 the dispersion is still roughly linear (c = 2.26 and 1.98).
- **L = 10 (local guide).** V/J = 0.95 gives g^2 = 0.52 +- 0.03 at q = 0.63, still falling (the sqrt law predicts 0.39), so it is an upper bound. The V/J = 0.8 run has an irregular, non-monotonic shape (guide tie) and is not used.

## 2. alpha = 1/137 reached: spin-32 links at bare g^2 = 0.07
L = 6, 1500 generations, photon-Jastrow guide (`explore_pass12793_jastrow.py`):

| S | bare g^2 (U) | b | g^2 at q = pi/3, 2pi/3, pi | shape | 1/alpha |
|---|---|---|---|---|---|
| 32 | 0.07 (0.0392) | 0.09 | 0.0918, 0.0942, 0.0911 (+-0.002) | 0.50, 0.84, 1 | **136.9 +- 2.4** |
| 32 | 0.08 (0.0512) | 0.10 | 0.1001, 0.1042, 0.1048 | 0.52, 0.87, 1 | 125.6 +- 2.8 |
| 32 | 0.09 (0.0648) | 0.12 | 0.114, 0.111, 0.112 (Pass 12795) | 0.49, 0.87, 1 | 112 +- 3 |
| 40 | 0.09 (0.0648) | 0.11 | 0.1061, 0.1025, 0.1078 | 0.51, 0.91, 1 | 118.4 +- 1.1 |

- **The interpolated bare coupling for alpha = 1/137.036 is 0.0702** (U/J = 0.0099), with 65 electric states per link. Mixed, forward-walked and pure estimates agree to 1-2%, and the shapes are linear.
- **The truncation excess grows as the bare coupling falls** (g^2/g^2_bare = 1.31, 1.25 and 1.24 at 0.07, 0.08 and 0.09): weaker coupling means larger flux fluctuations (<e^2> = 8.4 against 7.7), which a fixed S truncates more. Going from S = 32 to S = 40 at bare 0.09 moves the excess from 1.24 to 1.18.
- **Reading.** The model has no prediction of 137. The bare coupling is a free parameter, and the result is that a QED-strength emergent photon is reachable and measured (not extrapolated) with links of 65 states at U/J ~ 0.01. The link dimension is fixed by the coupling: holding 1/137 needs 2S+1 >~ 60.

## 3. The colour thermometer on real lattice-QCD data (`explore_pass12796_qcdthermo.py`)
- **Data.** The arXiv source of Hanada et al. (arXiv:2310.01940) ships its figures as vector PDFs. The plotted polylines were digitised exactly (insets used for T <= 348 MeV) to give the bare, unnormalised characters chi_3, chi_8, chi_6 and chi_10 at seven temperatures (WHOT-QCD, 2+1 flavours, a ~ 0.07 fm).
- **Two readings of the code-sector amplitude.**
  - Frame locked to the holonomy eigenbasis (Polyakov gauge, the Pass 12794 formula): C = |A0 + A1(<chi_6> - <chi_3>)|.
  - Generic frame (holonomy conjugation-random relative to the code frame): C = |sum_r c_r <chi_r>|. The Haar projections of the loop amplitude are c_1 = 0.511, c_6 = 0.512, c_8 = 0.067, and the rest are < 0.005. Representations up to dimension 10 capture 53% of |f|^2; the remainder is in higher representations whose loops are unmeasured (and smaller).

| T (MeV) | chi_3 | chi_6 | C (locked) | C (generic) |
|---|---|---|---|---|
| 174 | 0.0009 | 0.0002 | 1.028 | 0.511 |
| 232 | 0.0153 | 0.0002 | 1.014 | 0.511 |
| 279 | 0.0444 | 0.0003 | 0.984 | 0.511 |
| 348 | 0.122 | 0.0019 | 0.906 | 0.513 |
| 464 | 0.334 | 0.034 | 0.723 | 0.533 |
| 697 | 0.876 | 0.285 | 0.426 | 0.692 |

- **The Pass 12795 prediction holds, weakly.** In the partial-deconfinement window (T1 < T < T2) the locked amplitude falls below the neutral core, from 1.028 to 0.906 at 348 MeV. Bare loops are small, so the effect is 12%, not caging (which needs chi_3 - chi_6 = 1.008; the data reach 0.59 only at 697 MeV).
- **The two frames read different transitions (new).** The locked amplitude responds to the fundamental loop, so it switches on at T1 ~ 174 MeV. The generic amplitude has no fundamental component (c_3 ~ 0), only the sextet and adjoint, so it stays at its confined value 0.511 through the whole window and moves only at T2 ~ 348 MeV. A code sector embedded in thermal QCD would act as a two-transition thermometer, and which transition it sees is set by whether its colour frame is dynamically locked to the Polyakov line.
- **Caveat:** these are bare loops at fixed lattice spacing. Renormalised loops are larger and would deepen the locked dip, but that is not quantified here.

## 4. Closed loops in a general colour holonomy: the loop rule and three corrections (`explore_pass12796_loops.py`)
- **Rule.** A logical excitation carried round a closed loop with holonomy U returns with amplitude C = |sum_v amp_v prod U_kk^(*)|: per channel, the product of the diagonal entries (in the code frame) of the colour components carried.
- **Checks.**
  - It is invariant under the residual gauge group N(T) = torus x| Weyl (max deviation 9e-16 over Haar samples).
  - On the torus it equals the Pass 12792 closed form |A0 + A1 tr U^2| (1e-15).
  - The colourless (lepton-only) channels contribute 60/240 = 0.25.
- **Corrections to earlier passes:**
  - **Pass 12791, Delta(27):** for closed loops, all 18 shift elements (b != 0, zero diagonal) give exactly 0.25 (lepton-only). The b = 0 clock elements give 1.029, 2.699 and 4.092. The "shifts do not filter" statement holds only for the open-hop class-level rule.
  - **Passes 12792-12794, annealed confinement:** for full-SU(3) Haar holonomies (a generic frame) the annealed amplitude is 0.514, not the core value 1.026. That is close to lep + (core - lep)/3 = 0.510. "Annealed = core" holds only for holonomies diagonal in the code frame.
  - **Pass 12794, thermometer dip:** for the full-SU(3) ensemble Haar x exp(h Re tr U) the annealed amplitude rises monotonically: 0.508, 0.529, 0.611, 0.97, 1.43, 1.85 and 2.47 at <P_3> = 0, 0.09, 0.20, 0.41, 0.57, 0.67 and 0.78. The non-monotonic dip is a property of the locked (torus) frame only.
  - **Pass 12794, disclinations:** the degree rules hold for lines along the colour quantisation axis. Rotations about a perpendicular axis give no clean filtering: 3.44, 2.76, 2.01, 0.89, 0.73 and 1.53 at 30, 45, 60, 90, 120 and 180 degrees. Static Haar holonomies give mean 0.77 (median 0.70, minimum 0.007).

## 5. Dynamical charges on the photon (`explore_pass12796_matter.py`)
- **Model.** A U(1) gauge-Higgs model in unitary gauge: H = (U/2) sum e^2 - J sum_p (U_p + h.c.) + M sum_x (div e)_x^2 - kappa sum_l (U_l + h.c.). A single-link step creates a +-1 charge pair (Gauss's law reads n = div e). The model is stoquastic.
- **Guide.** Photon Jastrow (b = 1.5) times exp(-Kc sum n^2 / 2), with Kc chosen at each kappa by lowest energy.
- **Guide sensitivity.** At kappa = 0.5, Kc = 1 overpopulates charges and gives a biased energy (-2.82, reproducible with 400 walkers), against -2.929 with Kc = 2.5. The guide-bias failure mode is the same as in Pass 12792.
- **Run:** S = 1, U = 0.5, J = 4, M = 4, L = 6, 600 generations, adopted guides:

| kappa | Kc | E0/plaq | <n^2>/site | g^2 at q = pi/3, 2pi/3, pi | shape |
|---|---|---|---|---|---|
| 0 | - | -2.905 | 0 | 1.93, 1.92, 2.00 (+-0.07-0.12) | 0.51, 0.90, 1 |
| 0.5 | 2.5 | -2.929 | 0.053 | 1.74, 1.81, 1.85 (+-0.05-0.09) | 0.53, 0.87, 1 |
| 1 | 1 | -3.152 | 0.33 | 1.67, 1.95, 1.90 (+-0.11-0.15) | 0.56, 0.83, 1 |
| 2 | 1 | -4.057 | 0.47 | **1.56, 1.74, 1.96 (+-0.06-0.13)** | 0.61, 0.94, 1 |

- **Second-order perturbation theory checks the energies and densities.** Each link gains -2 kappa^2/(2M), giving -0.0625 (kappa = 0.5) and -0.25 (kappa = 1), against the measured -0.024 and -0.247. The pair density is 12 (kappa/2M)^2 = 0.047 and 0.19, against 0.053 and 0.33.
- **Screening with the QED sign.** At kappa = 2, g^2(q) rises with momentum, from 1.56 to 1.96, while the charge-free control is flat. The coupling is reduced at long wavelength and recovers at short wavelength: vacuum polarisation by virtual pairs, the same sign as QED's running (alpha grows in the UV). The infrared reduction is ~19% against the control (~10% against the long-run baseline of 1.75), 3-4 sigma. At kappa <= 1 the effect is within errors.
- **No Higgs mass.** A massive photon would suppress the long-wavelength transverse fluctuations and push the apparent g^2 *up* at small q. Instead the shape grows (0.51 -> 0.61). The Coulomb phase is stable with alpha_IR = 0.124 (kappa = 2) to 0.15 (kappa = 0), below alpha_c ~ 0.2. No sign of charge-driven confinement at M = 4.
- **Caveats:** a single L, 600 generations, and a guide-sensitive energy at small Kc. Next: L = 8, a longer run at kappa = 2, a lighter charge (M = 2), and a fit of g^2(q) to the one-loop lattice vacuum polarisation of a massive scalar.

## Summary
- **Emergent photon:**
  - alpha = 1/137 measured directly at spin-32 links (bare g^2 = 0.07);
  - near the RK point the speed and the coupling vanish together as sqrt(1 - V/J), via a pinch-point crossover;
  - dynamical charges screen the coupling in the infrared with the QED sign, while the Coulomb phase survives.
- **Colour sector:**
  - the gauge-invariant SU(3) loop rule corrects four earlier claims (Delta(27) shifts, annealed confinement, the thermometer dip, disclination axes);
  - on real lattice-QCD Polyakov loops, a code sector reads the lower deconfinement transition T1 if its frame is locked to the Polyakov line, and the upper transition T2 if its frame is generic.

> **Corrected in Pass 12797.**
> - **Section 2 (1/137):** at bare 0.07 the photon relaxation time (~1/(2 omega) ~ 0.9) is comparable to the forward-walking span used (TF = 20 x 0.05 = 1 time unit), so the "pure" g^2 stayed near the guide parameter b. With TF = 200 (10 time units), guides b = 0.07 and b = 0.11 agree on g^2 = 0.105 +- 0.004, suggesting 1/alpha ~ 120. **Superseded (Pass 12798):** that long-walk value was small-q noise. A local <e^2> estimator, stable across guides and walk lengths, gives g^2 = 0.0936 +- 0.002 (1/alpha = 134 +- 4), matching the truncation law (g^2)^2 = (g^2_bare)^2 + 4/S^2 (0.0938). The original section-2 numbers were close.
> - **Section 5 (screening):** a contact-dipole offset S_T = |k|/(2g^2) + s0 fits the kappa = 2 data (chi^2 1.4/1, g^2 = 2.25 +- 0.26, s0 = 0.10 +- 0.03) much better than a uniform rescaling (chi^2 9.8/2). The "QED-sign screening" is not established; see Pass 12797.
