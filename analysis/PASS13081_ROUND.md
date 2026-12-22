# Pass 13081: a complete anomaly-consistent hidden sector on the F1 threefold (SU(2) spectral cover through the short-root SU(2) of G2, unbroken F4 x SU(2), five-branes on 4S + 6E plus fibres); the Z3-torsion threefold is SU(3)/Z3 with no fundamentals and (h11, h21) = (5, 101); the visible spectral cover is irreducible-capable but its matter curve is the double (-1)-curve 2S; three families on that P1 carry U(1) charges (0, 1, 2), so a symmetric Higgs gives exactly one heavy family; the pole-localised version predicts the step ratio 1.11 (excluded, 20 sigma); two-photon rates

Script: `analysis/toe_pass13081.py`, data `data/toe_pass13081.json`, test `tests/test_toe_pass13081.py`. Proposal addendum: seven strands on two photons.

## 1. The hidden bundle on F1

- **Principal SU(2) of G2** (index 28): its commutant is exactly F4, but 28 eta_W cannot fit in the room 16S + 27E. **Excluded.**
- **Short-root SU(2)** (index 3): its commutant is F4 x SU(2) (E8 > SU(2) x E7, E7 > SU(2)_3 x F4). F4 at level 1, the Fibonacci partner, survives.
- With an SU(2) FMW bundle (n = 2, c1(F1) not even, so lambda in Z + 1/2 and eta = c1 mod 2), four solutions pass all conditions: eta_W - 2c1 effective, eta_W nef, effective five-brane base class, nonnegative fibre class.

| eta_W | lambda | five-brane base class | five-brane fibres |
|---|---|---|---|
| 4S + 7E | 1/2 | 4S + 6E | 100 |
| 4S + 7E | 3/2 | 4S + 6E | 76 |
| 4S + 9E | 1/2 | 4S | 100 |
| 4S + 9E | 3/2 | 4S | 28 |

- Visible base part omega1 = -2 (FMW formula). c2(TX) fibre part c2(B) + 11 c1^2 = 92.
- **The full anomaly c2(V1) + c2(V2) + [W5] = c2(TX) closes with effective five-branes.** The hidden F4 has only real representations, so the hidden sector is non-chiral, as required.
- Five-branes add tensor/vector moduli. Their positions and the fibre-wrapping branes' gauge groups are not analysed.

## 2. The Z3-torsion locus (where family translations are global sections)

Tate form y^2 + a1 xy + a3 y = x^3, with the point (0,0) of order 3. The discriminant contains a3 = 0: a curve of class 3c1, self-intersection 72 and genus 25, with split type IV fibres, so the gauge algebra is SU(3).

- **Matter:** 25 adjoints; fundamentals 16(1-g) + 5n = -24 and antisymmetric n + 2 - 2g = +24. **Net fundamental matter 0**, as Z3 Mordell-Weil torsion (gauge group SU(3)/Z3) requires. This is a non-trivial consistency check.
- **6D anomaly (T = 1):** 102 neutral hypers, so **(h11, h21) = (5, 101)**. Independently, the Weierstrass moduli h0(c1) + h0(3c1) - 1 - dim Aut(F1) = 9 + 49 - 7 = 51, plus the 50 Cartan parts of the adjoints, equal 101. The two counts agree.
- The hexagonal (j = 0) sublocus a1 = 0 keeps 42 of the 51 Weierstrass moduli.
- **h21 = 101 is the quintic's value: 204 flux integers, enough for the landscape estimate of Pass 13080 (sum n^2 <= 121).**

## 3. The visible spectral cover

- eta = 8S + 9E is nef, hence base-point free on F1, and eta - 3c1 = 2S is effective. Irreducible covers exist (Donagi-Lukas-Ovrut-Waldram criterion), and FMW stability holds for fibre-dominant Kahler classes.
- **Caveat:** the matter curve eta - 3c1 = 2S is the rigid (-1)-curve S counted twice, i.e. non-reduced. The family index (3) is unaffected, but the local matter theory is degenerate.

## 4. Family texture on the matter curve

- The three families are H0(S = P1, O(2)): the spin-1 representation of the curve's SU(2), with U(1) charges (0, 1, 2).
- The Yukawa matrix is Y_ij = N_i N_j mu_{i+j}, Hankel in the Higgs moments, with N = (1, sqrt2, 1).
- **Any rotation-symmetric or circular-Gaussian Higgs profile gives rank 1: exactly one heavy family.** Singular values are (2.22, 0, 0) at a test point. This structurally explains why one family is much heavier.
- Lighter families need anisotropy. The simplest case, a pole-localised Higgs with <xi^2> = rho, gives masses 1 : 2 rho : 2 rho^2. With step1 fixed at 6.269 (rho = 9.5e-4) it **predicts step2 = 6.96, ratio 1.11, against the measured 0.973 +- 0.007: excluded at 20 sigma.** A Higgs off the pole has two parameters (z0, rho) and fits but predicts nothing.

## 5. Two-photon rates

See the proposal addendum. Words with up to about four crossing gates are practical: about 4 minutes per setting at 1e6 pairs/s.

## Status

Not a theory of everything. New: a complete, anomaly-consistent heterotic content on one explicit threefold (F1 base), with three families, a hidden F4 (Fibonacci) and five-branes; the torsion geometry is checked two independent ways. Open:
- the non-reduced matter curve (perhaps move to a base where eta - 3c1 is a smooth curve);
- the light-family texture;
- five-brane moduli;
- gravity dynamics.
