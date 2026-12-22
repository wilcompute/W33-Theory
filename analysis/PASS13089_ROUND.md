# Pass 13089: the F4 condensate gives an inflation scale inside the axion window; the lightest family's mass is a natural one-loop spurion effect (c = 0.36); the design minimum survives an SU(N)_k scan; a one-page prediction sheet; non-string group theory: the SM's undetermined global form (monopole charges), hypercharge from anomalies, Furey's octonion generation, and G2_1 > SU(3)_1 x Potts (colour inside Aut(O), with a Fibonacci x family coset)

Script: `analysis/toe_pass13089.py`, data `data/toe_pass13089.json`, test `tests/test_toe_pass13089.py`, prediction sheet `analysis/PREDICTIONS.md`.

## 1. Lifting the brane moduli

- **The 49 deformations of the genus-24 five-brane** can be lifted by a G-flux superpotential W = int_Gamma G over the 4-chain swept by the curve, generically all of them.
- **The 24 Jacobian (Wilson-line) moduli** are shift-symmetric axions, lifted only non-perturbatively: **a 24-axion brane axiverse.** That is a prediction class (superradiance, birefringence), not yet a number.

## 2. The lightest family at one loop (corrects the "one-loop must vanish" of 13088)

U(1) of the matter P1, with family charges m = -1, 0, +1 and Higgs points at the poles:

- At tree level the Yukawa has w1 (m = +1 pair) and w2 (m = -1 pair), and Y_00 = 0.
- The only charge-0 spurion is w1 w2, so **one loop generates Y_00 = c w1 w2/(16 pi^2).**
- This gives m3/m2 = c/(16 pi^2), i.e. **step2 = ln(16 pi^2) + ln(1/c) = 5.06 + ln(1/c).**
- The measured step2 = 6.10 needs c = 0.36, an O(1) number.

Pass 13088's requirement that one loop vanish assumed m3 ~ (1/16 pi^2) m1. The U(1) structure instead makes it m3 ~ (1/16 pi^2) m2. **The light-family hierarchy becomes natural with one O(1) loop coefficient.**

## 3. Low-scale inflation from the hidden F4

H ~ Lambda_F4^2/(sqrt3 M_P) for F4 condensate scales Lambda = 2.7e11-2.9e13 GeV (Pass 13077):

| Lambda (GeV) | 2.7e11 | 1.5e12 | 5.4e12 | 1.4e13 | 2.9e13 |
|---|---|---|---|---|---|
| H (GeV) | 1.7e4 | 5.3e5 | 6.9e6 | 4.6e7 | 2.0e8 |

**All values lie below the isocurvature bound 8.8e8 GeV (13088) and below m3/2 = 2.2e10 GeV** (the Kallosh-Linde moduli-stability condition). The hidden Fibonacci sector's condensation scale is exactly in the window the axion dark matter requires. Scope: a scale estimate. No inflaton potential or slow-roll analysis is done.

## 4. Prediction sheet

`analysis/PREDICTIONS.md`: nine predictions with experiments and exclusion criteria. The most decisive near-term tests are delta_CP (Hyper-K) and r < 1.3e-11 (LiteBIRD).

## 5. Wider design scan

SU(N)_k quantum dimensions were computed by the q-Weyl formula, with the control D^2(SU(2)_3) = 2(2 + phi), for N <= 5 and k <= 6, together with Fib, Z3/5/7 and Ising.

**The minimum D^2 = 10.854 is still Fib x Z3 = SU(3)_1 x Fib = SU(3)_2.** These are the same category; the next is Fib x Z5 (18.09).

## N. Group theory beyond strings: what might be missing

**N1. The global form of the gauge group is not fixed by the Lie algebra.**
- The Z6 element (omega, -1, e^{2 pi i Y}) acts trivially on every SM field, so the gauge group is (SU(3) x SU(2) x U(1))/Gamma with Gamma in {1, Z2, Z3, Z6}.
- Gamma is a genuine extra datum that experiment can fix. It sets the minimal allowed magnetic monopole (Tong, "Line operators in the Standard Model"):

| Gamma | 1 | Z2 | Z3 | Z6 |
|---|---|---|---|---|
| minimal magnetic charge (Dirac units 2 pi/e) | 6 | 3 | 2 | 1 |

A monopole of one Dirac unit (MoEDAL's search range) would prove Gamma = Z6. **This is a concrete "missing piece" of the group-theory description of nature, and it is measurable.**

**N2. Hypercharges from anomalies.**
- The four anomaly conditions (SU(3)^2 U(1), SU(2)^2 U(1), U(1)^3, grav^2 U(1)) with y_Q = 1/6 give the unique solution (Q, u^c, d^c, L, e^c) = (1/6, -2/3, 1/3, -1/2, 1) up to u <-> d relabelling.
- Charge quantisation in units of 1/6, and hence the possible Z6, is forced by consistency.

**N3. Octonions: one generation from C x O = Cl(6)** (Furey).
- The minimal left ideal built from three fermionic ladder operators has charge Q = N/3 on occupation number N = 0..3.
- Multiplicities are **1, 3, 3, 1**: neutrino, three anti-down, three up, positron.
- So one generation's electric charges are the octonion ladder structure.

**N4. G2_1 > SU(3)_1 x Potts (the coset G2_1/SU(3)_1 = Potts is a known conformal embedding; the chain reading below is ours).**
- G2 = Aut(O). Colour SU(3) is the stabiliser of an imaginary octonion unit, with 14 = 8 + 3 + 3bar.
- At level 1: c(G2_1) = 14/5 = 2 (SU(3)_1) + 4/5 (Potts), a conformal embedding.
- Pairs of SU(3)_1 x Potts spins with integer total ((0,0), (1/3, 2/3)) build the G2 identity. Pairs totalling 2/5 ((0, 2/5), (1/3, 1/15)) build the **Fibonacci tau**.
- With Potts = Fib x Z3 (13086), the chain is:

**octonions -> G2 (Fibonacci at level 1) > colour SU(3) x [Fibonacci x family Z3].**

- **Colour, the Fibonacci anyon and the three-family Z3 all appear in the representation theory of the octonion automorphism group at level 1.** This is a statement about current algebras and categories, independent of string theory.
- Whether nature uses it, i.e. whether colour's SU(3) being inside Aut(O) is tied to the family Z3, is an open hypothesis, not a result.

## Status

Not a theory of everything.
- **Model side:** the inflation window and a natural light-family hierarchy.
- **Group-theory side:** two candidate missing pieces, the global form Gamma (measurable via monopoles) and the octonion chain G2 > SU(3) x Fib x Z3 (structural).
