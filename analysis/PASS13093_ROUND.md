# Pass 13093: the new main paper; the partner step is close to 2 pi; the coupling half and the flavour half contradict each other

Paper: `papers/toe/` (`toe.pdf`, 9 pages; claims in `claims.json`; build with `py -3 papers/toe/build.py`).
Scripts: `analysis/toe_pass13093.py`; `research/flavour_check/equal_steps.py`, `nome_test.py`, `nome_predict.py`, `join_couplings.py`. Test: `tests/test_toe_pass13093.py`.

## 1. Equal steps, fitted properly

S = M(1, eps, eps^2), 10 numbers, 13 observables: chi2 2.75, ln(1/eps) = 6.267 +- 0.025, x_U = 0.487 +- 0.010, gamma = 64.1, M_t = 172.9. The top mass is not a prediction: without the measured y_t, x_U is undetermined.

## 2. Is the step 2 pi?

- Fixed at 2 pi: chi2 3.19 (+0.44) with 9 numbers. Fixed at 6.20 or 6.35: 10.3 and 13.8.
- Matching scale 1e16 to 1e17 GeV moves the free step from 6.261 to 6.274.
- Left out one at a time, m_u, m_c, V_us, V_cb and the CKM phase come back at -0.6, +0.8, -1.7, +7 (error 10) and -0.9 input errors.
- **Chance:** a random step in 3-10 is this close to a multiple of 2 pi in 0.5%, of pi in 1.4%, of pi a/b (b <= 4, b <= 6) in 6%, 12%. Suggestive, not evidence.
- Natural reading: charges 0, 1, 2 and an instanton factor exp(-2 pi T) at the self-dual point T = 1. Not built. The hexagonal torus of the draft would give 5.44, excluded.

## 3. The two halves do not fit (new, important)

The hypercharge link 1/alpha_Y = 20 pi was matched with Standard Model running. With SU(2)_R at 1e12 GeV and the fitted partners:

| content | 1/alpha_Y = 20 pi at | 1/alpha_2 | 1/alpha_3 |
|---|---|---|---|
| Standard Model (control) | 1.5e16 GeV | 46 | 45 |
| left-right, no partners | never | | |
| left-right + fitted partners | 3.0e14 GeV | 38 | 34 |
| links require | | 46 | 45 |

One loop; partners lighter than v' are switched on at v'. The gap is about 25%. **The two best chains of the programme cannot both be right as written.** Recommended: keep flavour, drop the hypercharge link, keep the general law alpha = 1/(2 pi S).

## 4. Can Tian-Yau give S?

- Theorem: sum |M_aa| >= s3 - s2 - s1 for complex symmetric M. Equal steps need a diagonal of at least 99.8% of the largest mass in any basis. (Generalises the triangle argument of toe_core.) U(1)^2 forbids that diagonal at leading order.
- Class A plus left-right parity is exactly antisymmetric, the shape i[a]x of M_D. Class A was rejected for massless leptons; in a seesaw that objection must be re-examined.
- Obstacles: the leading coupling would have to be smaller than the higher-order one, and the 27 has no up-type partner.

## 5. Which curves give three families?

Complete list: E6 (c1.D, g, lambda) = (1, 0, 3/2) or (2, 0, 1/2); SO(10) (1, 0, 1); SU(5) (1, 1, 1/2), only on dP8. The SU(5) row was found first by the parallel track (b645fab49). Necessary conditions only.

## 6. Parallel commits read (22 December)

All six packets plus 1ce1741f6. Used in the paper: the gravity no-go results, Regge benchmarks, order-independent clocks, the dP8 bundle, whose determinant obstruction was repaired by a2848c957 (stability, full matter and Wilson-line breaking still open; five-branes needed). **Conflict with our draft:** a one-Hubble estimate at about 1e6 GeV needs g_a >= 2.7e-9 GeV^-1 for direct helical-field growth, about 50 times our particle's coupling. The estimate assumes constant conditions.

## Reading

couplings_from_geometry: pages 1-16 of 62. The rest, and the W33 and Holonet books, are still to be read.

## Status

Not a theory of everything. The paper lists five gates; the first (one spectrum) now fails explicitly.
