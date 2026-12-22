# Pass 13076: the K3 split of Pass 13061 is anomalous (instanton number 26); the (9,0) content is E6 x F4 (SU(3) bundle k = 15 + G2 bundle k = 9), which passes the gravitational anomaly, Green-Schwarz and positivity with T = 1 and carries a Fibonacci F4 sector; perturbative terms never give de Sitter in dilaton plus radius; the K4-crystal walk has one massless mode; Hawking-Moss lifetime of the radion window

Scripts: `analysis/toe_pass13076_content.py`, `analysis/toe_pass13076_dyn.py`; data `data/toe_pass13076_*.json`; test `tests/test_toe_pass13076.py`. The draft UV sentence is updated.

## 1. Audit of Passes 13061-13062 (error found)

A line bundle L in E8 -> E7 x U(1) is the split SU(2) bundle L + L^-1. Its instanton number is -c1^2 = 2m, not m = -c1^2/2. The control checks that the line-bundle route equals the SU(2) route at k = 2m, for m = 2, 3, 5.

- **13061's split (SU(2) k = 22 + line bundle m = 2) has total instanton number 26.** The anomaly gives 333, not 273.
- 13062 assumed T = 1 and **fixed** the neutral count (208) from the anomaly instead of counting bundle moduli. Its exact content (E7 x U(1) with six charged singlets) needs SU(3) k = 15 + the m = 2 line bundle + **five five-branes (T = 6)**, with 62 neutral hypers.
- The draft also still described an E6 bulk with three 27s and three 78s, superseded by (9,0) in 13060.

## 2. The family content and Fibonacci, together

Nine 27s of E6 need an SU(3) bundle with k = 15 (n27 = k - 6). Consistent completions of the second E8 (all close H - V + 29T = 273):

| second E8 | k2 | five-branes | T | charged | neutral |
|---|---|---|---|---|---|
| SU(2) -> E7 | 9 | 0 | 1 | 2.5 x 56 | 72 |
| line bundle -> E7 x U(1) | 4 | 5 | 6 | 6 singlets | 62 |
| **G2 -> F4** | **9** | **0** | **1** | **2 x 26** | **79** |
| G2 -> F4 | 7 | 2 | 3 | none | 73 |

**Chosen: E6 (nine 27s) x F4 (two 26s), T = 1, no five-branes.** Green-Schwarz (Kumar-Morrison-Taylor data; control reproduces 13062's E6 (-5, 3) and E7 (6, -8)):

- F4: a.b = 1, b.b = -3, b = (1, 2). E6: b = (-2, -1). b_E6.b_F4 = 0, as required with no bifundamentals.
- 210 positivity vectors j, e.g. (-3, -2).
- H = 243 + 52 + 79 = 374, V = 130.

The F4 factor at level 1 inside E8 is the Fibonacci partner of G2 (Pass 13072). **The spacetime Fibonacci sector and the (9,0) family content coexist.** This reverses the exclusion of Pass 13075, which inherited 13061's wrong split. The nine 10s inside the 27s supply the six Delta pairs of the Z12 axion-like particle. The anomalous U(1)s of 13063 are absent in this realisation.

## 3. Dilaton plus radius: no perturbative de Sitter

Variables: 4D Einstein-frame potential sum_i c_i s^{-p_i} R^{-q_i}, with (p,q) = (2,2) one-loop, (3,2) two-loop, (1,4) curvature + branes, (1,6) gauge flux, (2,6) RR flux, and every allowed sign.

- **Exact criterion:** at a stationary point the terms lie in the null space of the exponent matrix. A de Sitter minimum exists for some coefficients iff a null vector with the allowed signs has V > 0 and a positive-definite Hessian.
- Controls: the 1D radion window of 13075 is found, decoupled 2D windows are found, and an all-positive set fails.
- **Result: none of the 16 term subsets of size 3-5, under any allowed signs, admits a dS minimum.** 3000 random coefficient sets solved directly also give 0.

The hexagonal dS branch of 13075 therefore needs a non-perturbative dilaton term. Gaugino condensation in the hidden F4 of section 2 is the natural candidate. It is not computed here.

## 4. Photon and graviton on the crystal walk

All 12 bands of the two-step walk: at k = 0 the eigenphases are 0 (x6) and +-1.911 (x3 each).

- Near phase 0 there are four flat modes (speed 0) and one acoustic mode, at +theta and -theta (signed check), with speed 1/sqrt2 per shift in every direction.
- The gapped bands move at 0.354 per shift.

**The walk has exactly one massless mode.** It cannot carry two photon and two graviton polarisations on a common branch. Equal speeds for light and gravity therefore need internal structure beyond the walk, such as the tensor construction of GAUGE_WAVE.md. That is not derived.

## 5. Lifetime of the radion window (Hawking-Moss)

With V = a^{3/2} c^{-1/2} f(y), the exponent is B = 24 pi^2 (1/V_min - 1/V_max):

| b^2/ac | 3.05 | 3.5 | 3.95 | 3.999 |
|---|---|---|---|---|
| B x a^{3/2}/sqrt(c) | 11 | 670 | 1.8e4 | 9.5e5 |

- Near the lower edge the vacuum decays quickly.
- At today's V_min ~ 1e-120 the exponent is ~2e122, so the vacuum is stable against decompactification.
- Flux-changing (Brown-Teitelboim) decays need the membrane tension and are not computed.

## Status

Not a theory of everything. Open: dilaton stabilisation, the size of Lambda, and the photon-graviton speed equality.
