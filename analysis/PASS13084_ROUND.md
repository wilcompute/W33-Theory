# Pass 13084: SO(4) inside G2 does not fit the F1 budget; the golden chain's spectrum reproduces tricritical Ising (sigma 0.076, epsilon 0.200, sigma' 0.89); CORRECTION of 13083: a complex spin-2 Higgs reproduces the hierarchy exactly; rings of 4-8 sites already give c = 0.697 (photonic-scale); the F1 model assembled in one file

Script: `analysis/toe_pass13084.py`, data `data/toe_pass13084.json`, test `tests/test_toe_pass13084.py`, model summary `analysis/F1_MODEL.md`.

## 1. Twisted hidden bundle SO(4) = SU(2)_short x SU(2)_long inside G2

- The commutant in E8 is exactly F4: no SO(4) singlets in the 14 or the 7 of G2.
- On F1 the smallest pair needs sigma-class 3(4S + 7E) + (4S + 7E) = 16S + 28E. The room is 17S + 27E (for visible 7S + 9E) or 18S + 26E (for 6S + 10E).
- **No SO(4) bundle fits.** With 13083's single-bundle result, the five-branes remain unavoidable in spectral-cover constructions on F1.

## 2. The golden chain's spectrum

Scaling dimensions x = (E - E0) L / (2 pi v) on rings (two-fold degenerate, one copy per label sector):

| L | x |
|---|---|
| 12-20 | 0, **0.076**, **0.200**, **0.89**, 1.06 |
| tricritical Ising | 0 (1), 0.075 (sigma), 0.2 (epsilon), 0.875 (sigma'), 1.075 (sigma descendant) |

**The spectrum, not just c, identifies the tricritical Ising model.** It is the m = 3 minimal model with N = 1 superconformal symmetry, c = 3/2 (1 - 8/15) = 7/10.

That supersymmetry is two-dimensional (on the chain). It is not the four-dimensional supersymmetry of the high-scale SUSY window of Pass 13079; the shared name is a coincidence.

## 3. Correction of Pass 13083 (spin-2 Higgs)

The sum rule m3 = m1 + m2 holds for a **real** traceless symmetric tensor, which is all 13083 tested.

Explicit construction: take the Takagi form Y = U diag(s) U^T with U = [e+, cos t e- + sin t e3, i(-sin t e- + cos t e3)] and tan^2 t = s3/s2. It is traceless (pure spin 2), symmetric and unitary, and it reproduces the S hierarchy (1, 1.8956e-3, 4.273e-6) exactly.

**13083's exclusion of a pure spin-2 Higgs is withdrawn.** The light-family masses remain unpredicted by SU(2) covariance.

## 4. Small rings: is c measurable at photon scale?

| chain | rings | dimensions | c |
|---|---|---|---|
| Ising control | 4, 6, 8 | 8, 16, 32 | 0.498 |
| Fibonacci | 4, 6, 8 | 14, 36, 94 | 0.697 |
| Fibonacci | 6, 8, 10 | 36, 94, 246 | 0.699 |

**Three rings of 4-8 sites determine c = 0.70 to 0.5%,** well separated from 4/5 (Potts) and 1/2 (Ising).

The 4-site ring (14 states) fits a single-photon multimode register (14 path modes). Linear optics can prepare its exact ground state and measure each e_i. The 6- and 8-site rings (36, 94 states) need several photons or a larger mode count. A single-photon measurement of E0 for L = 4 alone gives one point of the fit, not c.

## 5. The F1 model in one file

`analysis/F1_MODEL.md` lists:
- the geometry, the visible and hidden sectors, the vacuum and the predictions, each tagged derived, chosen or open, with pass references;
- the open items in priority order;
- the audit trail of the six corrections made while building it.

## Status

Not a theory of everything. See `F1_MODEL.md` section 6 for the open items.
