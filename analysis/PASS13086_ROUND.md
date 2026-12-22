# Pass 13086: monads do not remove the five-branes; the fibre-wrapping five-brane U(1)s decouple from the moduli because the hexagonal fibre's tau is frozen (dark-radiation bound met by ~10x); the Im T axion is heavy, ultralight or frozen depending on t; a toy brane potential can stabilise in the interior; Yukawa-point counts fix the tree-level rank; outside the box: Potts = Fibonacci x (family Z3), its modular group on one photon, and the superpartner level in the golden chain

Script: `analysis/toe_pass13086.py`, data `data/toe_pass13086.json`, test `tests/test_toe_pass13086.py`. F1_MODEL.md updated.

## 1. Monad hidden bundles

Positive monads 0 -> V -> sum O(b_i) -> O(c) -> 0 on the elliptic threefold over F1, with c >= b_i componentwise:

- Basis: the nef divisors J0 = sigma + pi*c1, J1 = pi*E, J2 = pi*(S+E). Triple intersections J0^3 = 8, J0^2 J1 = 2, J0^2 J2 = 3, J0 J1 J2 = 1, J0 J2^2 = 1, J0 J1^2 = 0.
- Target: c2(TX).J = (92, 24, 36). The visible bundle leaves (100, 18, 26) for 6S + 10E, or (94, 17, 27) for 7S + 9E.

Result: no exact match in the scanned range (rank 2 with degrees <= 3, rank 3 with degrees <= 2).

| route | best c2.J0 reached | needed |
|---|---|---|
| index 1 (E7 or E6 commutant) | 65 | 94-100 |
| index 3 (rank 3 range) | 32 | 31-33 |

The index-3 range is reached, but nothing matches exactly. **The scanned monads do not remove the five-branes.** Larger degrees are not excluded.

## 2. Brane U(1) couplings: the frozen fibre saves the dark-radiation bound

- For an M5 on a genus-1 curve, the U(1) gauge kinetic function is the curve's tau. For the fibre-wrapping branes, that is the elliptic fibre's tau, which the Z6 action freezes at e^{i pi/3}: g^2 = 2 pi/Im tau = 7.26, alpha = 0.58.
- **f does not depend on S or T, so the moduli have no tree-level decay into brane photons.**
- A loop-level estimate of the branching is (1/16 pi^2)^2 x 100 ~ 4e-3, **below the 0.05-0.1 bound of Pass 13085**.
- The genus-9 base-curve brane's U(1)s depend on that curve's own moduli, not on S and T.
- The hexagonal symmetry that gives the family qutrit also protects cosmology here.
- Caveats: kinetic mixing with hypercharge is not computed, and alpha = 0.58 means the brane U(1)s are strongly coupled.

## 3. The Im T axion

Worldsheet instanton W_ws = e^{-2 pi T} (prefactor 1), canonical normalisation K = -ln(2t):

| t | m(Im T) | f |
|---|---|---|
| 2.4-26 | 10^{19}-10^{-8} eV | 1e17-1e16 GeV |
| **35** | **10^{-23.6} eV** | 7.8e15 GeV (fuzzy-DM range) |
| >= 63 | below 10^{-60} eV | ~1e15 GeV (frozen, a dark-energy-like component) |

The axion's role is fixed by which natural point is the vacuum. It is a prediction once the point is chosen. The prefactor and higher instantons are not computed.

## 4. Five-brane position (toy)

The hidden gauge kinetic function was taken as f_h = S - eps t (1 - z)^2, with z the brane's interval position, and the F4 condensate potential evaluated along z at a natural point:

- eps = +0.05: minimum at **z = 0.3**, in the interior;
- eps = -0.05: the brane runs to the wall (z = 1), where it becomes a small instanton in the hidden bundle.

Toy only: the sign and size of eps (Lukas-Ovrut-Waldram threshold coefficients) are not computed. The runaway branch would convert five-branes into hidden instantons, which is a dynamical route to removing them.

## 5. Yukawa points and the tree-level rank

The number of points where the matter curve meets the Higgs curve bounds the rank of the tree-level Yukawa matrix:

| matter curve | Higgs curve c1 | E | S + E |
|---|---|---|---|
| S (visible 7S + 9E) | 1 | 1 | 0 |
| E (visible 6S + 10E) | 2 | 0 | 1 |

- The S choice gives **rank 1**: one heavy family, with the lighter two from corrections.
- The E choice with a c1 Higgs curve gives **rank 2**: the third family is massless at tree level.
- This is a structural, testable distinction between the two visible bundles. The Higgs curve class is an assumption.

## I. Outside the box: Potts = Fibonacci x (family Z3)

The chain of ideas: hidden E6_1 contains F4_1 x Potts (13083). Potts is the Z3 parafermion SU(2)_3/U(1). Its primaries mix a Fibonacci part (h = 2/5) and a Z3 part (h = 2/3), and Z3 with spins (0, 2/3, 2/3) is the **E6_1 family modular data** of Pass 13071.

Checked:
- the spins of Fib (G2_1) x Z3 (E6_1) mod 1 are {0, 1/15, 1/15, 2/5, 2/3, 2/3}, exactly the six W3 primaries of Potts;
- S = S_Fib x S_Z3 is unitary, and S^2 is a permutation;
- the Gauss-sum central charge is **0.8000 mod 8** = 2.8 (G2_1) + 6 (E6_1) mod 8.

**The family qutrit's modular data and the Fibonacci sector combine into the three-state Potts theory, which sits inside the hidden E6_1.** As a statement about modular tensor categories, Potts = Fib x conj(3_2) is in the literature (arXiv 2610.08787). The new part is the identification with the family Z3.

## II. Outside the box: the Potts modular group on one photon

Potts has 6 primaries, and one photon has 6 modes (polarisation x OAM{-1, 0, +1}). S and T act as 6 x 6 unitaries that factor as polarisation-side Fibonacci times OAM-side Z3:

- projective order **1440**;
- T has order 15 (level 15);
- S is the tensor product of a 2-mode Fibonacci S and a 3-mode DFT.

This combines the two single-photon tests already proposed (Fibonacci register and OAM modular group) into one family x Fibonacci experiment. No photonic Fibonacci-anyon braiding experiment was found in a literature check: the closest are photonic Majorana Jones-polynomial simulations (arXiv 2403.04980) and Fibonacci braiding on superconducting qubits.

## III. Outside the box: emergent supersymmetry in the golden chain

The tricritical Ising model is the N = 1 superconformal minimal model, so the supercurrent G (h = 3/2) pairs eps (h = 1/10) with eps' (h = 3/5), i.e. x -> x + 1.

On the L = 16 ring the lowest distinct levels are 0, 0.08, 0.20, 0.89, 1.06, **1.17-1.18**, 1.83, 1.9, ... The **superpartner level of eps appears at x = 1.18 (expected 1.2)**, and sigma' at 0.89 (0.875).

A photonic measurement of the gap ratio (E_eps' - E0)/(E_eps - E0) = 6 would test emergent supersymmetry on a few-site register. Related: emergent SUSY from interacting Majorana chains (Rahmani, Zhu, Franz, Affleck).

## Status

Not a theory of everything. New this pass:
- the frozen fibre makes the five-brane dark radiation safe at tree level;
- the Im T axion's role is tied to the chosen vacuum;
- the two visible bundles differ in tree-level Yukawa rank;
- the family qutrit and Fibonacci unite in Potts.

Open: the five-branes themselves, which monads (in the scanned range) and single spectral covers do not remove.
