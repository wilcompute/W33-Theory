# Pass 13102: alignment by a symmetry, x_u as a gauge coupling, tau against bottom, size of Newton's constant

> **Correction (Pass 13105):** the singlet-only fits used here stopped integrating near 4e13 GeV because of a solver failure. Corrected numbers are in `PASS13105_ROUND.md`; the stored JSON files have been regenerated.

Scripts `analysis/toe_pass13102_ideas.py`, `research/flavour_check/gauge_xu.py`, `tau_bottom.py`; test `tests/test_toe_pass13102.py`; paper v0.10.

## 1. Alignment
W = X (S1 S3 - c S2^2) with charges q, q+1, q+2 for S and -(2q+2) for X forces equal steps up to ln c for any epsilon. Requiring all other X S^n (n <= 5) below 1% of the wanted term: smallest group Z6, charges 3,4,5. Assumes a holomorphic superpotential and S a gauge singlet (not true in Tian-Yau, where S carries E6 charge).
Measured with x_u = g: ln c = -0.16, -0.12, -0.09 (+-0.05) for x_u = 0.537, 0.545, 0.552. Size of epsilon not explained: one flat direction remains.

## 2. x_u = g and delta
g2, g3 at 3e16 GeV = 0.537, 0.552 (singlet partners only). Fit: chi2 1.46-1.57 (sign -1), 2.9-3.1 (sign +1). Steps 6.25 +- 0.025 and 6.41, 6.38, 6.34 +- 0.04. Two steps 2 pi: chi2 12.8, 8.2, 5.2. Free equal steps: 11.3 and 5.2.
So if x_u = g, exact 2 pi twice is disfavoured. x_u = g assumes flat profiles; it is compatible with the free fit, not selected by it.
delta = 0.0094/0.545 = 0.017. Triple intersection alpha^(3/4) = 0.057-0.061; remaining overlap about 1/6, not derived.

## 3. delta against epsilon
ln delta / ln epsilon = 0.633-0.682 (x_u free): 2/3 inside. Chance for a fraction with denominator <= 2, 3, 4: 10, 20, 29%. Not significant.

## 4. Tau and bottom
Common coupling and common mass (k = 1) at 3e16 GeV: chi2 122 and 132, excluded. Only x_e^2/(x_d^2 k) = 1.15 +- 0.01 is measured: k = 0.871 +- 0.012 with equal couplings, or x_e/x_d = 1.071 +- 0.006 with k = 1. With both free they are degenerate.
Leaving out m_tau: the fit does not determine it (minimum at about 4 times the observed value with an error of order one). No prediction.
Running from 3e16 GeV is included. Two-loop running and SO(10) thresholds are not.

## 5. Newton's constant
1/alpha = M*^4 V4, M_P^2 = 4 pi M*^8 V6 (Beasley-Heckman-Vafa 0806.0102), V_n = R^n: 1/R = alpha M_P/sqrt(4 pi) = 1.63e16 and 1.48e16 GeV; the unification fit gives M_X = 1.53e16 and 1.38e16 (matching at 1e16 and 3e16). G within 15%. With V_n = (2 pi R)^n the scale is 2 pi larger and G is off by about 45. Known relation, order of magnitude only; Einstein gravity in ten dimensions is assumed.
