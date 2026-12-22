# Pass 13085: the ~100 five-brane U(1)s are a dark-radiation liability (Delta N_eff 5.4 if ever thermal; modulus branching must be < 5-10%); no five-brane-free single hidden bundle on any of F0, F1, F2, dP2-dP8; four-field audit confirms the 18 de Sitter points but finds Im T exactly flat; the F4 condensate cannot pick the Higgs direction; the 4-site photonic golden-chain experiment has E0 = -2 phi^2 and needs <~3 mrad preparation error

Script: `analysis/toe_pass13085.py`, data `data/toe_pass13085.json`, test `tests/test_toe_pass13085.py`. F1_MODEL.md updated.

## 1. Five-brane U(1)s and cosmology

- **If ever thermal** (decoupling at g* = 106.75), each massless vector adds 2 x (4/7)(10.75/106.75)^{4/3} = 0.054 to N_eff. With 28 / 73 / 100 / 112 U(1)s: **Delta N_eff = 1.5 / 3.9 / 5.4 / 6.0**, against a limit of about 0.3. Excluded.
- **If produced by modulus decay**, Delta N_eff = (43/7)(B_dark/B_SM)(g*/10.75)^{-1/3}. This needs **B_dark/B_SM < 0.05-0.10** (g* = 10.75 to 106.75). Equal couplings to ~100 brane U(1)s versus 12 SM gauge bosons would give 8.3.

So the moduli that dominate the late universe must couple to the brane U(1)s at the percent level per U(1), or decay before the brane sector can be populated. **This is the five-brane sector's sharpest problem.** It is a testable requirement, not yet a contradiction.

## 2. Five-brane-free hidden bundles on other bases

Same criterion as 13083/84: hidden eta2 saturating 12c1 - eta1, fibre part matching exactly. Candidates: SU(2) at index 1 (E7), SU(2) at index 3 (F4 x SU(2)) and SU(3) (E6), against three-family visible covers with (-1)-curve or conic matter curves.

| base | F0 | F1 | F2 | dP2 | dP3 | dP4 | dP5 | dP6 | dP7 | dP8 |
|---|---|---|---|---|---|---|---|---|---|---|
| completions | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

**Single-bundle spectral-cover hidden sectors never remove the five-branes on these bases.** Removing them needs a genuinely different hidden construction: non-spectral or monad bundles, or bundles with nontrivial base Chern classes.

## 3. Four-field audit of the de Sitter points

Full real Hessian in (s, Im S, t, Im T) at the 18 natural points (independent finite differences, different code path from 13077):

- the gradient vanishes to 1e-7-1e-3 relative;
- three eigenvalues are positive;
- **one is exactly zero: Im T.**

W has no T dependence and the perturbative terms depend only on t, so Im T has a shift symmetry. **The vacua are minima in s, Im S and t, with a massless axion Im T** that 13077 never examined.

It is not an instability. But it is a massless field until worldsheet instantons e^{-2pi T} or similar lift it, at which point it becomes an ultralight axion (a dark-matter or dark-energy candidate). Its mass is not computed.

## 4. Can the F4 condensate fix the Higgs direction?

**No.** The condensate is a singlet of the visible sector and of the matter curve's SU(2): the hidden bundle and the visible cover share no curve. It sets the vacuum and m3/2, but cannot choose spin 0 versus spin 2, or the phase, of the visible Higgs on the matter P1. Any such selection must come from the visible bundle or from flux.

## 5. The 4-site photonic golden-chain experiment

- Ring of 4 labels at the Fibonacci point: **14 states**, so 14 modes for one photon.
- **E0 = -5.236068 = -2 phi^2.** Each <e_i> = 1.309017 = phi^2/2, and each e_i has eigenvalues 0 and phi.
- Protocol:
  - prepare the ground state with a 14-mode unitary mesh (91 cells);
  - for each i, rotate to the eigenbasis of e_i and count photons in the phi-eigenspace, giving <e_i> = phi x P(phi).
- Error budget (random mesh errors, 300 trials):

| per-cell error (rad) | 0.001 | 0.003 | 0.01 |
|---|---|---|---|
| E0 error | 4.7e-4 | 4.3e-3 | 4.9e-2 |

- The c fit with exact E0(6) and E0(8) has dc/dE0(4) = 4.3. **Per-cell errors <~3 mrad keep c within about 0.02** (7/10 versus 4/5 needs better than 0.1).

## Status

Not a theory of everything. New this pass: the five-brane dark-radiation constraint, a ten-base no-go for spectral-cover five-brane removal, and the flat Im T axion. All three are recorded in F1_MODEL.md.
