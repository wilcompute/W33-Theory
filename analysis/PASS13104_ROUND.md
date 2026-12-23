# Pass 13104: which entries the data need; a second relation with exp(-2 pi); flux and tau/bottom

> **Correction (Pass 13105):** the singlet-only fits used here stopped integrating near 4e13 GeV because of a solver failure. Corrected numbers are in `PASS13105_ROUND.md`; the stored JSON files have been regenerated.

Scripts `research/flavour_check/entries.py`, `analysis/toe_pass13104_ideas.py`; test `tests/test_toe_pass13104.py`; paper v0.12. All fits: two loops, x_u = g3 = 0.553, sign -1.

## 1. mu
mu in families (1,2,3): chi2 1.69; (2,3): 1.54; (3) only: 2.98; (2) only: 981; none: 981; (2,-3): 9.7. Only the third diagonal entry, 0.00084, is needed. It is one extra entry, not evidence for a universal term. The aligning Z12 allows it with a field of charge 10, but the same field then couples to U, where the entry must be 3.5e-6. An additional distinction between D and U is needed.

## 2. exp(-2 pi) and the mixing entries
Steps fixed at 2 pi: a3 = 0.2463 +- 0.0008; 2 exp(-2 pi/3) = 0.24629. Both imposed: 7 parameters, 13 data, chi2 3.30. Free steps: 0.2467 +- 0.0008.
Found after the fact. Chance for at least one of four entries, form c q^(k/n): 3.5% (c = 1,2,3; n = 3), 8%, 16%, 35% (c = 1/6..6, n up to 6). a2 = 0.01044, a1 = 0.0010, mu = 0.00084 match nothing simple in the first two sets.
Status: observation. A derivation would have to give factor 2, power 1/3 and the other entries.

## 3. Flux broadening
Modes of width 1 + X n (X = B-L), normalisation (1+Xn)^(1/2): x_e^2/x_d^2 * M_D/M_Delta = 0.996, 0.965, 0.909, 0.831 for n = 0.1, 0.3, 0.5, 0.7. Needed 1.15. Wrong sign, because sum of X^2 is larger for the lepton coupling (2 against 14/9) and the D mass coupling is reduced. Assumes equal widths without flux.

## 4. Missing two-loop Yukawa terms
Estimated size 1.5% of the one-loop Yukawa terms (Standard Model: 36 g3^2 y^2 against 4.5 y^2). Rescaling by 0.985 and 1.015: chi2 for 2 pi twice 3.18 and 3.42. They cannot decide the question. Estimate, not a calculation.

## 5. Parallel three-level vacuum (compact_polar_gauge_20261222)
Its stable point r = (0.941, 0.058, 0.001), r = |a|^2, gives steps of about 1.4 and 2.0 in ln|a|; needed 6.25 and 6.31. Reaching total 12.6 instead of 3.4 would need further tuning of a branch that already exists only for sub-percent parameter ranges. It does not explain the fitted steps.
