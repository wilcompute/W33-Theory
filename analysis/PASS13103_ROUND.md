# Pass 13103: two-loop fit, tau/bottom threshold, texture test of the aligned model, explicit geometries

> **Correction (Pass 13105):** the singlet-only fits used here stopped integrating near 4e13 GeV because of a solver failure. Corrected numbers are in `PASS13105_ROUND.md`; the stored JSON files have been regenerated.

Scripts `research/flavour_check/two_loop.py`, `analysis/toe_pass13103_ideas.py`; test `tests/test_toe_pass13103.py`; paper v0.11.

## 1. Correction to 13102
The flavour fit ran the gauge couplings without partner contributions and at one loop. Now: partner thresholds, two-loop gauge matrix (checked against the known Standard Model matrix), two-loop QCD mass anomalous dimension. Not included: two-loop Yukawa terms.
x_u = g3 = 0.553: steps 6.253, 6.307; 2 pi twice chi2 3.3 (was 5.2). x_u = g2 = 0.538: 6.255, 6.367; chi2 7.2 (was 12.8). 2 pi twice is allowed for x_u = g3. c = 0.89-0.95.

## 2. Tau and bottom
Two loops: x_e/x_d = 1.075 (no help). SU(4) unbroken above 1e14 GeV: 1.039, or k = 0.927 +- 0.013 instead of 0.865. Right sign, half the size. Caveat: 1e14 is the second mass from the unification fit; in the flux construction SU(4) is broken by compactification and such a stage is not guaranteed.

## 3. Texture and anomalies of the symmetry
Parity needs Z12: S = 6,8,10, partners -(3,4,5), X = 8. Colour and weak anomaly 0; gravitational 2 mod 6, needs a singlet of charge 4 mod 6.
Expected entries of M_D eps^(1/2), eps, eps^(3/2), third diagonal eps^2; fit/expected = 5.6, 5.4, 12, 228. The universal mu breaks the pattern: the simple form fails for D. The same charge also allows S2 in the 1-3 entry of M_U.

## 4. Size of the step
Radiative breaking along the flat direction (gauge coupling 0.55, running coupling): ln = 6.25 needs kappa = 2.2, 1.46, 1.07 for n = 3, 5, 8 copies. kappa 0.8 to 1.0 (n = 8) changes ln from 10.7 to 7.1. Possible, not a prediction.

## 5. Geometry factor
First excitation over the fitted M_X with V_B = V_S^(3/2): square T4 6.7, P1xP1 5.4, P2 5.5, lightest flux-charged vector on P1xP1 3.8. G off by 14-45; needs a transverse space 4-7 times longer. The 15% agreement of 13102 was an accident of the convention.
