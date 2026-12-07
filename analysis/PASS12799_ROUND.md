# Pass 12799 round (Claude track): the coupling is the curvature of the link phase space

Baseline b5c3c750b (Pass 12797-12798). Literature:
- Pace et al. (arXiv:2009.04499; alpha = e^2/hbar c, Gaussian, ~0.078 at pure ring exchange);
- Banerjee-Huffman-Rammelmüller (arXiv:2201.07171);
- Chandrasekharan (hep-lat/9809084);
- Baer-Brower-Schlittgen-Wiese (hep-lat/0110148, many rishon flavours);
- Cardy-Rabinovici theta phase diagram;
- LQG Immirzi state counting (gr-qc/0407051, gr-qc/0407052).

## 1. The d -> infinity tail and the 45-state link (`explore_pass12798_linkdim.py`, `explore_pass12799_curvature.py`)
Pure ring exchange (U = 0), L = 6, lowest-energy guide per S:

| S | 3/2 | 2 | 3 | 4 | 6 | 8 | 12 | 16 | 22 |
|---|---|---|---|---|---|---|---|---|---|
| g^2 S/2 | 0.987 | 1.015 | 0.969 | 0.974 | 0.986 | 0.991 | 0.984 | 1.000 | 1.024 |

- **Fit:** for S = 3/2-16, g^2 S/2 = 0.987 +- 0.009, with a 1/S term of -0.002 +- 0.036. The law alpha = 1/(2 pi S) holds to about 1% from spin 3/2 up.
- **d = 45 (S = 22), the first time a QED-strength coupling has been reached with no electric term at all:**
  - S_T estimator: g^2 = 0.0931 +- 0.0013, so 1/alpha = 135.0 +- 1.9;
  - <e^2> estimator: 1/alpha = 138.4;
  - law: 138.2.
  - The two estimators bracket 137.036.
- **Numerology flag.** Nothing selects d = 45. At about 1.5% precision, d = 44 and d = 45 are not distinguished, and a d = 44 run is in progress.

## 2. Refined law: only the induced term carries the Debye-Waller factor
**(g^2)^2 = (g^2_bare)^2 / eta + 4/S^2**, with eta = -(E0 - E_el)/(2J) taken from each run.
- **Agreement:** spin 8, 12 and 16 at U = 0.5 now agree to 1.001, 0.999 and 1.012 (plain law: 1.055, 1.056, 1.069). Spin 3 at U = 0.5 gives 1.000, spin 32 at bare 0.08 and 0.09 give 0.997 and 1.006, and spin 40 gives 1.005.
- **Limits:** at spins 2 and 4 with a bare coupling the refined law reads 2-5% low. Small-S structure takes over there.

## 3. The induced term follows the curvature of the link phase space
Three link types at U = 0.5 and comparable size (`explore_pass12799_clock.py`, `explore_pass12799_hyperbolic.py`):

| link | phase space | unitarity defect | g^2 measured | refined prediction |
|---|---|---|---|---|
| spin 16 (U = S^+/sqrt(S(S+1))) | sphere (curvature > 0) | U U^dag < 1 | 0.299 +- 0.002 | 0.295 |
| integer rotor (unit shift) | flat | 0 | 0.264 +- 0.005 | 0.2636 |
| hyperbolic k = 16 (amplitude sqrt(1 + e^2/k^2)) | curvature < 0 | U U^dag > 1 | 0.231 +- 0.002 | 0.226 |
| hyperbolic k = 12 | curvature < 0 | U U^dag > 1 | 0.203 +- 0.002 | 0.192 |

- **Result:** the sign of the induced electric term is the sign of the phase-space curvature, and its size is the inverse squared radius.
- **1/alpha = 2 pi S** is the circumference of the link's phase-space sphere, i.e. half its symplectic area.
- **Why compactness is needed:** hyperbolic links are only metastable, because the plaquette term grows like (e/k)^4. A stable photon with a microscopically fixed coupling therefore requires a compact, positively curved link phase space. This is the trace obstruction made quantitative.
- **Clock K = 8 and 5: inconclusive.** Flux wraps (<cos(2 pi e/K)> = 0.36 and 0.08), so the covering-space S_T has no meaning there. The measured g^2 ~ 0.25 mainly reproduces the guide. A proper Z_K measurement with wrapped observables is needed.

## 4. Other lattices: alpha = sqrt(z_p)/(4 pi S) (`explore_pass12799_lattices.py`)
Harmonic level:
- **Exact relation:** the Coulomb coefficient over the photon speed satisfies A_G / c_geom = 1/(4 pi) on both the cubic and the diamond lattices (hexagon rings, 12 per atom checked geometrically). So alpha = sqrt(z_p)/(4 pi S), with z_p the number of plaquettes per link.
- **Cubic:** z_p = 4 gives alpha = 1/(2 pi S).
- **Pyrochlore quantum spin ice:** z_p = 6 gives alpha = sqrt(6)/(4 pi S) = 0.195/S.
- **The spin-1/2 gap:** at S = 1/2 this gives 0.39, against Pace et al.'s QMC value 0.078. The large-S law fails for spin-1/2 hexagon rings. The defect is O(1) per link and six links multiply, against four on the cubic lattice, where spin 1/2 was within 10%.
- **Prediction:** alpha -> 0.195/S for spin-S pyrochlore ice.

## 5. Strong coupling: where Coulomb ends (L = 6-8)
A linear S_T (shape S_T(q1)/S_T(pi) = k1/k_pi) means Coulomb. A quadratic one ((k1/k_pi)^2) means gapped and confined.

| spin-1, U | 0.5 | 4 | 8 | 12 | 24 | 40 (L = 6, 8) |
|---|---|---|---|---|---|---|
| alpha(q1) | 0.14 | 0.17 | 0.24 | 0.36 (rising in the IR) | -- | -- |
| shape | 0.50 | 0.48 | 0.48 | 0.40 | 0.30 | 0.27; 0.17 (L = 8, k^2 ratio 0.15) |

- **Spin 1/2** (U = 0) stays linear at L = 6 and L = 8 with alpha ~ 0.28-0.30. Along V/V_RK = 0, 0.25, 0.5, 0.75 it gives alpha = 0.29, 0.27, 0.24, 0.19 (sqrt-law decrease).
- **The confinement threshold is higher than expected.** Integer links confine between alpha ~ 0.24 and 0.36 on L = 6. Half-integer links remain Coulomb at 0.30 on L = 8. The Euclidean lattice-QED alpha_c ~ 0.2 does not carry over directly at these sizes.
- **theta = pi (Witten-effect) hypothesis:** that half-integer links behave as theta = pi and extend the Coulomb phase is open, not supported. A matched comparison and L >= 10 are needed (spin-1/2 L = 10 is in progress).

## 6. Interpretation: the coupling is the size of the link's phase space
- **The geometry.** A spin-S link is a quantised sphere of radius ~S, and its shift operator is non-unitary because the sphere is curved: f = sqrt(1 - e(e+-1)/S(S+1)). The induced electric term U_ind = 8J/S^2 is proportional to that curvature, so g^2 = 2/S and **1/alpha = 2 pi S**: the circumference of the link's classical phase-space sphere, i.e. half its symplectic area 4 pi S.
- **Trichotomy by phase-space curvature:**
  - **Positive (compact sphere):** non-unitary shifts, a positive induced electric energy, alpha fixed by the size of the sphere. This is the trace obstruction made quantitative.
  - **Flat (clock torus, Z_K):** unitary shifts, no induced term. At U = 0 there is no electric energy and alpha = 0. At finite U the electric and magnetic Debye-Waller factors are separate and do not cancel (`explore_pass12799_clock.py`).
  - **Negative (hyperbolic, SU(1,1)-type amplitudes sqrt(1 + e^2/k^2)):** the induced term changes sign, g^4 = g_b^4 - 4/k^2, and the plaquette term grows like (e/k)^4, so H is unbounded below at large flux.
- **Prediction:** a stable emergent photon with a microscopically fixed coupling requires a compact, positively curved link phase space, and its size sets alpha.
- **Duality:** Dirac quantisation gives alpha_m = 1/(4 alpha) = pi S/2 at U = 0, so monopoles stiffen linearly with link size. The usual alpha_c ~ 0.2 corresponds to S_c ~ 0.8, between spin 1/2 and spin 1.
- **Gravity analogue (conjecture):** LQG edges are spin-j spheres, and the Barbero-Immirzi parameter is fixed by counting their states (gamma ~ 0.2375). If the gravitational kinetic term is induced the same way, the lattice-scale gravitational coupling would be fixed by j. Flag: the spin-1/2 alpha ~ 0.28 is numerically near gamma; no mechanism links them.

## 7. Non-abelian and gravity outlook
- **SU(N) rishon links:** quantum links with many rishon flavours recover Yang-Mills (Baer et al.), but no induced-coupling formula was found. The curvature picture predicts g^2_YM ∝ sqrt(curvature of the link coadjoint orbit), i.e. ∝ 1/(rishon number). That is the obvious non-abelian test.
- **Gravity:** LQG fixes its Barbero-Immirzi parameter by counting spin-j edge states, a dimensionless coupling fixed by representation size. The proposal is that the gravitational kinetic term on finite edge-length Hilbert spaces is induced by the same curvature mechanism, so g_G = G hbar/(c^3 a^2) at the lattice scale would be set by j. This is untested.

## Addendum: d = 44 against d = 45 at pure ring exchange (L = 6)

| d (S) | guide b | 1/alpha (S_T) | 1/alpha (<e^2>) |
|---|---|---|---|
| 44 (21.5, half-integer) | 0.093 | 137.2 +- 1.2 | 135.7 |
| 45 (22) | 0.09 | 135.0 +- 1.9 | 138.4 |
| 45 (22) | 0.10 | 134.9 +- 3 | 138.6 |

- **What is established:** links of 44-45 states with no electric term give 1/alpha = 136.5 +- 1.5. The law gives 135.1 and 138.2.
- **What is not:** the two estimators order d = 44 and d = 45 oppositely, so the ~1.5% scatter exceeds the 2% separation the law predicts. The data do not select an integer d, and any such selection remains numerology.
- **Next:** L = 8 runs and a combined estimator are needed before the 0.987 offset and d can be pinned.

## Addendum: spin-1/2 at L = 10 (V = 0)
- **Shape:** 0.28, 0.53, 0.75, 0.92, 1. Linear is 0.31, 0.59, 0.81, 0.95; quadratic (confined) is 0.10, 0.35, 0.66, 0.91. This is photon-like.
- **Coupling:** g^2 = 3.82 at the smallest q (q = 0.63), so alpha = 0.30. It falls to 3.37 at q = pi.
- **Mild infrared rise:** about 13%, as at L = 8. It could be the start of slow infrared growth.
- **Status:** the spin-1/2 3+1D QLM remains Coulomb at alpha ~ 0.30 through L = 10. L >= 12 is needed to exclude a long confinement length.
