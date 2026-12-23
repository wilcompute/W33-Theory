# Pass 13101: the ratio 1e-4 is not independent; mirrors do not rescue the loop mechanism

> **Correction (Pass 13105):** the singlet-only fits used here stopped integrating near 4e13 GeV because of a solver failure. Corrected numbers are in `PASS13105_ROUND.md`; the stored JSON files have been regenerated.

Scripts `research/flavour_check/delta_ratio.py`, `analysis/toe_pass13101_mirrors.py`; test `tests/test_toe_pass13101.py`; paper v0.9.

## 1. M_D/M_U = r
Profile (sign -1): chi2 = 10.1, 3.4, 2.2, 1.6, 1.3 at r = 0.5, 0.8, 1.0, 1.2, 1.5 x 1e-4 (20 at 2e-4, Pass 13100). Allowed about (0.7-1.7)e-4.
Over the allowed range x_d = 0.0094-0.0096 and x_d^2/(r x_u^2) = 2.41-2.43.
So with delta = x_d/x_u = 0.014-0.019: r = delta^2/2.4. **One small number, not two.**
Reason: light masses go as x^2/M. Up and down quark have similar masses, so x_d^2/r is close to x_u^2; the third family is saturated, so m_b/m_t measures x_d/x_u.
Reading: one suppression factor delta for each 10 of SO(10) (wave function, or one unit of a family-blind charge). It drops out of light masses and shows only in m_b/m_t. The lepton partners sit in the same 10 and need the same factor (k = 0.87). The size of delta is not explained.
The shared-fibre idea of Pass 13100 stays excluded: a gauge-type mass does not feel a wave-function factor. Partner masses of D must come from a cubic coupling.

## 2. Low-rank directions
Dimension count for generic linear systems: among seven D with nine fields every vacuum direction makes at least 5 heavy (same for symmetric matrices with 6 even fields). After removing four mirrors, rank 1 becomes possible (3x3, nine fields), but not within three net lepton families alone (at least 2). Moving away from the symmetric point therefore does not help by itself; mirrors could.

## 3. Cascade with mirrors removed
Random three-dimensional subspaces of Q, Q^c, nine lambda kept, couplings of the symmetric point. Median steps 0.5 and 1.0 (random masses), 0.4 and 0.9 (equal masses). 0 of 560 cases exceed a total of 12.3; needed 6.2 and 6.2. The dominant direction couples to all three families. **The loop mechanism with generic mirrors is closed as an explanation of the steps.** Aligned directions would need a family symmetry.

## 4. Pole mechanism on dP8 (parallel fb2a609fb)
The mass matrix is the inverse of a map whose corank is h^0(D, M|_D) <= 1 for a degree-zero bundle on a smooth elliptic curve. Near the special locus one partner becomes much heavier than the other two; two successive steps do not arise this way.
