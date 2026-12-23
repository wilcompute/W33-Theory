# Pass 13106: Higgs loop term corrected, separate implementation, R symmetry, V_us

Scripts `research/flavour_check/rebuild.py`, `independent.py` (fixed), `analysis/toe_pass13106_ideas.py`; test `tests/test_toe_pass13106.py`; paper v0.14.

## 1. Correction: Higgs loop term
`independent.py` multiplied Tr(Y+Y) by 1/2. The Standard Model needs T = 3 y_t^2 (sum 9/2); the recipe gave 3/2. The earlier Standard Model check covered legs and vertices, not T. Also the split between D and Delta was 3/4 : 1/4 instead of 3/5 : 2/5 (negligible). The term acts equally on all light masses, so only quantities tied to the top quark move.

| quantity | before | corrected |
|---|---|---|
| main fit, step | 6.267 +- 0.025 | 6.270 +- 0.025 |
| main fit, x_U | 0.487 +- 0.010 | 0.585 +- 0.017 |
| main fit, chi2 free / 2 pi | 2.75 / 3.19 | 2.82 / 3.12 |
| singlet, best x_u | 0.42 | 0.44 (chi2 2.46) |
| singlet, x_u = g: steps | 6.24, 6.21-6.25 | 6.24, 6.29-6.33 (+- 0.04) |
| singlet, 2 pi twice, x_u = g2 / g3 | 8.4 / 15.3 | 7.0 / 6.2 (free 3.5 / 3.7) |
| upper limit on M_3 | 8e11 | 7e11 GeV |
| draft `manuscripts/flavour_note` setting (x_U = 0.55 fixed) | chi2 2.5, gamma 63.9 | chi2 4.5, gamma 64.1 |

Tau/bottom, mu and r = delta^2/2.4 do not change. The draft text itself has NOT been updated yet. Older scripts that import `independent.py` (before Pass 13093) have not been rerun.

## 2. Separate code
`rebuild.py` (own loop coefficients from textbook rules, fixed-step Runge-Kutta) agrees with `u_only.py` in all light masses, |V| and third-family couplings to 4e-4 at 1000 steps, improving with step number. It covers the singlet version. The two-partner version is covered by the Standard Model limit of the loop code only.

## 3. Two versions, one measurement?
gamma 64.15 and 64.12, m_u/m_c and V_us nearly equal, proton lifetime near 1e36-1e37 years in both. No planned low-energy measurement separates them. With 2 pi steps the two-partner version fits better (chi2 3.1 against 6.2), which is not decisive.

## 4. R symmetry
Matter 1, Higgs and flavons 0, X 2, W 2. Conditions: X linear, no pure flavon term, no dimension-4 and dimension-5 proton decay. With one Higgs pair per SU(2) the only order up to 24 is 4, with universal nonzero anomalies (6 = 2 mod 4): the known Z4^R (Lee et al. 1009.0905); needs a Green-Schwarz field. Without that field: none for one pair, orders 3 and 6 for two pairs. X^3 stays allowed and is harmless at X = 0. Gravitational anomaly not decided. Supersymmetry is required above S1 = 1e17 GeV.

## 5. V_us
Leaving out theta_12: 0.2237 +- 0.0011 (two partners), 0.2229 +- 0.0011 (singlet). K_l3: 0.2231 +- 0.0006 (+0.5, -0.1 sigma). K_mu2/pi_mu2: 0.2252 +- 0.0005 (-1.3, -1.9 sigma).

## 6. Tau and bottom
Operator with two adjoint insertions, 1 + z (B-L)^2: z = 0.48, or 0.30 with the SU(4) stage; natural size (M_X/M_*)^2 = 0.14, so coefficient 3.5 or 2.2. Possible, not explained.
