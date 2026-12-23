# Pass 13108: families as orbits of degenerate points, normalised couplings, two-loop Yukawa terms, up partners on a threefold

Builds on the parallel track: quintic monad `toe_20261211_quintic_c5_mirror_free_cubic_monad.py`, exact cubic `toe_20261211_quintic_exact_rational_cubic_dflat_obstruction.py`, Fermat form in packet `polar_fugacity_arithmetic_20261222/matter.md`, metric proxy `toe_20261211_quintic_low_order_metric_yukawa_proxy.py`. Paper v0.16. Test `tests/test_toe_pass13108.py`.

## 1. Sum over degenerate points (theorem)
F(x): O(1)^6 -> O(2)^3 on P^4 loses rank at 15 points = 3 free C5 orbits (generic F). psi_a F(p_a) = 0. Then
cubic(q) = const x sum_a (psi_a.q(p_a))^3 / (f(p_a) j_a), j_a = Jacobian of psi F(x) = 0 on P^2 x P^4.
Proof: each term kills the image of F; multiples of f give a sum of (3,1)-numerators over the zeros of six (1,1)-sections, zero by Euler-Jacobi ((6,6)-(3,5) = (3,1)); the cokernel is one-dimensional. Assumes simple zeros and a nonzero sum. Check: 21 of 21 coefficient sets, error below 1e-13 (`toe_pass13108_points.py`); Aronhold invariant zero in all 21. So the Fermat form in `matter.md` is not special to the supplied coefficients. Two complex conjugate orbits occur in 1 of 21. Changing the quintic f changes only the weights 1/f(p_a), not the directions.

## 2. Normalised couplings (`toe_pass13108_quintic.py`)
Plain Monte Carlo fails: near one C5 orbit the bundle almost degenerates (singular value 0.07 against a typical 4) and exact forms did not integrate to zero. With extra points around the minima the integrals reproduce the exact integers (7 resolved ratios 1.00-1.02, the other 3 have errors above 60%).
Units: torus 1, Kaehler modulus of the standard embedding 2/sqrt 3.

| bundle metric | kappa/g | cosines | HYM error |
|---|---|---|---|
| flat base, induced | 20.5, 0.70, 0.32 | -.53 -.52 .02 | 2.6 |
| induced | 18.7, 0.64, 0.30 | -.53 -.51 .02 | 2.8 |
| balanced m=1 | 20.2, 0.61, 0.34 | -.53 -.54 .03 | 1.8 |
| balanced m=2 (two samples) | 20.4 / 23.3, 0.61 / 0.63, 0.34 / 0.37 | -.54 -.55 .05 | 1.5 |
| balanced m=3 | 23.0, 0.65, 0.37 | -.55 -.56 .06 | 1.3 |

NOT converged to the HYM metric (error of order one); 20 g is outside perturbation theory. Related numerical work: arXiv:2512.10907, arXiv:2402.01615.
CORRECTED in Pass 13109 (set 6 was too small by 22; medians 7.0, 2.1, 1.1; 9 usable sets, at most 3.6%).
21 coefficient sets: median kappa/g 5.4, 2.0, 0.9; median |cos| 0.38 (10 of 63 below 0.1).
Loop ladders with computed couplings, angles ignored, g = 0.55, squared starting masses 1 +- 0.5: 11 sets with all couplings below 3; both steps within 20% in 0-3.3% of trials.
Mixing from the metric is of order one, the fit needs 0.247, 0.0105, 0.0010. Not explained.

## 3. Two-loop Yukawa terms (`research/flavour_check/two_loop_yukawa.py`)
hep-ph/0211440 eq. 35 with explicit components, quartics neglected. SM coefficients -12, -11/4, -1/4, 36, 225/16, 393/80 reproduced; Yukawa tensors gauge invariant to 1e-16. Evaluated along the solution and applied family-blind to active partners; not applied to the light operators after decoupling.
Result: step 6.2755 +- 0.0246, x_U 0.524, k 0.823, chi2 2.99; 2 pi: chi2 3.09.

## 4. Up-type partners and families on one threefold (`toe_pass13108_onegeometry.py`)
X = (2,2,-K_B) in P1 x P1 x B: h*(O(a,-a,0)) = (0, a^2-1, a^2-1, 0). M = O(1,-1,0): no (3,2,2), three U pairs. Compare Font-Ibanez (0811.2157) on surfaces. Slope zero at t1 = t2; the exchange of the two P1 reverses M.
Families from four line bundles: B = P2, |entries| <= 5: 21 usable line bundles, none; B = P1 x P1, |entries| <= 2: three families none (indices are even there), six families 802 index solutions, none passes slope and anomaly tests together. Non-split rank-4 bundles not searched. U pairs are massless here; mass not studied.
Quintic: chi(V(n)) = -3 + (n^3 - n)/2 = -3 for n = -1, 0, 1, but Picard number one gives every flux a nonzero slope.

## 5. V_us
Decoupling scale x 1/2 or x 2 per partner kind, shift of theta_12 (1e-3): U .29, E .15, Q .07, D .04, N .03; total .34. Lepton error 1% -> 0.3%: V_us = 0.2238 +- 0.0008 (inputs) +- 0.0003 (matching). K_l3 0.2231 +- 0.0006, K_mu2 0.2252 +- 0.0005: 0.7 and 1.4 sigma. The 0.3% is an assigned allowance, not a calculation.
