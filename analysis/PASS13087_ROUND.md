# Pass 13087: open items explored. Fibre five-branes can be absorbed as small instantons (best case: one genus-24 base brane, 24 U(1)s instead of ~100); massless brane photons decouple from SM currents; the mu0 vacuum at t = 63.35 makes Im T a high-quality QCD axion (f = 4.3e15 GeV, m = 1.3e-9 eV); semiclassical gravity needs c ~ 100+, far above any CFT in the model; quantum-group scan (SU(2)_k braid images, with Jones's three-strand exception at k = 8); an information-axiom search picks Fib x Z3 = SU(3)_2 = Potts uniquely; the supersymmetric gap ratio converges to 6

Script: `analysis/toe_pass13087.py`, data `data/toe_pass13087.json`, test `tests/test_toe_pass13087.py`. F1_MODEL.md updated.

## 1. The five-branes themselves

Allow base five-branes, but require the hidden spectral cover to absorb **all** fibre five-branes. This is the endpoint of small-instanton transitions, where fibre branes dissolve into the hidden bundle. The fibre part of c2(V2) must then match exactly, with |lambda| <= 30 scanned.

- **20 solutions** (SU(3) leaving E6, and index-1 SU(2) leaving E7; both contain Fibonacci, 13083).
- 16 have an irreducible base-brane curve.
- **Best: visible 6S + 10E, hidden SU(2) with eta2 = 14S + 15E and lambda = +-1, one base five-brane on 4S + 11E of genus 24.**

The brane U(1) count drops from about 100 to **24**, with no fibre branes. The genus-24 curve's U(1)s depend on its own complex structure, not on S or T.

## 2. Kinetic mixing of the brane U(1)s

- The loop estimate is chi ~ gY g_b ln(M/mu)/(16 pi^2) ~ 1.4e-2.
- For a **massless** dark photon, the mixing is removed by a field rotation: SM currents do not couple to it. So there is no dark-radiation production from the SM plasma, which strengthens 13085-86.
- The physical effect is a **millicharge eps ~ 0.13 for states charged under the brane U(1)**, namely M2-branes stretched between the five-brane and the visible wall. Their mass is set by M2 tension times distance (near the compactification scale), so they are unconstrained unless light. This is a signature only if the brane sits close to the visible wall.

## 3. Choosing the vacuum point

The three natural points with m3/2 within x10 of mu0 (6.2e10 GeV):

| t | m3/2 (GeV) | m(Im T) from worldsheet instantons | f (GeV) | m_QCD (eV) | Im T role |
|---|---|---|---|---|---|
| 2.74 | 7.9e9 | 10^20.6 eV | 1.0e17 | 5.7e-11 | heavy |
| 24.51 | 1.3e10 | 10^-8.3 eV | 1.1e16 | 5.1e-10 | worldsheet-dominated: spoils strong CP |
| **63.35** | **2.2e10** | 10^-60.9 eV | **4.3e15** | **1.3e-9** | **QCD axion with quality** |

- **Quality threshold:** Im T solves strong CP (theta < 1e-10) for t > 28.3.
- **Selection: mu0-matching plus axion quality picks t = 63.35.**
- Consequences:
  - Im T is the QCD axion, with f = 4.3e15 GeV and m_a = 1.3e-9 eV, a target for CASPEr-electric / DMRadio-type searches;
  - the dark-matter abundance needs an initial angle theta_i ~ 7e-3 (anthropic or a small-angle mechanism);
  - the Nelson-Barr route to strong CP of other passes is then unnecessary, and the two should not both be assumed.

This is a selection by two stated criteria, not a derivation.

## 4. The light families

Pass 13086 fixes the tree-level rank by the number of Yukawa points: rank 1 (matter curve S) or rank 2 (matter curve E with a c1 Higgs curve).

- With the vacuum of section 3 and the five-brane-minimal bundle of section 1 (visible 6S + 10E), **the lightest family is massless at tree level.** Its mass ratio m3/m1 ~ 4.3e-6 must come from corrections (two-loop size, (1/16 pi^2)^2 ~ 4e-5, times couplings).
- The two tree-level masses fit any step1 through the separation of the two Yukawa points.
- So the prediction is structural: a tree-level zero. It is not a number.

## 5. Dynamical gravity, from the information side

- Brown-Henneaux: R_AdS/G = 2c/3. The golden chain (c = 0.7) gives 0.47, Potts (0.8) gives 0.53, and the E8 worldsheet (8) gives 5.3. **All are sub-Planckian.**
- A semiclassical geometry with R = 100 l_P needs c = 150.
- **The model's information structures (Fibonacci, Potts, family Z3) are far too small to be the holographic dual of semiclassical gravity.**
- Gravity in this framework must come from the string's own 10D graviton, with the information structures living on top of it. They cannot replace it. Answering "information first" with emergent gravity would require a large-c sector (for example about 200 copies of the Fibonacci chain), which nothing in the construction supplies.

## Q. Quantum groups: which braidings compute?

Projective image of the 3-strand braid group in the SU(2)_k path representation, with the corrected Kauffman variable A = exp(i pi (k+1)/(2(k+2))):

| k | 1 | 2 (Ising) | 3 (Fibonacci) | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| image | abelian | finite (24) | infinite | finite (12) | infinite | infinite | infinite | finite (60) on 3 strands |

The controls k = 1, 2, 4 are finite (Freedman-Larsen-Wang). k = 8 is Jones's known three-strand exception (icosahedral, order 60): universality there needs more strands. **Fibonacci (k = 3) is the smallest universal level.**

## D. Deriving the design from information axioms

Axioms:
1. universal braiding (computational completeness);
2. a protected qudit of odd prime dimension (the W(3,3) programme lives over F3);
3. minimal total quantum dimension D^2.

Products of small MTCs (Ising, Fib, SU(2)_3, SU(2)_5, Z2, Z3, Z5, D(Z2), D(Z3), SU(3)_2, D(S3)) were scanned:

| D^2 | theory |
|---|---|
| **10.85** | **Fib x Z3 = SU(3)_2** (the same category) |
| 18.09 | Fib x Z5 |
| 21.71 | SU(2)_3 x Z3 |

**The minimum is unique: Fib x Z3.** Up to conjugation and central charge it is the three-state Potts category (13086). Potts sits inside E6_1, and E6_1 inside E8_1 next to the SU(3)_1 family data.

So "a universal quantum computer with a protected qutrit, at minimal cost" leads, through this chain, to the E8 heterotic structure the model uses. Caveats:
- the axioms are chosen;
- the candidate list is finite (rank <= 6 with small D^2);
- the step from the category to E8 is an embedding, not a uniqueness theorem.

## S. Emergent supersymmetry on small rings

The ratio x(eps')/x(eps) (SUSY predicts (3/5)/(1/10) = 6):

| L | 6 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|
| dimension | 36 | 94 | 246 | 644 | 1686 |
| ratio | 5.42 | 5.65 | 5.77 | 5.83 | 5.87 |

The ratio converges towards 6 as 1/L^2. A 6-site ring (36 modes) already shows 5.4, a photonic-scale test of emergent supersymmetry.

## Status

Not a theory of everything. This pass:
- cuts the five-brane U(1)s from ~100 to 24;
- chooses a vacuum by stated criteria, with Im T as the QCD axion;
- shows that information-first emergent gravity cannot come from the model's small CFTs;
- gives an axiom-based route from "minimal universal quantum memory" to Fib x Z3 to E8.
