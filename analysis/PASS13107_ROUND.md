# Pass 13107: separate code for the main fit, two loops, V_us budget, Fermat family cubic, draft updated

Scripts `research/flavour_check/rebuild_two.py`, `analysis/toe_pass13107_ideas.py`; test `tests/test_toe_pass13107.py`; paper v0.15; draft `manuscripts/flavour_note`.

## 1. Main fit, separate code
Loop coefficients counted by hand from components; they reproduce the averaged coefficients of `independent.py` (11.25, 3/2, -3/2, 1/2, -3/8). U and Q run separately (different Casimirs, leg 1 and 1/2, vertex -2 only for U).

| running | step | x_U | chi2 | 2 pi chi2 |
|---|---|---|---|---|
| independent.py (average) | 6.270 +- 0.025 | 0.585 | 2.82 | 3.12 |
| rebuild_two, one loop | 6.270 +- 0.025 | 0.556 | 2.79 | 3.10 |
| + partner thresholds in gauge running | 6.274 | 0.526 | 2.94 | |
| + two-loop gauge and QCD | 6.274 +- 0.025 | 0.522 | 2.93 | 3.08 |

k = 0.837 (one loop), 0.823 (two loops); gamma 64.2. Freed lepton factor 3.007 +- 0.023. Not included: two-loop Yukawa terms. The leptonic triplet and singlet are treated with an average Casimir (affects only the lepton legs and the Higgs trace).

## 2. Draft
`toe_pass13011_rge.py` uses T = 3K_u + 3K_d + K_e: the first program had the correct Higgs term, so the main table of the draft stands. Changed: paragraph on the independent check, x_D (0.015), x_U for equal steps, statement on loop order.

## 3. V_us
Prediction 0.2236 +- 0.0011. Error per input (units 1e-3): u 0.48, c 0.34, d 0.39, s 0.39, e 0.49, mu 0.49 (the last two from the assigned 1% theory error). Quark errors halved, leptons at 0.2%: 0.4. Full fit with K_l3 value: chi2 1.74; with K_mu2 value: 3.57.

## 4. Family cubic x^3 + y^3 + z^3 (parallel ff3c3eed8)
Each vacuum value gives mass to one family. Same coupling kappa for all, n = 5 pairs, gauge coupling 0.55, squared starting masses uniform in 1 +- spread. Fraction with both steps within 20% of 6.27, 6.30:

| kappa | spread 0.5 | spread 0.9 |
|---|---|---|
| 0.7 | 1.9% | 0.8% |
| 0.85 | 2.6% | 1.1% |
| 1.0 | 2.5% | 1.3% |
| 1.5 | 1.1% | 1.5% |

Median steps for kappa = 1, spread 0.5: 3.8 and 5.8. Steps equal within 5%: about 2%, no preference. This removes the alignment obstruction of 13100/13101 in this geometry but: kappa not computed, no mixing entries, coupling is that of 27^3 (down-type partners), quintic model differs from the Tian-Yau model of the paper, absolute scale not imposed.
