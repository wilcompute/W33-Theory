# Pass 13083: the golden chain is the tricritical Ising CFT (c = 0.7000, Ising control 0.4999); every hidden remnant (F4 x SU(2), E7, E6) contains a level-1 Fibonacci theory; no single FMW hidden bundle on F1 removes the five-branes; an SU(2)-covariant spin-2 Higgs forces m3 = m1 + m2 (excluded by 526x); Hirzebruch bases give the richest flux landscape

Script: `analysis/toe_pass13083.py`, data `data/toe_pass13083.json`, test `tests/test_toe_pass13083.py`.

## 1. Five-branes and the hidden sector

**Exact saturation fails.** Exact saturation means hidden eta2 = 12c1 - eta1 together with fibre part index x omega2 = c2(B) + 11c1^2 - omega1. Candidates tested: SU(2) at index 1 (E7), SU(2) at index 3 (F4 x SU(2)) and SU(3) (E6), for both visible choices (7S + 9E, 6S + 10E):

- the SU(2) routes fail parity or divisibility by 3;
- for SU(3) the fibre equation 624(lambda^2 - 1/4) = 102 (or 603(lambda^2 - 1/4) = 108) has no solution.

**No single FMW SU(n) hidden bundle on F1 is five-brane free.** The minimal five-brane content remains that of the Pass 13082 completions (73+ fibre branes).

**Fibonacci survives regardless.** The conformal embeddings, with central charges checked exactly, are:

| embedding | c |
|---|---|
| E8_1 > G2_1 x F4_1 | 8 = 14/5 + 26/5 |
| **E7_1 > F4_1 x SU(2)_3** | 7 = 26/5 + 9/5 |
| **E6_1 > F4_1 x Potts(4/5)** | 6 = 26/5 + 4/5 |

SU(2)_3 has tau (spin 1, h = 2/5) and the three-state Potts model has epsilon (h = 2/5): both are Fibonacci. **Whichever E-type or F4 hidden factor survives, a level-1 Fibonacci theory is in its current algebra.** Breaking the hidden sector to E7 or E6 does not remove it.

## 2. The golden chain's central charge (13082's failed attempt, fixed)

Method: ring of L labels with H = -sum e_i, fitting E0(L) = e L - pi v c/(6L) + b/L^3, with the exact Temperley-Lieb/XXZ sound velocity v = pi sin(gamma)/gamma (delta = 2 cos gamma).

| chain | gamma | v | c (fit) | expected |
|---|---|---|---|---|
| Ising control (delta = sqrt2) | pi/4 | 2.8284 | **0.4999** | 1/2 |
| **Fibonacci (delta = phi)** | pi/5 | 2.9389 | **0.7000** | 7/10 |

- e_inf = -1.236068 (numerically equal to 2 - 2 phi = -1.236068).
- **The Fibonacci chain is the tricritical Ising CFT, the first unitary minimal model with supersymmetry.**
- The path-basis entanglement method of 13082 was the problem; the energy method passes its control.
- For the "self-similar" theme: the Fibonacci fusion rule tau x tau = 1 + tau is a substitution rule, and its critical chain is a specific CFT (c = 7/10), not a generic fractal.

## 3. SU(2)-covariant Yukawas on the P1 matter curve

The families are spin 1 of the curve's SU(2), and the symmetric couplings allow a Higgs of spin 0 or 2.

- **Spin 0 alone:** three equal masses. Excluded.
- **Spin 2 alone:** the Yukawa is a traceless symmetric tensor, so **m3 = m1 + m2 exactly** (deviation 2e-15 over 2000 random tensors). The data give m3/(m1 + m2) = 526. Excluded.
- **Spin 0 + 2:** a general symmetric matrix. It fits, but predicts nothing.

Together with 13081-82: the P1 geometry explains one heavy family (rank 1) and makes the measured step ratio typical, but SU(2) covariance alone fixes no light-family number.

## 4. Torsion threefold

- Euler characteristic: generic elliptic over F1 -480, resolved Z3-torsion threefold 2(5 - 101) = -192, a shift of 288.
- Every SU(3) cover meets the type-IV singular points (75-78 > 0), so the family bundle must be built through the resolved fibre components. This remains open.

## 5. Flux landscape by base

One vacuum below 1e-120 needs about 1.1e101 vacua (13080 statistics). The exact theta-series counts give:

| base | h21 | flux integers | sum n^2 needed |
|---|---|---|---|
| F0, F1, F2 | 243 | 488 | 65 |
| dP2 | 214 | 430 | 69 |
| dP3 | 185 | 372 | 74 |
| dP5 | 127 | 256 | 95 |
| dP8 | 40 | 82 | 1497 |

**Hirzebruch bases (F1 included) give the richest landscape; dP8 is the poorest.** F1, which carries the families and the hidden sector, is also the best of these bases for the cosmological constant.

## Status

Not a theory of everything. New this pass:
- the Fibonacci chain's CFT (c = 7/10) is established with a control;
- Fibonacci is shown to survive in every hidden remnant;
- the spin-2 Higgs is excluded;
- F1 is the preferred base.

The five-branes remain unavoidable in single-bundle FMW constructions on F1.
