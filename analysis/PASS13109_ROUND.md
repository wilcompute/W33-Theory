# Pass 13109: three families next to the up-type flux, point rule for other bundles, tuned mixing, metric error, U masses

Scripts `analysis/toe_pass13109_{monads,candidate,tune,metric}.py`, test `tests/test_toe_pass13109.py`, paper v0.17.

## 1. Family bundle on X = (2,2,3) in P1 x P1 x P2 with M = O(1,-1,0)
W = V x M^(1/2), c1(W) = 2M. Since chi(M^a) = 0 for all a, the four conditions chi(W M^k) = -3, k = -2..1, are ch3(V) = -3 and c2(V).M = 0; the D triplets are then vector-like. Anomaly: c2(V) <= (24,24,27).
Monads 5 -> 1, entries (-1..3, -2..2, -1..2): 389 with the right indices, 104 anomaly-allowed, 1 passes the line-bundle stability test (tested only at t = (1,1,s), s = .2, .5, 1, 2, 5).
W = ker[(0,0,1)+(0,1,-1)+(1,-1,1)+(1,0,1)+(2,-1,-1) -> (2,1,1)], c2(V) = (2,2,20).
Random maps over F_32003 (`_candidate.py`): h0(W M^k) = 0; one destabilising line bundle O(0,-2,1), harmless for s >= 1; kernels of three or four of the five terms have negative slope only for s > 2.30, so the window is s > 2.30. 66 twists undecided (non-polynomial sections); general rank-2 and rank-3 subsheaves not tested. NOT a proof of stability.
Cohomology: k = 0, -1: h1 = 9, h2 = 6; k = -2: h1 >= 21, h2 = 18. Net three, not mirror-free.

## 2. Point rule
Same proof for every rank-3 kernel bundle: cubic = one cube per degenerate point in the ambient P^4. 62 positive monads on the quintic (c1 = 0, c2 <= 10, targets <= 6): points > families in 61, equal only for O(1)^6 -> O(2)^3 (15 = 15). Example O(1)^4 -> O(4): 50 families, 81 points. Upstairs counts, no quotient.

## 3. Moving the points
Six searches, 170 s each, cost = cosines plus a penalty for couplings outside 0.8-2 g. Best cosines .009, .098, .043 (couplings 15.5, 9.3, 1.5); best couplings 2.4, 2.1, 0.2 (cosines .23, .40, .25). No run met both. The hierarchy .247, .0105, .0010 was not targeted. Free coefficients, so no prediction. The parallel packet `local_neutral_exchange_20261223/matter.md` (daf701e12) proves that ordinary automorphisms on this class act on the projective family space with order at most 2, so no geometric symmetry protects orthogonal, equal couplings; for the supplied coefficients it finds the large coupling cannot be removed by better matter forms alone.

## 4. Size of the couplings
Same sample, degree m of the bundle metric 2, 3, 4, 5: HYM error 1.52, 1.33, 1.19, 1.01; couplings 25.2, 24.8, 24.4, 23.8 / .666, .658, .650, .642 / .374, .371, .367, .363. Eight samples at m = 2: 22.7 +- 1.2, .632 +- .028, .368 +- .018 (scatter of one sample). The remaining HYM error is still of order one; a further fall of order 10% is a guess by linear extrapolation.
CORRECTION to 13108: the residue formula with one constant reproduces the scan except set 6, where Monte Carlo missed a peak (22x). With denser points near the minimum the discrepancy falls to 10.8x; sets 5, 11, 12 move to 1.08 +- .06, 1.10 +- .04, 0.98 +- .03. Formula values are now used: medians 7.0, 2.1, 1.1; 9 usable sets; ladders 0-3.6%.

## 5. Masses of the flux partners
h*(O(2,-2,0)) = (0,3,3,0) for every X in the class. U, U^c commute with SU(4), so products with H1(End V) vanish; H1(O) = 0 removes deformations of the flux. No classical mass, to all orders, while M and V do not mix. General for any CY3. Mixing (a VEV of a right-handed-neutrino type field) breaks SU(2)_R x U(1), which the model has only at 1e12 GeV.
