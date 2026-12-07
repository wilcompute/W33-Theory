# Pass 12797-12798 round (Claude track): the fine-structure constant of a finite-link photon is fixed by the link dimension

Baseline 3e08611b1 (Pass 12796). Parallel work read:
- 86 commits to 2026-12-06 and 12 on 2026-12-07, in particular the sharp-band test of Pass 12795, Singer Maxwell in physical units, coupling identifiability, the full-cubic clock bound, and gauge_history_response_20261207 (finite carrier obstruction, magnetic ground-state Hessian).

Literature:
- Chandrasekharan (hep-lat/9809084): Coulomb phase at large finite j.
- Banerjee-Huffman-Rammelmüller (arXiv:2201.07171): spin-1/2 3+1D QLM tubes.
- Zache et al. (arXiv:2104.00025): Wilson limit at S ∝ 1/g.
- Petreczky-Schadler (arXiv:1509.07874): Casimir scaling of renormalised Polyakov loops.

## 1. The truncation law (`explore_pass12797_truncation.py`, `explore_pass12798_linkdim.py`)
For spin-S links U_l = S^+/sqrt(S(S+1)), the link amplitude is f = sqrt(1 - delta), with delta = 1 - U_l U_l^dag ~ e^2/S^2. Hence -2J prod f ~ -2J + J sum_{l in p} delta_l: the plaquette term contains an electric energy. Each link lies in 4 plaquettes, so U_ind = 8J/S^2 and

**(g^2)^2 = (g^2_bare)^2 + 4/S^2,  and at U = 0:  g^2 = 2/S,  alpha = 1/(2 pi S) = 1/(pi (d - 1)).**

- **Why the electric term must exist.** It is the unitarity defect of the finite link times the magnetic coupling. A finite link cannot be unitary and satisfy [E,U] = U: the trace obstruction in gauge_history_response_20261207 Sec. 5.
- **Why the ratio is clean (Debye-Waller cancellation).** The induced electric term and the magnetic stiffness come from the same plaquette operator, so both carry eta = <cos B prod f> = -E0/(2J). That is the ground-state hopping weight in the parallel magnetic-Hessian theorem. So U_eff = 8J eta/S^2 and K_eff = 2J eta. Then g^2 = sqrt(U_eff/K_eff) = 2/S is eta-free, while the photon speed c = 4J eta/S is not.

**Pure ring exchange (U = 0), L = 6:**

| S | d | g^2 (S_T) | g^2 (<e^2>) | 2/S | ratio | shape |
|---|---|---|---|---|---|---|
| 1/2 | 2 | 3.61 +- 0.08 | 3.18 | 4 | 0.90 | 0.47, 0.81, 1 |
| 1 | 3 | 1.81-1.95 | 1.74-1.84 | 2 | 0.91-0.98 | linear |
| 3/2 | 4 | 1.32 +- 0.05 | 1.25 | 1.333 | 0.99 | 0.48, 0.93, 1 |
| 2 | 5 | 1.015 +- 0.019 | 0.947 | 1 | 1.015 | 0.49, 0.87, 1 |
| 3 | 7 | 0.646 +- 0.009 | 0.638 | 0.667 | 0.97 | 0.51, 0.87, 1 |
| 4 | 9 | 0.487 +- 0.009 | 0.485 | 0.5 | 0.97 | 0.47, 0.83, 1 |
| 8 | 17 | 0.248 +- 0.003 | 0.247 | 0.25 | 0.99 | 0.50, 0.85, 1 |

**Photon speed (direct correlator measurement, U = 0):**

| S | eta | c predicted (4J eta/S) | c (naive 16/S) | c measured (fit; f-sum) |
|---|---|---|---|---|
| 4 | 0.709 | 2.84 | 4 | 2.59, 2.87; 2.69, 2.82 |
| 8 | 0.832 | 1.66 | 2 | 1.57, 1.60; 1.61, 1.68 |

- **With a bare coupling:** every energy-optimal-guide point from S = 2 to 40 and bare 0.07-0.41 matches the law to 2-7%. The outliers are runs with far-off guides.
- **Parallel check:** the parallel track's own spin-2 model (U/J = 1/3) is predicted at 1.080, against the measured 1.088 +- 0.011.
- **Harmonic identity:** <e^2> g^2 = (1/3N) sum_k |k_hat| = 0.7954 at L = 6. This gives a local estimator that agrees with S_T to 1-3% in all good runs.
- **1/137:** that needs 2S + 1 = 44.6 states at U = 0 at leading order (S = 21.8). The S = 22 run is in progress.
- **Novelty (searched):** the S ∝ 1/g scaling is known (Zache et al.), but the closed form, the induced electric term and alpha = 1/(2 pi S) for plaquette-only 3+1D links were not found stated.

## 2. Spin 32 resolved, and the record corrected twice
At bare 0.07, the <e^2> estimator gives 0.0907, 0.0947 and 0.0954 across three guides (b = 0.07, 0.09, 0.11) and both walk lengths (TF = 20, 200). That is g^2 = 0.0936 +- 0.002 and 1/alpha = 134 +- 4, against the law's 0.0938.
- **Not right:** the interim "1/120" (long-walk S_T at the smallest q) was noise.
- **Not exact either:** the Pass 12796 "136.9 +- 2.4" was close but was not 1/137.

## 3. Spin-1/2 3+1D quantum link model (`explore_pass12798_halfspin.py`)
Half-integer links are stored as 2e, starting from a staggered zero-winding state.
- **V = 0, L = 6:** a linear transverse structure factor. Two guides give g^2 = 3.45 and 3.61 (the lower-energy guide is b = 4), so alpha ~ 0.29.
  - This is above the usual alpha_c ~ 0.2, yet no confinement signature appears at this size.
  - It is consistent with the Coulomb-phase proposal of Banerjee et al. at lambda ~ 0, and it quantifies Chandrasekharan's "Coulomb at large finite j" (the law gives alpha(j) = 1/(2 pi j)).
- **V = V_RK/2:** g^2 ~ 3.0. The coupling falls toward the RK point.
- **L = 8:** in progress.

## 4. Dynamical charges: screening not established (`explore_pass12797_vacpol.py`)
A contact-dipole offset S_T = |k|/(2g^2) + s0 fits the kappa = 2 data with chi^2 1.4/1, g^2 = 2.25 +- 0.26 and s0 = 0.10 +- 0.03. A uniform rescaling gives chi^2 9.8/2.
- **Supporting evidence:** the parallel one-loop RPA in a free Wilson comparator gives a screening factor of 0.9993.
- **Lost runs:** the L = 8 runs were lost to a session restart. The kappa = 0 control at L = 8 is flat (1.89-2.11).
- **Spin 32 with charges:** g^2 is unchanged within errors.

## 5. RK approach at L = 10
| V/J | g^2 at q = 0.63 | c measured | 5.5 sqrt(1 - V/J) |
|---|---|---|---|
| 0.9 | 0.59 | 1.47-1.70 | 1.74 |
| 0.95 | 0.48 | 1.25-1.33 | 1.23 |

The sqrt(1 - V/J) law for c holds to V/J = 0.95, and the dispersion turns quadratic above k* ~ 1.

## 6. Colour thermometer, renormalised (`explore_pass12797_renorm.py`) and frame locking (`explore_pass12797_locking.py`)
- **Casimir bound.** Under Casimir scaling (P_6 = P_3^{5/2}), the locked-frame amplitude is bounded below by **0.4008** at P_3 = 0.342, whatever the scheme. Exact caging is impossible.
- **Casimir check on the bare WHOT loops:** they obey Casimir scaling at 697 MeV (delta_6 = -0.01, delta_8 = -0.01).
- **Renormalised dip.** With a physical renormalisation (P_3^ren(697 MeV) ~ 1, ln Z ~ 0.30), the deepest filtering (C ~ 0.41) lies at 279-348 MeV. That is inside the partial-deconfinement window, for every plausible scheme (ln Z 0.25-0.35 gives 232-348 MeV).
- **Frame locking.** With frame fluctuations g = exp(i sigma H), the crossover from locked to generic is at sigma ~ 0.3-0.5 rad.
  - In the confined phase the amplitude measures the locking stiffness (1.03 -> 0.51).
  - At <P_3> ~ 0.2 all frames give the same amplitude (0.60-0.63), an isosbestic point.

## 7. Withdrawn or qualified claims
- **Pass 12795:** "one sharp photon saturates the f-sum" is withdrawn as a data claim (sharp-band test).
- **Pass 12796:** the "QED-sign screening" is withdrawn.
- **Pass 12796:** "1/137 measured" is replaced by 1/134 +- 4 plus the law.
