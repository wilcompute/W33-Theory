# Pass 13091: the chosen vacuum (t = 63.35) does not exist; predictions 2, 3, 5 and 11 are withdrawn. New: SU(3) spectral covers with a rational matter curve always give an odd number of families

Script `analysis/toe_pass13091.py`, data `data/toe_pass13091.json`, test `tests/test_toe_pass13091.py`.
Corrects Passes 13077, 13078, 13085, 13087-13090. PREDICTIONS.md, F1_MODEL.md and the draft are corrected.

## A. The potential used coefficients that geometry does not allow

V = V_F(s)/t + L t/s^2 - b/(s t) + c/(s t^2). Pass 13077 solved for L, b and c freely ("inverse design"). But b is geometric and c is a quantised flux:

- **b** = 2 pi chi = 4 pi for a smooth sphere. For a true T2/Z6 orbifold it is 0, because the cone points' own tension cancels their curvature. The chosen point needs b = 5e-13.
- **c** = (2 pi n)^2/2 up to the gauge normalisation: 0 or about 20. The chosen point needs 4e-11.

With allowed values, stationary points were solved exactly at 400,000 random (s, t, A) for each case (s = 2-60, t = 1-1e4, L left free):

| case | dS minima | m3/2 |
|---|---|---|
| control: old free coefficients at three old points | 3 of 3 recovered | |
| orbifold, no flux | 0 | |
| orbifold, n = 1 | 4556 | >= 2.6e14 GeV |
| orbifold, c = 0.01 (weaker than any flux quantum) | 8506 | >= 4e12 GeV |
| sphere, n = 0, 1, 3, 10 | 0 | |

The survivors have s = 4.5-12 and m3/2 at least 4000 times mu0. **No allowed case gives a de Sitter vacuum near mu0.** The 18 "natural" points, their mass spectrum and the claim that the F4 condensate stabilises the hexagonal branch are withdrawn. Normalisation of t could shift b and c by factors of 10-100, not 1e12.

## B. The gauge couplings fail independently

The one-loop gauge kinetic functions were never included: f_vis = S + beta T, f_hid = S - beta T. On K3 x T2 with instanton numbers (12+n, 12-n), beta = n/2; for E6 (k = 15) x F4 (k = 9), beta = 3/2. (Form f = S +- xi T: hep-th/9912206. The value n/2 is quoted from memory of the N = 2 literature, not re-derived.)

- At t = 63.35, 1/alpha_hid = 26.6 - 95 = **-68**: no such vacuum. Any |beta| >= 1/2 already excludes it.
- 13 of the 18 points fail the same way.
- Axion quality (t > 28.3) needs 1/alpha_vis > 2 beta t = **85**, against about 36-42. So Im T cannot be a high-quality QCD axion here.
- Pass 13085's "Im T exactly flat" also fails: the condensate depends on S - beta T.

## C. The F1 threefold

beta_i = (c2(V_vis) - c2(TX)/2).J_i gives f_vis = S - 54 t0 - 6 t1 - 8 t2 (visible 6S + 10E). At t_i = 1 with 1/alpha_vis = 38, 1/alpha_hid = 174, and even an E7 condensate gives m3/2 ~ 1e-8 GeV. Moving the genus-24 brane to the visible wall changes only the small terms. **Hidden condensation cannot break supersymmetry at mu0 on F1.** Small t0 (outside the supergravity regime) is not tested.

Two further inconsistencies in F1_MODEL.md: the vacuum was computed for hidden F4 on K3 x T2, while the preferred completion has hidden E7 on F1; and the smooth threefold is simply connected, so E6 cannot be broken by Wilson lines and no other breaking is built. Dividing by a free group to get Wilson lines would also divide the three families.

## D. Which hidden group? (creative, inconclusive)

> **Withdrawn by Pass 13092.** The numbers below assume a condensate prefactor of order M_P^3. With the physical cutoff cubed (3e16 GeV) F4 needs 1/alpha_hid = 7, not 27, and with 7e15 GeV no group works. "t of order 4" is not supported.

If the condensate sets m3/2 ~ mu0, then 1/alpha_hid is fixed by the dual Coxeter number: F4 21-32, E6 28-42, E7 41-63 (A = 0.1-10, t = 1-4, m3/2 within x3). MSSM running above mu0 crosses at 1/alpha_U = 36-39 (not one point). F4 then fits at t ~ 3.8, through 1/alpha_hid = 1/alpha_U - 3t. One free parameter fits one number, so this is a consistency statement, not evidence. It does say where a repaired K3 x T2 vacuum should be sought: **t of order 4, not 63.**

## E. Where could three come from? Families come in odd numbers

For a matter curve D of genus g on the base, adjunction gives D.(D + 3 c1) = 2(2 c1.D - 1 + g), so

**N = lambda D.(D + 3 c1) = (2m+1)(2 c1.D - 1 + g), lambda = m + 1/2.**

- For a rational curve (g = 0), **N is always odd**: 1, 3, 5, ... In general N is odd exactly when g is even. Checked on 2225 curve classes, no violations.
- For SU(5) covers, N = (2m+1)(3 c1.D - 1 + g), which is never 3 for rational curves with c1.D >= 1.
- Separately, the SU(2) Witten anomaly forces an odd number of colours.

So colours and families are both odd for unrelated reasons, and three is the smallest odd number above one. CP violation in quark mixing needs at least three families. That narrows the choice; it does not derive three. **Prior art here:** Pass 12986 already found that families on a sphere must be odd, from requiring a real family representation. The result above reaches the same parity from the bundle index, and extends it to every genus and to SU(5) covers. Adjunction is standard; literature novelty is not checked.

## F. n_s

Plateau n_s = 0.961 is 2.5 sigma below Planck + ACT + SPT (0.9684 +- 0.0030) and 4.4 sigma below the same with DESI (0.9728 +- 0.0027). Pass 13090's "must be plateau-like" was too strong: at low scale n_s - 1 = 2 eta, so a hybrid ending with eta = -0.014 gives 0.973, at the price of tuning eta. With the vacuum withdrawn there is no inflation prediction.

## G. Monopoles

The left-right step, broken by doublets, makes no monopoles. GUT-step monopoles weigh about M_U/alpha_U = 2e15-2e18 GeV. MoEDAL cannot produce them.

## I. Gravity in the exceptional chain

Not pursued numerically. Distler and Garibaldi proved that no real form of E8 contains gravity's SL(2,C) together with a chiral Standard Model generation set; the corpus already records this obstruction (Passes 11714-16, 11766). E8(-24) can house the algebra, not the chiral matter.

## What still stands

- the flavour fit and its predictions: delta_CP near 0 or 180 degrees, and the axion-like particle for IAXO;
- the bundle and anomaly results on F1 and K3, as separate geometric results;
- the Fibonacci, Potts and golden-chain results, and the photonic proposal.

There is currently **no** stabilised vacuum. Not a theory of everything.
