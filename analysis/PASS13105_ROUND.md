# Pass 13105: solver failure in the singlet-only fits; modular power rule; Z12 x Z3; blind tests

> **Correction (Pass 13106):** the Higgs loop term was a factor 2 too small in both fits. The stored JSON files are regenerated; the verdict on 2 pi twice changes to allowed. See `PASS13106_ROUND.md`.

Scripts `research/flavour_check/predict.py`, `u_only.py` (fixed), `analysis/toe_pass13105_ideas.py`; test `tests/test_toe_pass13105.py`; paper v0.13.

## 1. Correction to 13098-13104
`u_only.py` used absolute tolerance 1e-30. After the second partner threshold (3.6e13 GeV) the solver stopped with an error status that was not checked, so the last factor of about 36 in energy was not run. Found because moving the SU(4) scale below 3e13 GeV changed nothing. Fixed: tolerance follows each block, failure raises. The two-partner fit (`independent.py`, steps 6.267 +- 0.025) is not affected: checked, no failure, same chi2 with the other tolerance.

| quantity | before | corrected |
|---|---|---|
| best chi2, x_u free | 1.2 at 0.46 | 2.4 at 0.42 |
| first step | 6.26 | 6.25 +- 0.03 |
| 2 pi twice, x_u free | 3.5 at 0.565 | 5.7 at 0.53 |
| x_u = g, two loops: steps | 6.25, 6.31-6.37 | 6.24, 6.21-6.25 |
| x_u = g2 / g3: 2 pi twice | 7.2 / 3.3 | 8.4 / 15.3 (free: 3.5 / 3.7) |
| unbroken 10 (k = 1) | 122 | 219 |
| x_e^2/(x_d^2 k) | 1.15 | 1.21 +- 0.02 |
| after SU(4) stage from 1e14 GeV | half removed | one third removed |
| M_D/M_U = 2e-4 | 20 | 9 |
| upper limit on M_3 | 9e11 | 8e11 GeV |
| mu only in family 3 / none | 3.0 / 981 | 5.5 / 1184 |

r = delta^2/2.4 is unchanged. The statement of 13103 that 2 pi twice is allowed again is wrong for x_u = g3.

## 2. Powers of q
Phases r_ij = e_i + f_j under tau -> tau+1; parity r_12 = r_21; so 2 r_12 = r_11 + r_22 mod 1. Integer diagonal gives r_12 in {0, 1/2}. Checked by enumeration for levels 2-12. 2 q^(1/3) cannot arise this way. Assumes one modulus and leading powers.

## 3. Separation of U and D
Z3: D, D^c, Delta -1; phi 1; A12, A13, A23, A33 2; rest 0. Z12: A = 7, 8, 9, 10. Gives x_d ~ phi, M_D ~ phi^2. Anomalies (colour, weak, gravitational) vanish for both groups, the four A fields supplying what 13103 found missing. Largest unwanted term in M_U12 is 5e-7. S2 is allowed in M_U13; the fit absorbs it (chi2 3.7, the ratio c changes). A13 must be odd under parity, otherwise it also enters the 2-2 entry. The R symmetry that keeps X linear is not checked. Sizes of A and phi not explained.

## 4. Blind tests
Leaving out theta_12, steps free: predicted 2.8 +- 1.4 input errors below the measured value (0.2248 +- 0.0011 against 0.2271 +- 0.0008 rad), 1.6 sigma. Mild tension.

## 5. Relations among small entries
Rule fixed in advance: products with exponents -1..1 (a3: -2..2), c = 1/2, 1, 2: 0 hits in 195, 0.8 expected.
SU(4) scale: lowering it to 1e12 GeV leaves k = 0.91; k = 1 is not reached.
