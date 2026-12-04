# Pass 12794 round (Claude track)

Baseline eab9bb8a5 (Pass 12793). Literature:
- arXiv:2310.01940 (higher-representation Polyakov loops in 2+1-flavour QCD condense at different temperatures);
- Myers and Ogilvie, arXiv:0707.1869 and 0810.2266 (the skewed phase {0, pi, pi});
- Cossu et al., PRD 89, 094509 (2014).

## 1. The RK approach is real (settles Pass 12793 section 4)
S = 1, U = 0, V/J = 0.9, L = 8:

| guide | E0/plaq | g^2 at q = pi/4, pi/2, 3pi/4, pi |
|---|---|---|
| **local, Kg = 0 (exact at the RK point)** | **-0.2550** | **0.74, 0.91, 1.13, 1.19 (+-0.03-0.06)** |
| Jastrow b = 0.5 | -0.2503 | 0.89, 1.00, 1.13, 1.58 (+-0.06-0.17) |
| Jastrow b = 0.9 | -0.1842 | 1.24, 1.14, 1.39, 1.44 |

- **Here the local guide is energy-optimal.** Near the RK point the uniform guide is close to exact, which is the opposite of the V = 0 case. Its small-q drop agrees with L = 10 (0.60 at q = 0.63, 0.75 at q = 1.26) and, within ~1 sigma, with the next-best guide.
- **So the coupling falls in the infrared as V -> J:** g^2 <~ 0.6 at the smallest momenta, alpha <~ 1/21, against 1/7 at V = 0.
- **Comparison with quantum spin ice:** scaling the V = 0 value by sqrt(1 - V/J) (spin ice's alpha ~ sqrt(1 - mu) law) predicts g^2 = 0.56 at V/J = 0.9. That agreement is suggestive, not a fit.
- **The price is a slow photon.** The free-photon window shrinks as k* ~ c, which is why L >= 8 is needed.

## 2. Large spin and weaker bare coupling (`explore_pass12793_jastrow.py`)

| bare g^2 = sqrt(U/2J) | S = 1 | 2 | 3 | 4 | 8 | 12 | 16 |
|---|---|---|---|---|---|---|---|
| 0.25 | 1.78 | 1.02 | 0.736 | 0.565 | 0.373 | 0.318 | 0.299 |
| 0.125 | | | | 0.506 | 0.285 | | 0.176 |

- **The coupling converges onto the bare value** (0.25: 0.299 at S = 16, still falling).
- **The truncation excess is ~1/S at small S and falls faster once 2S+1 well exceeds the typical flux.** At bare 0.125 the excess is 0.38, 0.16 and 0.05 for S = 4, 8 and 16.
- **The S = 16, bare-0.125 point is the least converged:** mixed and pure estimates differ by ~10%, and its shape is not cleanly linear.
- **Rough extrapolation, not a result:** alpha = 1/137 (g^2 = 0.092) needs a bare coupling of about 0.09 (U/J ~ 0.016) and links with S >~ 30, i.e. about 60 electric states.
- **The minimal ternary link (3 states) gives alpha ~ 1/7.** Small-spin emergent photons are strongly coupled: QED-weak light needs either many link states or fine-tuning near the RK point.

## 3. Disclinations: vertex-degree rules (`explore_pass12794_disclination.py`)
Under colour-spin locking (colours = helicity states of a colour spin-1), a vertex of degree d in a lattice of ideal degree d0 is a wedge disclination with Frank angle (d0 - d) 360/d0. Its colour holonomy diag(e^{i theta}, 1, e^{-i theta}) gives C_J = |A0 + A1 (1 + 2 cos 2theta)|. The frame holonomy is checked by composing the sector rotations explicitly.

| lattice | degree d | effect on the code sector |
|---|---|---|
| triangular / honeycomb rings (d0 = 6) | d = 0 mod 3 (3, 6, 9) | none (tr U^2 = 3) |
| | d != 0 mod 3 (4, 5, 7, 8) | **exact filtering** (tr U^2 = 0) |
| square / cubic (d0 = 4) | even | none |
| | odd (3, 5, 7) | **near-complete caging** (C_J = 1/120) |

- **Mirror of the gravity track's rule.** There, odd-degree vertices obstruct static caging (minimum uncaged links >= ceil(n_odd/4)). Here, under colour-spin locking, odd-degree defects of a square lattice produce colour caging. The same parity, opposite roles.

## 4. A colour thermometer from two Polyakov loops (`explore_pass12794_thermometer.py`)
tr(P^2) = chi_6 - chi_3bar, so the annealed class sum over any holonomy ensemble is

**C_J^ann = |247/240 + (245/240)(6 <P_6> - 3 <P_3bar>)|**

This checks exactly against direct Monte Carlo on a Haar ensemble deformed by exp(h Re tr U).

| h | <P_3> | <P_6> | C_J^ann |
|---|---|---|---|
| 0 (confined) | 0.00 | 0.00 | 1.026 (= core) |
| 1 | 0.20 | 0.03 | 0.593 |
| 2 | 0.42 | 0.14 | 0.567 |
| 4 | 0.68 | 0.38 | 1.309 |

- **Non-monotonic.** Filtering improves below the neutral core at the onset of deconfinement, while the fundamental loop leads the sextet, before it is lost (4.09 at P -> 1). Under Casimir scaling (P_6 = P_3^2.5) the minimum is 0.40 at <P_3> = 0.34.
- **No exact caging:** that needs 3P_3 - 6P_6 = 1.008, and the maximum is 0.62.
- **Testable on the lattice.** The formula is evaluable from lattice data on higher-representation Polyakov loops (arXiv:2310.01940 measures them in 2+1-flavour QCD).
- **Consistency check with Myers-Ogilvie:** their skewed phase {0, pi, pi} has tr P = -1 but tr P^2 = 3, so it does not filter.

## 5. Static charges: an independent coupling measurement (`explore_pass12794_coulomb.py`)
- **Setup:** S = 1, U/J = 0.125, L = 6, photon-Jastrow guide (b = 1.5). Walkers start from a +1 flux string of length r, and Gauss's law makes the charges static. The prediction for a free photon is E(r) - E(0) = U_eff [G(0) - G(r)], with G the periodic lattice Green's function.

| r | E(r) - E(0) (total) | 2[G(0) - G(r)] | replicas |
|---|---|---|---|
| 1 | 1.65 +- 0.29 | 0.332 | 1 |
| 2 | 2.54 +- 0.20 | 0.412 | 3 (r = 0 also 3) |
| 3 | 2.85 +- 0.24 | 0.430 | 1 |

- **The lattice Coulomb form fits** (chi^2 = 2.6 for 2 degrees of freedom), with **U_eff^static = 12.3 +- 0.7**.
- **Cross-check against the dynamic measurement.** The f-sum, rederived by hand, gives M1(q) = (J/2)(2 - 2 cos q) K_p with K_p = 0.754 per plaquette. With S_T = |k|/(2 g^2) and g^2 = 1.78, that gives c <= c_SMA = 5.37, so U_eff = g^2 c <= 9.6 +- 0.3.
- **Open discrepancy.** The static coefficient exceeds that bound by ~28% (3-4 sigma). The likely source is short-distance structure: S = 1 charges force unit flux through truncated links at r <= 3 on L = 6, so a point-charge Coulomb fit is not yet asymptotic. Equivalently, alpha_static = U_eff/(4 pi c) >= 0.18 against alpha_dyn = 0.142. Both are below alpha_c ~ 0.2.
- **Next:** L = 8-10 with r up to 5 and several replicas, and a fit with a short-distance (contact) term.

## Summary
- **Emergent photon:**
  - free, linear, two polarisations;
  - alpha ~ 1/7 for qutrit links, converging onto the bare coupling as S grows (1/42 at S = 16, bare 0.25);
  - alpha falls toward the RK point (alpha <~ 1/21 at V/J = 0.9);
  - static charges obey a Coulomb law, with a ~28% coefficient tension still open.
- **Colour sector:**
  - the class sum is a function of tr U^2 alone;
  - disclinations filter (triangular, degree != 0 mod 3) or cage (square, odd degree) under colour-spin locking;
  - the annealed class sum is a two-loop thermometer, |A0 + A1(6P_6 - 3P_3bar)|, which dips below the neutral core at the onset of deconfinement.

> **Resolved in Pass 12795.**
> - **Coulomb tension:** at L = 8 (two seeds, r = 2 and 4) the static coefficient is U_eff = 8.0 +- 1.7, consistent with the dynamic g^2 c = 9.6. The photon speed c = 5.5 is now measured directly from imaginary-time correlators, and it saturates the f-sum rule. The L = 6 excess was finite size.
> - **RK map:** at V/J = 0.5 the local guide is not energy-optimal, and the Jastrow guide gives a flat g^2 ~ 1.45. The decrease toward the RK point is roughly sqrt(1 - V/J).

> **Corrected in Pass 12796 (gauge-invariant SU(3) loop rule).** For closed loops in a general colour holonomy the amplitude is |sum_v amp_v prod U_kk| (diagonal product in the code frame).
> - Delta(27) shift elements give exactly 0.25.
> - Annealed full-SU(3) confinement gives 0.51, not the neutral core.
> - The thermometer dip and the disclination degree rules hold only for holonomies diagonal in the colour frame (Polyakov-locked frame, defect lines along the quantisation axis).
